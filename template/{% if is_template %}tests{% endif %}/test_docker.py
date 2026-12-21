"""Checks the Docker workflows this template adds to its Standard GitHub projects."""

import re
import shutil
import subprocess  # noqa: S404
import tomllib
from pathlib import Path

import pytest
import yaml
from conftest import RENDERABLE_ANSWERS, _render

STANDARD_GITHUB_ANSWERS = [
    a
    for a in RENDERABLE_ANSWERS
    if a.get("project_type", "Standard") == "Standard"
    and a.get("developer_platform") == "GitHub"
]
TEMPLATE_ANSWERS = [
    a for a in RENDERABLE_ANSWERS if a.get("project_type") == "Template"
]


@pytest.mark.parametrize("answers", STANDARD_GITHUB_ANSWERS, ids=lambda a: a["id"])
def test_release_dispatches_docker_image(template_source, tmp_path: Path, answers):
    """Publishing a release has to dispatch the Docker release image workflow.

    The tag Knope creates with GITHUB_TOKEN fires no `push` event, so nothing else
    builds the image. The publish job also needs `actions: write` to dispatch it.
    """
    dest = tmp_path / "out"
    _render(template_source, dest, answers)
    workflows = dest / ".github" / "workflows"
    assert (workflows / "docker-auto-publishci.yml").is_file()  # noqa: S101
    assert (workflows / "docker-auto-publishrelease.yml").is_file()  # noqa: S101
    publish = (workflows / "release-auto-publishrelease.yml").read_text(
        encoding="utf-8"
    )
    assert "gh workflow run docker-auto-publishrelease.yml" in publish  # noqa: S101
    assert "actions: write" in publish  # noqa: S101


@pytest.mark.parametrize("answers", TEMPLATE_ANSWERS, ids=lambda a: a["id"])
def test_docker_tasks_pass_only_known_flags(template_source, tmp_path: Path, answers):
    """Every flag the Docker tasks pass has to be one the script's parser accepts.

    mise.toml.jinja's tasks vary by answer, such as for a leaf template, and an unknown
    flag only fails when someone runs the task.
    """
    dest = tmp_path / "out"
    _render(template_source, dest, answers)
    tasks = tomllib.loads((dest / "mise.toml").read_text(encoding="utf-8"))["tasks"]
    script = (dest / "scripts" / "integration_test_docker.py").read_text(
        encoding="utf-8"
    )
    for name in ("integration-test-docker", "integration-test-docker-cleanup"):
        for flag in re.findall(r"(?<!\S)--[a-z-]+", tasks[name]["run"]):
            assert f'"{flag}"' in script, f"{name} passes unknown {flag}"  # noqa: S101


@pytest.mark.parametrize("answers", STANDARD_GITHUB_ANSWERS, ids=lambda a: a["id"])
def test_dockerfile_makes_entrypoint_executable(
    template_source, tmp_path: Path, answers
):
    """The image has to set the entrypoint's mode, which a Windows copy drops."""
    dest = tmp_path / "out"
    _render(template_source, dest, answers)
    dockerfile = (dest / "src" / "Dockerfile").read_text(encoding="utf-8")
    assert "COPY --chmod=755 entrypoint.sh" in dockerfile  # noqa: S101


# One of each project type, as far as this template has them: a leaf template has no
# Template entries.
@pytest.mark.parametrize(
    "answers",
    [*STANDARD_GITHUB_ANSWERS[:1], *TEMPLATE_ANSWERS[:1]],
    ids=lambda a: a["id"],
)
def test_first_commit_marks_entrypoint_executable(
    template_source, tmp_path: Path, answers
):
    """A first copy's commit has to stage every entrypoint.sh as executable.

    A copy made on Windows writes the file without the executable bit, so `git add
    --all` alone stages it as 100644 and check-shebang-scripts-are-executable fails the
    setup PR. This runs copier.yml's tasks from `git add --all` up to the commit on a
    render with core.filemode off, as on Windows. The file is a Standard project's
    src/entrypoint.sh or a Template project's copy under template/.
    """
    commands = [
        task["command"] if isinstance(task, dict) else task
        for task in yaml.safe_load(
            (template_source / "copier.yml").read_text(encoding="utf-8")
        )["_tasks"]
    ]
    start = commands.index("git add --all")
    end = next(
        i
        for i, c in enumerate(commands)
        if isinstance(c, str) and c.startswith("git commit")
    )
    dest = tmp_path / "out"
    _render(template_source, dest, answers)
    if answers.get("project_type") == "Template":
        # The render skips tasks, so this stands in for copy-template-files, which
        # runs before `git add --all`.
        shutil.copytree(
            template_source / "template", dest / "template", dirs_exist_ok=True
        )
    git = ["git", "-c", "core.filemode=false"]
    subprocess.run([*git, "init", "-q"], cwd=dest, check=True)  # noqa: S603, S607
    for command in commands[start:end]:
        subprocess.run(  # noqa: S602
            command.replace("git ", " ".join(git) + " ", 1),
            shell=True,
            cwd=dest,
            check=True,
        )
    staged = subprocess.run(  # noqa: S603
        [*git, "ls-files", "-s", "--", "*entrypoint.sh"],  # noqa: S607
        cwd=dest,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    assert staged  # noqa: S101
    for line in staged:
        assert line.startswith("100755 "), line  # noqa: S101


@pytest.mark.parametrize("answers", STANDARD_GITHUB_ANSWERS, ids=lambda a: a["id"])
def test_attestation_skips_private_repos(template_source, tmp_path: Path, answers):
    """Attesting fails in a private repo without GitHub Enterprise Cloud."""
    dest = tmp_path / "out"
    _render(template_source, dest, answers)
    workflows = dest / ".github" / "workflows"
    for name in ("docker-auto-publishci.yml", "docker-auto-publishrelease.yml"):
        workflow = (workflows / name).read_text(encoding="utf-8")
        assert "if: github.event.repository.private == false" in workflow  # noqa: S101
