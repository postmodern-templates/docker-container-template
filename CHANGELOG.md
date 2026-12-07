# Changelog

## 0.2.1 (2026-12-07)

### Features

- let projects skip Renovate PRs for parent-template dependencies ([postmodern-templates/repo-template#1389](https://github.com/postmodern-templates/repo-template/issues/1389))

### Fixes

- find org packages by name in Docker test cleanup (#79)
- name the Azure DevOps project by ID in pipeline REST calls ([postmodern-templates/repo-template#1356](https://github.com/postmodern-templates/repo-template/issues/1356))
- widen the Renovate schedule to the whole of the 1st ([postmodern-templates/repo-template#1358](https://github.com/postmodern-templates/repo-template/issues/1358))
- put mise's install directory on PATH for Azure Pipelines ([postmodern-templates/repo-template#1359](https://github.com/postmodern-templates/repo-template/issues/1359))
- configure rumdl for 0.3's list spacing and pre-Knope changelogs ([postmodern-templates/repo-template#1391](https://github.com/postmodern-templates/repo-template/issues/1391))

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
