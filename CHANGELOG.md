# Changelog

## 0.2.2 (2026-12-24)

### Fixes

- retry gh and az calls that fail with a transient error ([postmodern-templates/repo-template#1526](https://github.com/postmodern-templates/repo-template/issues/1526))
- requeue PR Validation when a merge to main expires its result ([postmodern-templates/repo-template#1528](https://github.com/postmodern-templates/repo-template/issues/1528))
- let the Key Vault integration test pass a descendant's answers ([postmodern-templates/repo-template#1529](https://github.com/postmodern-templates/repo-template/issues/1529))

## 0.2.1 (2026-12-22)

### Features

- let projects skip Renovate PRs for parent-template dependencies ([postmodern-templates/repo-template#1389](https://github.com/postmodern-templates/repo-template/issues/1389))
- let Standard projects skip release tooling ([postmodern-templates/repo-template#1399](https://github.com/postmodern-templates/repo-template/issues/1399))
- let CI read secrets from Azure Key Vault ([postmodern-templates/repo-template#1400](https://github.com/postmodern-templates/repo-template/issues/1400))
- add a None choice to zensical_target ([postmodern-templates/repo-template#1403](https://github.com/postmodern-templates/repo-template/issues/1403))
- let descendant templates turn on Ruff for their projects ([postmodern-templates/repo-template#1424](https://github.com/postmodern-templates/repo-template/issues/1424))
- hold Renovate updates until releases are a week old ([postmodern-templates/repo-template#1427](https://github.com/postmodern-templates/repo-template/issues/1427))
- open Renovate PRs for vulnerable pins via OSV ([postmodern-templates/repo-template#1428](https://github.com/postmodern-templates/repo-template/issues/1428))
- turn on Dependabot alerts for GitHub projects ([postmodern-templates/repo-template#1430](https://github.com/postmodern-templates/repo-template/issues/1430))
- add malware alerts to the GitHub setup checklist ([postmodern-templates/repo-template#1433](https://github.com/postmodern-templates/repo-template/issues/1433))
- replace actionlint with jactionlint ([postmodern-templates/repo-template#1435](https://github.com/postmodern-templates/repo-template/issues/1435))
- flag abandoned dependencies in Monthly Maintenance ([postmodern-templates/repo-template#1437](https://github.com/postmodern-templates/repo-template/issues/1437))
- run jactionlint's default profile ([postmodern-templates/repo-template#1438](https://github.com/postmodern-templates/repo-template/issues/1438))
- credit the author in All Contributors on first copy ([postmodern-templates/repo-template#1439](https://github.com/postmodern-templates/repo-template/issues/1439))
- run every prek hook when a tool pin or config changes ([postmodern-templates/repo-template#1443](https://github.com/postmodern-templates/repo-template/issues/1443))
- group Renovate's Actions, linter, and test dependency updates ([postmodern-templates/repo-template#1448](https://github.com/postmodern-templates/repo-template/issues/1448))
- lock mise tools and install them --locked in CI ([postmodern-templates/repo-template#1466](https://github.com/postmodern-templates/repo-template/issues/1466))
- relock mise on Renovate branches ([postmodern-templates/repo-template#1467](https://github.com/postmodern-templates/repo-template/issues/1467))
- self-host the docs site's Google Fonts ([postmodern-templates/repo-template#1476](https://github.com/postmodern-templates/repo-template/issues/1476))
- pin Renovate's Dependency Dashboard issue on GitHub ([postmodern-templates/repo-template#1477](https://github.com/postmodern-templates/repo-template/issues/1477))
- audit pinned tool versions in the Repo Health Check ([postmodern-templates/repo-template#1478](https://github.com/postmodern-templates/repo-template/issues/1478))
- stage formatter fixes in the commit that triggers them ([postmodern-templates/repo-template#1479](https://github.com/postmodern-templates/repo-template/issues/1479))
- add prek's shebang and executable-bit hooks ([postmodern-templates/repo-template#1482](https://github.com/postmodern-templates/repo-template/issues/1482))
- make template update alerts optional ([postmodern-templates/repo-template#1483](https://github.com/postmodern-templates/repo-template/issues/1483))
- add GitHub topics to Template projects ([postmodern-templates/repo-template#1484](https://github.com/postmodern-templates/repo-template/issues/1484))
- scan commits for secrets with betterleaks ([postmodern-templates/repo-template#1493](https://github.com/postmodern-templates/repo-template/issues/1493))
- release fixes from release/<major>.x maintenance branches ([postmodern-templates/repo-template#1494](https://github.com/postmodern-templates/repo-template/issues/1494))
- add a start-release-line task that starts a maintenance line ([postmodern-templates/repo-template#1503](https://github.com/postmodern-templates/repo-template/issues/1503))
- let copier-update stay within the parent template's major ([postmodern-templates/repo-template#1504](https://github.com/postmodern-templates/repo-template/issues/1504))
- separate a new parent major from same-major update notices ([postmodern-templates/repo-template#1506](https://github.com/postmodern-templates/repo-template/issues/1506))
- let a template drop Azure DevOps with template_offers_azdo ([postmodern-templates/repo-template#1507](https://github.com/postmodern-templates/repo-template/issues/1507))

### Fixes

- find org packages by name in Docker test cleanup (#79)
- keep entrypoint.sh executable in a copy made on Windows (#84)
- name the Azure DevOps project by ID in pipeline REST calls ([postmodern-templates/repo-template#1356](https://github.com/postmodern-templates/repo-template/issues/1356))
- widen the Renovate schedule to the whole of the 1st ([postmodern-templates/repo-template#1358](https://github.com/postmodern-templates/repo-template/issues/1358))
- put mise's install directory on PATH for Azure Pipelines ([postmodern-templates/repo-template#1359](https://github.com/postmodern-templates/repo-template/issues/1359))
- configure rumdl for 0.3's list spacing and pre-Knope changelogs ([postmodern-templates/repo-template#1391](https://github.com/postmodern-templates/repo-template/issues/1391))
- list mise's python package name in the parent-dependencies rule ([postmodern-templates/repo-template#1396](https://github.com/postmodern-templates/repo-template/issues/1396))
- pass Key Vault settings into the Azure Pipelines steps template ([postmodern-templates/repo-template#1407](https://github.com/postmodern-templates/repo-template/issues/1407))
- pin integration test runs to the commit they start at ([postmodern-templates/repo-template#1408](https://github.com/postmodern-templates/repo-template/issues/1408))
- map Key Vault secrets to pipeline names with job variables ([postmodern-templates/repo-template#1409](https://github.com/postmodern-templates/repo-template/issues/1409))
- leave the setup checklist out of the Key Vault test summary ([postmodern-templates/repo-template#1411](https://github.com/postmodern-templates/repo-template/issues/1411))
- group pytest's two Renovate dependency names ([postmodern-templates/repo-template#1418](https://github.com/postmodern-templates/repo-template/issues/1418))
- run Python tools on mise's pinned Python ([postmodern-templates/repo-template#1419](https://github.com/postmodern-templates/repo-template/issues/1419))
- skip Python x.y.0 releases for the mise pin ([postmodern-templates/repo-template#1421](https://github.com/postmodern-templates/repo-template/issues/1421))
- rebase Renovate PRs only on conflict ([postmodern-templates/repo-template#1422](https://github.com/postmodern-templates/repo-template/issues/1422))
- give the mise Python pin its own Renovate branch ([postmodern-templates/repo-template#1425](https://github.com/postmodern-templates/repo-template/issues/1425))
- drop redundant dependencyDashboard setting ([postmodern-templates/repo-template#1426](https://github.com/postmodern-templates/repo-template/issues/1426))
- show the full version in Renovate major-update titles ([postmodern-templates/repo-template#1429](https://github.com/postmodern-templates/repo-template/issues/1429))
- stop Renovate raising mise's min_version to each release ([postmodern-templates/repo-template#1440](https://github.com/postmodern-templates/repo-template/issues/1440))
- skip the PR title check on Renovate PRs ([postmodern-templates/repo-template#1446](https://github.com/postmodern-templates/repo-template/issues/1446))
- upload the Pages artifact in its own job before deploying ([postmodern-templates/repo-template#1447](https://github.com/postmodern-templates/repo-template/issues/1447))
- give each grouped Renovate update its own Dependency-Update footer ([postmodern-templates/repo-template#1451](https://github.com/postmodern-templates/repo-template/issues/1451))
- feed grep a here-string in the release version checks ([postmodern-templates/repo-template#1452](https://github.com/postmodern-templates/repo-template/issues/1452))
- skip the project's own Pages site in lychee ([postmodern-templates/repo-template#1454](https://github.com/postmodern-templates/repo-template/issues/1454))
- skip changes a prerelease shipped in template-update changesets ([postmodern-templates/repo-template#1455](https://github.com/postmodern-templates/repo-template/issues/1455))
- let Abandoned Dependencies find the issues it opened ([postmodern-templates/repo-template#1462](https://github.com/postmodern-templates/repo-template/issues/1462))
- let lychee ride out rate limits and brief server errors ([postmodern-templates/repo-template#1469](https://github.com/postmodern-templates/repo-template/issues/1469))
- relock mise after an update instead of merging its lockfiles ([postmodern-templates/repo-template#1471](https://github.com/postmodern-templates/repo-template/issues/1471))
- approve PR Validation's held run after relocking instead of dispatching ([postmodern-templates/repo-template#1472](https://github.com/postmodern-templates/repo-template/issues/1472))
- have each prek hook install only its own tool ([postmodern-templates/repo-template#1480](https://github.com/postmodern-templates/repo-template/issues/1480))
- install and run mike only for versioned GitHub Pages docs ([postmodern-templates/repo-template#1485](https://github.com/postmodern-templates/repo-template/issues/1485))
- lock zensical's dependency graph apart from mike ([postmodern-templates/repo-template#1486](https://github.com/postmodern-templates/repo-template/issues/1486))
- require mise 2026.12.10, whose lockfiles don't change on install ([postmodern-templates/repo-template#1488](https://github.com/postmodern-templates/repo-template/issues/1488))
- replace archived pytest-azurepipelines with JUnit results ([postmodern-templates/repo-template#1489](https://github.com/postmodern-templates/repo-template/issues/1489))
- sync root renovate.json's zensical group ([postmodern-templates/repo-template#1491](https://github.com/postmodern-templates/repo-template/issues/1491))
- stop flagging jinja2 and its extensions as abandoned ([postmodern-templates/repo-template#1492](https://github.com/postmodern-templates/repo-template/issues/1492))
- let the Repo Health Check integration check pass audit findings ([postmodern-templates/repo-template#1495](https://github.com/postmodern-templates/repo-template/issues/1495))
- move ryl's result cache under .cache ([postmodern-templates/repo-template#1496](https://github.com/postmodern-templates/repo-template/issues/1496))
- run the Dependabot alerts and topics migrations after the update ([postmodern-templates/repo-template#1498](https://github.com/postmodern-templates/repo-template/issues/1498))
- let verify-update rerun after a run that stopped partway ([postmodern-templates/repo-template#1500](https://github.com/postmodern-templates/repo-template/issues/1500))
- protect release/* only in projects that publish releases ([postmodern-templates/repo-template#1502](https://github.com/postmodern-templates/repo-template/issues/1502))
- list only a line's unshipped changes when it updates to a new major ([postmodern-templates/repo-template#1505](https://github.com/postmodern-templates/repo-template/issues/1505))
- keep start_release_line's pipeline name short for long repo names ([postmodern-templates/repo-template#1508](https://github.com/postmodern-templates/repo-template/issues/1508))
- run Prepare Release PR when a push creates a release line ([postmodern-templates/repo-template#1509](https://github.com/postmodern-templates/repo-template/issues/1509))
- let the Azure DevOps integration test see runs still in progress ([postmodern-templates/repo-template#1510](https://github.com/postmodern-templates/repo-template/issues/1510))
- find a release/* branch policy when listing Azure DevOps policies ([postmodern-templates/repo-template#1511](https://github.com/postmodern-templates/repo-template/issues/1511))
- wait for the first PR run before pushing again in the AzDO test ([postmodern-templates/repo-template#1512](https://github.com/postmodern-templates/repo-template/issues/1512))
- find a step's log when GitHub's archive lacks per-step files ([postmodern-templates/repo-template#1513](https://github.com/postmodern-templates/repo-template/issues/1513))
- limit PR link checks to changed files unless lychee changes ([postmodern-templates/repo-template#1514](https://github.com/postmodern-templates/repo-template/issues/1514))
- retry failed az polls in the AzDO integration test ([postmodern-templates/repo-template#1516](https://github.com/postmodern-templates/repo-template/issues/1516))
- keep a project's README images through template updates ([postmodern-templates/repo-template#1520](https://github.com/postmodern-templates/repo-template/issues/1520))
- keep removed README images from coming back on update ([postmodern-templates/repo-template#1523](https://github.com/postmodern-templates/repo-template/issues/1523))

## 0.2.0 (2026-11-02)

### Breaking Changes

#### Update to parent template 0.8.2

Replaces Trunk, release-please, and the Invoke tasks with mise, prek, and Knope, and restructures the workflows and docs. See the [parent's upgrade guide](https://postmodern-templates.github.io/repo-template/latest/maintaining/upgrading-from-0x/).

### Features

- port the Docker workflows to the current template
- run the Docker image as a non-root user by default (#75)
- let integration tests create repos under a chosen owner ([postmodern-templates/repo-template#1345](https://github.com/postmodern-templates/repo-template/issues/1345))

### Fixes

- create Docker test repos under the repo's owner (#70)
- stop passing --leaf to the Docker integration test (#71)
- skip the Dockerfile's gosu download URL in link checks (#74)
- make the Docker entrypoint executable on any host (#76)
- skip image attestations in private repos (#78)
- write the seeded version file with LF on Windows ([postmodern-templates/repo-template#1348](https://github.com/postmodern-templates/repo-template/issues/1348))
- center the lifecycle notice above the README title ([postmodern-templates/repo-template#1350](https://github.com/postmodern-templates/repo-template/issues/1350))

## 0.1.12 (2025-01-10)


### Bug Fixes

* Fix GID reporting in entrypoint ([e1a6789](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/e1a678979bc36b8e5f3fe2033cd0f31e345b7f7d))

## 0.1.11 (2025-01-10)


### Features

* Add entrypoint to map UID and GID ([8142b52](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/8142b522f82ee056a84b22ff116e773477e7fe14))
* Add shellcheck and shfmt ([74fe1ee](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/74fe1ee55fd4bb35dbfdaec2ef0403a564addcfc))
* Refactor gosu install to use curl ([fc09fb5](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/fc09fb5763487dfad2040bdef00578849a0a955f))


### Bug Fixes

* Fix typo ([a13a3e9](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/a13a3e95b83216cf9cbf09279117daeb6e158593))

## 0.1.10 (2025-01-09)


### Features

* Copier update to parent template v0.3.37 ([5f293b5](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/5f293b5e4292d2e6d1ac94538b1223017691c834))


### Miscellaneous

* **deps:** Pin ubuntu docker tag to 80dd3c3 ([04b213f](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/04b213f743792e9fb85801d1cac21b5e588085bc))

## 0.1.9 (2025-01-09)


### Features

* Update workflows to remove extraneous builds ([46adeda](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/46adedab057f923cceff2e6f06c7c05c2efc8f40))

## 0.1.8 (2024-12-31)


### Features

* Add 'chore' commit type to changelog so renovate updates will track for containers ([6aeb319](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/6aeb319e7f2554f8e5075ebeb4c58b731d58191d))

## 0.1.7 (2024-12-31)


### Features

* Add ci builds ([449f7f4](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/449f7f4d94d1efbefeb40aab15b737ce80a8a8c1))

## 0.1.6 (2024-12-31)


### Bug Fixes

* Fix sample cmd in dockerfile ([21dcf2b](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/21dcf2b248087d13ea9d7e9f63aef5b3f78b810b))

## 0.1.5 (2024-12-31)


### Bug Fixes

* Fix renovate dockerfile management ([185a13c](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/185a13c8467a1918e3d28c3164c5262e096952c1))
* Switch versioning scheme for ubuntu packages ([775a732](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/775a7322589c298132f5a060aa2f0823b0d8c3d9))
* Update dockerfile custom manager for renovate ([a5f41ae](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/a5f41ae4bc74e0ab0e6fea1227718c8a6ec3bcac))

## 0.1.4 (2024-12-31)


### Features

* Apply parent template v0.3.19 ([ead3320](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/ead332002bf5c02746992ceeeaf748776bdbf1e4))

## 0.1.3 (2024-12-31)


### Bug Fixes

* Quote tag match for docker push workflow ([b65f43c](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/b65f43c16d54754c7797b2d473614c85c6104097))

## 0.1.2 (2024-12-31)


### Bug Fixes

* Fix src directory ([f344c17](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/f344c17cb00274fbce7af4ddf84bbb64373b5757))

## 0.1.1 (2024-12-31)


### Bug Fixes

* Fix renovate jinja ([3310d6d](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/3310d6deafa5cf8e7aaaabe3ee8528123af677b1))

## 0.1.0 (2024-12-31)


### Features

* Add docker build functionality ([cddbecd](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/cddbecd117ecabcca58e6ffafd5e3f979a9879ea))
* Apply parent template v0.3.15 ([06bde6c](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/06bde6c195cdd29dcaef6be56b94fa219f7ad9cb))
* Disable Azure DevOps support ([4c926e8](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/4c926e80769f4a6fac0b2fcc098beac8709d241d))
* Initialize project ([f1b04b6](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/f1b04b6e3e5eb89381e849110e829a27adb9c817))
* Update to parent template v0.3.16 ([892bf07](https://github.com/natescherer/postmodern-docker-container-copiertemplate/commit/892bf07c631c275941f63e91a27fd9248787660c))
