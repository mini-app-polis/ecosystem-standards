# [7.46.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.45.0...v7.46.0) (2026-12-23)

### Features

* **standards:** allow the codebase review's task and record its outcomes ([8e691b6](https://github.com/mini-app-polis/ecosystem-standards/commit/8e691b60eadd88fe659f2deba9532e32ff01408f))

# [7.45.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.44.1...v7.45.0) (2026-12-23)

### Features

* **registry:** give every service and the ecosystem a goal and how to tell it is met ([6b7727a](https://github.com/mini-app-polis/ecosystem-standards/commit/6b7727a4cb3191918aeefd434e66ed7a6d80e472))

## [7.44.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.44.0...v7.44.1) (2026-12-16)


### Bug Fixes

* register website-astro-landing in ecosystem.yaml ([d460bb2](https://github.com/mini-app-polis/ecosystem-standards/commit/d460bb20a3054cbc675d77c0ba67154e46c800ed))

# [7.44.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.43.1...v7.44.0) (2026-12-16)


### Features

* **coding-standards:** a fixable refusal carries what a client needs to offer the fix ([bd33bdd](https://github.com/mini-app-polis/ecosystem-standards/commit/bd33bddd1f2a482a0c37d4d73e3cb2aee6cae15c))

## [7.43.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.43.0...v7.43.1) (2026-12-16)


### Bug Fixes

* **ecosystem:** mark deejay-cog archived so it is no longer evaluated ([34885de](https://github.com/mini-app-polis/ecosystem-standards/commit/34885de26dc75f870d7b4fd6f3006388fdc7419e))

# [7.43.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.42.0...v7.43.0) (2026-12-14)


### Features

* **coding-standards:** add portable coding-standards/ with CODE- rules, rule paths and a no-fleet-terms check ([a6f5272](https://github.com/mini-app-polis/ecosystem-standards/commit/a6f5272ff34afae05a358a3680153c2fdea2c464))
* **coding-standards:** generate the reviewer instruction file from the coding standards and carry it in the catalog ([2bfc39f](https://github.com/mini-app-polis/ecosystem-standards/commit/2bfc39fb6207b4a594a9ffad63dba1a145cb5127))
* **coding-standards:** seed the first thirteen portable coding standards ([ba68dde](https://github.com/mini-app-polis/ecosystem-standards/commit/ba68dde803087e8a921d3e28db7249ca236f7cbd))
* **registry:** register music-history-cog, music-catalog-cog and deejaytools-worker-cog (ADR-0020) ([a926ac6](https://github.com/mini-app-polis/ecosystem-standards/commit/a926ac6a68f2347971f6954f499717cfa372f15b))

# [7.42.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.41.2...v7.42.0) (2026-12-10)


### Features

* **standards:** ERROR means it must stay out of production ([247b6aa](https://github.com/mini-app-polis/ecosystem-standards/commit/247b6aa36518a1a2d747931d3ff4d4c9b2926ba5))

## [7.41.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.41.1...v7.41.2) (2026-12-10)


### Bug Fixes

* **standards:** a pipeline caller meets CD-027 through its lint stage, and .github's local shared-workflow calls meet CD-042 ([72fb81b](https://github.com/mini-app-polis/ecosystem-standards/commit/72fb81b1d4d5020032945374284173cbd421cebc))

## [7.41.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.41.0...v7.41.1) (2026-12-10)


### Bug Fixes

* **standards:** META-001 is met by calling the canonical pipeline, whose release stage runs semantic-release ([9ffe0bb](https://github.com/mini-app-polis/ecosystem-standards/commit/9ffe0bb1239e92cb43e355792becf37f08ffb703))

# [7.41.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.40.2...v7.41.0) (2026-12-10)


### Bug Fixes

* **standards:** CD-041 allows caller jobs that run after the pipeline ([b377d60](https://github.com/mini-app-polis/ecosystem-standards/commit/b377d60c5abbf2647f9a9aec5df4f45e60ff9bec))


### Features

* **ci:** call the canonical pipeline with the catalog profile and publish the catalog after it ([3b3ba78](https://github.com/mini-app-polis/ecosystem-standards/commit/3b3ba7894a9f7cb8fa96a5e1e3aca3f69d95289e))

## [7.40.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.40.1...v7.40.2) (2026-12-01)


### Bug Fixes

* **standards:** a caller of the canonical pipeline satisfies CD-026, CD-031, TEST-012 and TEST-019 through its stages ([59ef00f](https://github.com/mini-app-polis/ecosystem-standards/commit/59ef00ff15dc04674f3a5f92cc6e1697dcc4a319))

## [7.40.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.40.0...v7.40.1) (2026-12-01)


### Bug Fixes

* **VER-006:** the shared release lockfile is in tools/semantic-release ([e4a9d22](https://github.com/mini-app-polis/ecosystem-standards/commit/e4a9d2226b5c4a9be32dcc5036d05e0563d460d8))

# [7.40.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.39.1...v7.40.0) (2026-11-17)


### Features

* **cd:** require every repository to subscribe to the canonical pipeline (CD-041, CD-042, CD-043) ([df7dbaa](https://github.com/mini-app-polis/ecosystem-standards/commit/df7dbaa03ba3ed2afa8cac9fc24a44a92eeb28d1))

## [7.39.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.39.0...v7.39.1) (2026-11-10)


### Bug Fixes

* **cd-031:** the evaluation runs on pushes to main, after CI and before the release ([302b9d5](https://github.com/mini-app-polis/ecosystem-standards/commit/302b9d57ae67bc26e3a58fd469d110c693d96521))

# [7.39.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.38.3...v7.39.0) (2026-11-10)


### Features

* **cd-031:** every change requests its evaluation after CI and before the release ([a195564](https://github.com/mini-app-polis/ecosystem-standards/commit/a1955644dfcd6eee1a264177baf27b7971036220))

## [7.38.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.38.2...v7.38.3) (2026-11-08)


### Bug Fixes

* **standards:** CD-033 flags missing shared concurrency only for suites that write ([663cbd2](https://github.com/mini-app-polis/ecosystem-standards/commit/663cbd22de1dab5da05e5b05ff02820f29bbead0))

## [7.38.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.38.1...v7.38.2) (2026-11-07)


### Bug Fixes

* **catalog:** release the .pre-commit-config.yaml purpose update in index.yaml ([52d77ea](https://github.com/mini-app-polis/ecosystem-standards/commit/52d77eab3a7a63f2c8f6d177464f542550b23319))

## [7.38.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.38.0...v7.38.1) (2026-11-06)


### Bug Fixes

* **layout:** infrastructure repos may carry .pre-commit-config.yaml for the facts hook ([aed6e52](https://github.com/mini-app-polis/ecosystem-standards/commit/aed6e5263d61baefaf96f617a16d6c3e3fe08807))

# [7.38.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.37.0...v7.38.0) (2026-11-05)


### Features

* **layout:** list facts.yaml and facts.json in every repo's layout ([65e269e](https://github.com/mini-app-polis/ecosystem-standards/commit/65e269eaf1157a380edebaa6a2ffaa9aac32b03a))

# [7.37.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.36.0...v7.37.0) (2026-11-05)


### Features

* **facts:** publish the test-function count ([10df75d](https://github.com/mini-app-polis/ecosystem-standards/commit/10df75d4d3ee3c9bd303a2ca4c6e788e1efad5ac))

# [7.36.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.35.1...v7.36.0) (2026-11-04)


### Features

* publish the registry's figures in facts.json, and record ADR-0016 ([c750bc3](https://github.com/mini-app-polis/ecosystem-standards/commit/c750bc319dd97cc2c30753b0fa2a6d96cba70bfd))

## [7.35.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.35.0...v7.35.1) (2026-11-03)


### Bug Fixes

* **standards:** DOC-004 check notes cover imported constants, dict loops and settings-named dataclasses ([2b49f69](https://github.com/mini-app-polis/ecosystem-standards/commit/2b49f69cf46e7717706054b51abdca0b173c5031))

# [7.35.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.34.1...v7.35.0) (2026-11-03)


### Features

* **standards:** widen API-006 and XSTACK-004, make VER-002 text-only, fix migration and Sentry wording ([0bfc0dc](https://github.com/mini-app-polis/ecosystem-standards/commit/0bfc0dc5afaed4501ac11e7b6e68b9b4beca2748))

## [7.34.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.34.0...v7.34.1) (2026-11-03)


### Bug Fixes

* **layout:** list .gitleaksignore and infrastructure's docs, scripts and tests; API-006 accepts a named user column ([4f708d3](https://github.com/mini-app-polis/ecosystem-standards/commit/4f708d3272525678bf64b96321d3cf816229a57f))

# [7.34.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.33.0...v7.34.0) (2026-11-02)


### Features

* **delivery:** add CD-040, a repository's settings are declared in infra ([004e794](https://github.com/mini-app-polis/ecosystem-standards/commit/004e7945f4afb4ae35415fec9f37fdc68d7e822a))

# [7.33.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.32.3...v7.33.0) (2026-11-02)


### Features

* **evaluator-yaml:** let an exemption name the models it covers with models: ([75fd708](https://github.com/mini-app-polis/ecosystem-standards/commit/75fd7082bff4d287863853a6813edc3bffd97fa7))

## [7.32.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.32.2...v7.32.3) (2026-11-01)


### Bug Fixes

* **versioning:** let a pnpm repo write the release version with a node one-liner in VER-006 ([693def6](https://github.com/mini-app-polis/ecosystem-standards/commit/693def647a73082154008eef0a3103e4a7b07769))

## [7.32.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.32.1...v7.32.2) (2026-11-01)


### Bug Fixes

* **index:** exemptions emit no finding; mark the migration journal historical ([434589e](https://github.com/mini-app-polis/ecosystem-standards/commit/434589e885abbd1cca019cff6d6b98b2f5fe82f2))

## [7.32.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.32.0...v7.32.1) (2026-11-01)


### Bug Fixes

* **standards:** stop enumerating rule ids in index.yaml and CONTRIBUTING ([1c95ad4](https://github.com/mini-app-polis/ecosystem-standards/commit/1c95ad456552e0152c985d8aa1c42370ceaa01c1))

# [7.32.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.31.0...v7.32.0) (2026-10-31)


### Features

* **standards:** narrower exemptions, retired-repo checks, react-app rescope, and rule overlaps resolved ([723a5c7](https://github.com/mini-app-polis/ecosystem-standards/commit/723a5c77e1f3344ced75c0fe103080b30003f49c))

# [7.31.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.30.0...v7.31.0) (2026-10-31)


### Bug Fixes

* **standards:** check for names that exist in XSTACK-001/002/005, PY-006 and CD-002 ([f1618db](https://github.com/mini-app-polis/ecosystem-standards/commit/f1618db67d2ed49efcdb3b353ee879d592895d1a))
* **standards:** exempt app-bound httpx.AsyncClient from TEST-007 ([3a0f82c](https://github.com/mini-app-polis/ecosystem-standards/commit/3a0f82c976170d07b2ead5d76670ec7ea75d05a3))
* **versioning:** match semantic-release h1 major headings in VER-002 and VER-004 ([bacdc91](https://github.com/mini-app-polis/ecosystem-standards/commit/bacdc91039a9707a2016207bed01860faad919ab))


### Features

* **layout:** allow .railway/ and doppler.yaml in the repository layout ([8b72d74](https://github.com/mini-app-polis/ecosystem-standards/commit/8b72d747d9085959b2c72f1d64a17da5239624b2))

# [7.30.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.29.0...v7.30.0) (2026-10-30)


### Features

* **versioning:** VER-006 requires semantic-release from the shared lockfile ([c435d6c](https://github.com/mini-app-polis/ecosystem-standards/commit/c435d6c7697aee4f3f25c069577bd54dec3b336f))

# [7.29.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.28.0...v7.29.0) (2026-10-29)


### Features

* **documentation:** promote DOC-016 and DOC-017 to checkable requirements ([ddcaa3e](https://github.com/mini-app-polis/ecosystem-standards/commit/ddcaa3ec7eab3936a7d290ab5fc074cf9684443f))

# [7.28.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.27.4...v7.28.0) (2026-10-29)


### Features

* **documentation:** add the self-containment and no-history rules as gap rules, and keep provenance out of comments ([86c3cb3](https://github.com/mini-app-polis/ecosystem-standards/commit/86c3cb3c7b7b2040859a284a00a2bbde230c6678))

## [7.27.4](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.27.3...v7.27.4) (2026-10-28)


### Bug Fixes

* **registry:** mark task-manager-cog and task-groomer-cog active so the fleet sweep evaluates them ([c6d2564](https://github.com/mini-app-polis/ecosystem-standards/commit/c6d256444309bd52484c2ed22d7786329d13da19))

## [7.27.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.27.2...v7.27.3) (2026-10-28)


### Bug Fixes

* **cd-011:** describe the vault and per-reader Doppler projects ([1c483d3](https://github.com/mini-app-polis/ecosystem-standards/commit/1c483d346cc1c5bf78fc1b09c0124ed23ab8baf8))
* **cd-011:** pin each repo's doppler.yaml to its own project ([b58cced](https://github.com/mini-app-polis/ecosystem-standards/commit/b58cced711af1b36caf2f8e4df6aed39ae9aaf50))

## [7.27.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.27.1...v7.27.2) (2026-10-26)


### Bug Fixes

* take in the serverless migration record, the PyPI publishing playbook and the WCS pipeline architecture ([aab8211](https://github.com/mini-app-polis/ecosystem-standards/commit/aab8211f91546f5a61b80219eaa66441738c480c))

## [7.27.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.27.0...v7.27.1) (2026-10-25)


### Bug Fixes

* **documentation:** DOC-004 counts a name held in a module-level constant ([d5e19d5](https://github.com/mini-app-polis/ecosystem-standards/commit/d5e19d5d2776d8ff800829b374efe793fb071927))

# [7.27.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.26.0...v7.27.0) (2026-10-25)


### Features

* **registry:** register rotator-cog ([5ab1f2b](https://github.com/mini-app-polis/ecosystem-standards/commit/5ab1f2b44d241aba5fb913159ee6976a194df155))

# [7.26.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.25.3...v7.26.0) (2026-10-25)


### Features

* **documentation:** ADR filenames use four digits and cross-repo ADR citations name their repo ([b4eccc0](https://github.com/mini-app-polis/ecosystem-standards/commit/b4eccc0ae93979d865db11781d5c68240699a231))

## [7.25.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.25.2...v7.25.3) (2026-10-24)


### Bug Fixes

* **pipeline:** exempt CI-side repository-work workflows from PIPE-008 ([0b90707](https://github.com/mini-app-polis/ecosystem-standards/commit/0b90707a101e588d725b0b4effa46b64cb8c44b7))

## [7.25.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.25.1...v7.25.2) (2026-10-24)


### Bug Fixes

* **pipeline:** PIPE-020 accepts the shared lambda_worker deadline ([8000fb5](https://github.com/mini-app-polis/ecosystem-standards/commit/8000fb5f08b4d40166c8d19fbfb63f0d3039fc82))

## [7.25.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.25.0...v7.25.1) (2026-10-23)


### Bug Fixes

* **documentation:** an external tooling marker in DOC-004 covers its block of names ([b4f938e](https://github.com/mini-app-polis/ecosystem-standards/commit/b4f938ede5c995e55a150b64f44f495090f40ec0))

# [7.25.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.24.0...v7.25.0) (2026-10-23)


### Features

* **documentation:** DOC-004 checks every env var read is listed in .env.example ([0ac6eb2](https://github.com/mini-app-polis/ecosystem-standards/commit/0ac6eb268eb2cd657b0bf846fe4ae8c7995e6c1b))

# [7.24.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.23.0...v7.24.0) (2026-10-23)


### Features

* **config:** say which Doppler config local commands use, and which .env.example names dev must hold ([c159922](https://github.com/mini-app-polis/ecosystem-standards/commit/c1599228257235a604f0c77938189b3e9446f093))

# [7.23.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.22.0...v7.23.0) (2026-10-21)


### Features

* **ecosystem:** register task-groomer-cog ([bedc1a2](https://github.com/mini-app-polis/ecosystem-standards/commit/bedc1a21113b018a88fce92b916a96783cee2868))

# [7.22.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.21.0...v7.22.0) (2026-10-18)


### Features

* **standards:** promote CD-038 to a checkable requirement ([e9c3b38](https://github.com/mini-app-polis/ecosystem-standards/commit/e9c3b38436b85c9ac41137a3c1041e080aaa49b7))

# [7.21.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.20.0...v7.21.0) (2026-10-16)


### Features

* **standards:** redefine PIPE-022 as a cog-worker duration alarm, drop worst_case_job_seconds ([ea521bd](https://github.com/mini-app-polis/ecosystem-standards/commit/ea521bd481e204db088851a7ab579a98638dcfbd))

# [7.20.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.19.0...v7.20.0) (2026-10-16)


### Features

* **standards:** enforce PIPE-022 worst-case job budget in the cog-worker module, drop evaluator.yaml job_budget ([ecba2f1](https://github.com/mini-app-polis/ecosystem-standards/commit/ecba2f1dd2fdb4df3e1901d47848a7ee63b70611))

# [7.19.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.18.0...v7.19.0) (2026-10-16)


### Features

* **standards:** add CD-037, CD-038, CD-039, DOC-014, DOC-015 and PIPE-022 as gap rules ([f9af33a](https://github.com/mini-app-polis/ecosystem-standards/commit/f9af33acccca339f7a652d348c67eaa6fb0d1039))
* **standards:** retire PY-012 — failure visibility is the queue's job (PIPE-017) ([5acf2cd](https://github.com/mini-app-polis/ecosystem-standards/commit/5acf2cd98f894e3b1b28508bb66983a633cf8ac5))

# [7.18.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.17.2...v7.18.0) (2026-10-16)


### Features

* **standards:** retire common-typescript-utils and Prefect-era requirements ([25f49ee](https://github.com/mini-app-polis/ecosystem-standards/commit/25f49ee82963437e65dd7595b11cbf3525d4877d))

## [7.17.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.17.1...v7.17.2) (2026-10-16)


### Bug Fixes

* ops-002 ([6d11f85](https://github.com/mini-app-polis/ecosystem-standards/commit/6d11f855f9c1d3c348a1107623d7e8c5baa711ab))

## [7.17.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.17.0...v7.17.1) (2026-10-16)


### Bug Fixes

* **api:** API-001 accepts Railway IaC under .railway/ ([487a4de](https://github.com/mini-app-polis/ecosystem-standards/commit/487a4dea56b622aba2ec915129de7c51b6b33281))

# [7.17.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.16.0...v7.17.0) (2026-10-16)


### Features

* **delivery:** read CD-017 and CD-024 from Railway IaC under .railway/ ([0d39549](https://github.com/mini-app-polis/ecosystem-standards/commit/0d3954946bc0d12085f91b67db00bbd35b3b8a78))

# [7.16.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.15.1...v7.16.0) (2026-10-15)


### Features

* **containers:** check CD-021 ([941affc](https://github.com/mini-app-polis/ecosystem-standards/commit/941affcca20c51fd102c90b279f39757286cf646))

## [7.15.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.15.0...v7.15.1) (2026-10-09)


### Bug Fixes

* **standards:** CD-011 describes per-invocation refresh; playbook pyproject uses miniapppolis-common-utils ([c14f2f7](https://github.com/mini-app-polis/ecosystem-standards/commit/c14f2f7b8d6f0c1665ba4674235734f6596eca2c))

# [7.15.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.14.0...v7.15.0) (2026-10-09)


### Features

* **standards:** CD-011 covers local development (doppler.yaml, no .env reading) and the naming convention ([cfd345d](https://github.com/mini-app-polis/ecosystem-standards/commit/cfd345d9d1a5ee2b71200f6643621e8137c28491))

# [7.14.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.13.2...v7.14.0) (2026-10-08)


### Features

* **standards:** name Sentry DSN secrets per project ([01c2fc2](https://github.com/mini-app-polis/ecosystem-standards/commit/01c2fc25165aac634059ba69ef98cfc49927da18))

## [7.13.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.13.1...v7.13.2) (2026-10-08)


### Bug Fixes

* **cross-stack:** XSTACK-001 is Python-only now common-typescript-utils is retired ([58ffc89](https://github.com/mini-app-polis/ecosystem-standards/commit/58ffc892e6e0445789800dff8b56ca6fecfac9bc))

## [7.13.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.13.0...v7.13.1) (2026-10-08)


### Bug Fixes

* **cross-stack:** XSTACK-007 judges the locked version of a fleet library ([761e323](https://github.com/mini-app-polis/ecosystem-standards/commit/761e323c1f9faa407c13411e64efe704f897d2b8))

# [7.13.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.12.0...v7.13.0) (2026-10-04)


### Features

* **layout:** written repo layout with LAYOUT-001 and LAYOUT-002 ([7f98ce4](https://github.com/mini-app-polis/ecosystem-standards/commit/7f98ce4b63059b46df73c133e6ecd8d73954776b))
* **testing:** TEST-021 splits Python tests into unit and integration layers ([de0e0f5](https://github.com/mini-app-polis/ecosystem-standards/commit/de0e0f5cdcadb5cd9e5e32bbc267782dbe9b87a1))

# [7.12.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.11.0...v7.12.0) (2026-10-04)


### Bug Fixes

* **versioning:** VER-009 accepts [skip actions] for Cloudflare Pages sites ([c341ad1](https://github.com/mini-app-polis/ecosystem-standards/commit/c341ad1adccae1193da12df43f9a83ef1c1c4bb0))


### Features

* **testing:** reconcile test rules with ADR-012 for the FastAPI services ([b625c1b](https://github.com/mini-app-polis/ecosystem-standards/commit/b625c1b9c370eaed8cd3312d73b53fea5c86b8fb))

# [7.11.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.10.0...v7.11.0) (2026-09-30)


### Features

* **delivery:** CD-010 requires the stalled-queue alarm for queue cogs ([2825cdf](https://github.com/mini-app-polis/ecosystem-standards/commit/2825cdf40f02e6e6ee82d8e13a9510548473d6f3))
* **delivery:** move OPS-008 to CD-036 as CD-010's metrics layer ([6575c7d](https://github.com/mini-app-polis/ecosystem-standards/commit/6575c7ddd401cf18c7767f890a6e87ce23bd6577))

# [7.10.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.9.0...v7.10.0) (2026-09-29)


### Features

* **operations:** OPS-008 requires the shared request-metrics middleware ([f33f360](https://github.com/mini-app-polis/ecosystem-standards/commit/f33f360ce99ab3038ba66986ed766f011b5a312a))

# [7.9.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.8.0...v7.9.0) (2026-09-29)


### Features

* **standards:** test layers, deploy checks and promotion flow from ADR-012 ([0063b86](https://github.com/mini-app-polis/ecosystem-standards/commit/0063b86ff5d47123174024913f961be072d6934b))

# [7.8.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.7.0...v7.8.0) (2026-09-26)


### Features

* trigger cogs run on a schedule, not as a resident process ([d60a11e](https://github.com/mini-app-polis/ecosystem-standards/commit/d60a11e6505e3a3facad5f22de94f7d6e735bb5f))

# [7.7.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.6.0...v7.7.0) (2026-09-24)


### Features

* XSTACK-007 is a per-repo rule ([8b5bdd6](https://github.com/mini-app-polis/ecosystem-standards/commit/8b5bdd6aea762d03e38266829502e7398d7c6ef5))

# [7.6.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.5.0...v7.6.0) (2026-09-24)


### Features

* infrastructure repo type and ADR-010 ([7048dd5](https://github.com/mini-app-polis/ecosystem-standards/commit/7048dd5eedc9a7bb6d8649f4650383c6124aa1a0))

# [7.5.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.4.2...v7.5.0) (2026-09-23)


### Features

* **testing:** TEST-012 applies by repo type, not by opt-in ([8962c3d](https://github.com/mini-app-polis/ecosystem-standards/commit/8962c3d59a788a6d5eafa9d115abc1c7adc8af93))

## [7.4.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.4.1...v7.4.2) (2026-09-23)


### Bug Fixes

* fix ([25f09a9](https://github.com/mini-app-polis/ecosystem-standards/commit/25f09a977ff2ac77ef424f706432026ecb662381))
* fix ([5fa4fa5](https://github.com/mini-app-polis/ecosystem-standards/commit/5fa4fa5fafaf30d57118dabed5b537829d2d5169))

## [7.4.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.4.0...v7.4.1) (2026-09-23)


### Bug Fixes

* **standards:** accept the owning repo's local evaluate.yml call in CD-031 ([4fa70a3](https://github.com/mini-app-polis/ecosystem-standards/commit/4fa70a33c348ac6cfa52d3a19446376bef2c1886))

# [7.4.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.3.0...v7.4.0) (2026-09-23)


### Features

* **standards:** require every release to request its own evaluation (CD-031) ([91d10c4](https://github.com/mini-app-polis/ecosystem-standards/commit/91d10c48f9524004129fc1445298bf30d42d2b2b))

# [7.3.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.2.1...v7.3.0) (2026-09-23)


### Features

* **standards:** split CD-019 receiver obligations into CD-029 and CD-030 ([884cd29](https://github.com/mini-app-polis/ecosystem-standards/commit/884cd29d19b3b10ff1505d66ffc1ebefaae5426e))

## [7.2.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.2.0...v7.2.1) (2026-09-23)


### Bug Fixes

* **standards:** accept Tailwind 4 CSS-first setup in FE-003 ([06b7da3](https://github.com/mini-app-polis/ecosystem-standards/commit/06b7da325f2600a9ec5583c9f96b04bb4b956a3d))

# [7.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.1.0...v7.2.0) (2026-09-22)


### Features

* **ecosystem:** retire the deejaytools monorepo ([ac7fa7f](https://github.com/mini-app-polis/ecosystem-standards/commit/ac7fa7f73801fec6aee10d05f07e6d10d7c56cc1))
* **standards:** codify the timeout, report and infra-CI lessons from the Lambda migration ([3adf5f1](https://github.com/mini-app-polis/ecosystem-standards/commit/3adf5f11bd1dfba1c8dbc4651ccfda82627511c0))
* **standards:** require Terraform state to stay out of git and its versions pinned ([95736d2](https://github.com/mini-app-polis/ecosystem-standards/commit/95736d27b4820f39425a54a22f9ebf6a16588547))

# [7.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.0.1...v7.1.0) (2026-09-22)


### Features

* **standards:** codify the timeout, report and infra-CI lessons from the Lambda migration ([41a222a](https://github.com/mini-app-polis/ecosystem-standards/commit/41a222abda3641d3d03812363987527a4b0acbb5))

## [7.0.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v7.0.0...v7.0.1) (2026-09-22)


### Bug Fixes

* **evaluation:** document queue_consumer and retire the Prefect sources ([8f4c2c1](https://github.com/mini-app-polis/ecosystem-standards/commit/8f4c2c161136e36e7405b37c9ef3b575a0daf898))

# [7.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.18.0...v7.0.0) (2026-09-21)


* feat!: redefine pipeline-cog as a Lambda behind its own queue (ADR-009) ([d77d6b1](https://github.com/mini-app-polis/ecosystem-standards/commit/d77d6b1b48ce8e2bf6742a9e6717319029e709f8))


### BREAKING CHANGES

* pipeline-cog now means an AWS Lambda fed by an SQS
queue declared in infra/. Cogs still on Prefect/Railway fail PIPE-016.

# [6.18.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.17.1...v6.18.0) (2026-09-21)


### Features

* **CD-026:** add deploy to the canonical ci.yml job set ([8076b52](https://github.com/mini-app-polis/ecosystem-standards/commit/8076b520bb2881ea4568316ae8461c0f83c12e23))

## [6.17.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.17.0...v6.17.1) (2026-09-19)


### Bug Fixes

* updating CD-020 and CD-021 drift from migration ([1df2ffe](https://github.com/mini-app-polis/ecosystem-standards/commit/1df2ffef226a6a8f6817d534449d251117b3f487))

# [6.17.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.16.0...v6.17.0) (2026-09-13)


### Features

* **cd-026:** evaluate is a canonical ci job ([0660c63](https://github.com/mini-app-polis/ecosystem-standards/commit/0660c63f8f545427bd43f8dfebde0da8b4c26204))

# [6.16.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.15.4...v6.16.0) (2026-09-13)


### Features

* **taxonomy:** scope release rules to shared-workflows ([91a4d00](https://github.com/mini-app-polis/ecosystem-standards/commit/91a4d00c3e5864bab19b6749f285bf6dba6cddbe))

## [6.15.4](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.15.3...v6.15.4) (2026-09-13)


### Bug Fixes

* calling eval on release ([40614fd](https://github.com/mini-app-polis/ecosystem-standards/commit/40614fdd2d2b08c42b0a31d1624d702c1736fdc2))

## [6.15.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.15.2...v6.15.3) (2026-09-11)


### Bug Fixes

* **catalog:** scope CD-019 (5) and correct the gap status description ([cba2317](https://github.com/mini-app-polis/ecosystem-standards/commit/cba2317968a0a7e233c02307e7001ca33aae1a8b))

## [6.15.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.15.1...v6.15.2) (2026-09-11)


### Bug Fixes

* **catalog:** apply four universal rules everywhere ([a07a376](https://github.com/mini-app-polis/ecosystem-standards/commit/a07a376657289dfaf103d7c2e3a7517f1d11e241))

## [6.15.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.15.0...v6.15.1) (2026-09-11)


### Bug Fixes

* identify the publisher to Cloudflare's browser integrity check ([299154a](https://github.com/mini-app-polis/ecosystem-standards/commit/299154a821aa130af2825a395c74c1f46ea26079))

# [6.15.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.14.0...v6.15.0) (2026-09-11)


### Bug Fixes

* **catalog:** replace empty applies_to on nine CD rules ([da81904](https://github.com/mini-app-polis/ecosystem-standards/commit/da81904f7efaa9776e0580acf9db13145a681b56))


### Features

* publish the compiled catalog on release ([3cbe2c0](https://github.com/mini-app-polis/ecosystem-standards/commit/3cbe2c0e281263ff5f0cf47cdb614aaa8134bef6))

# [6.14.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.13.0...v6.14.0) (2026-09-10)


### Features

* **registry:** register website-astro-wcsmn in ecosystem.yaml ([01dab2a](https://github.com/mini-app-polis/ecosystem-standards/commit/01dab2a89640e310efcddd0fbd9e59dd31ede49e))

# [6.13.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.12.2...v6.13.0) (2026-09-10)


### Features

* add CD-025, CD-026, VER-009 and XSTACK-008; document org and repo fields ([cd2f6a3](https://github.com/mini-app-polis/ecosystem-standards/commit/cd2f6a36b6105b76c406e2aa2e2b0f8b213637e3))

## [6.12.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.12.1...v6.12.2) (2026-09-07)


### Bug Fixes

* disable CD-020 (conflicts with PY-017) ([295e004](https://github.com/mini-app-polis/ecosystem-standards/commit/295e0041843a6d5d9b7cc544d1dd38a297c7878d))

## [6.12.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.12.0...v6.12.1) (2026-09-07)


### Bug Fixes

* distinguish published libraries from deployed services ([1041988](https://github.com/mini-app-polis/ecosystem-standards/commit/1041988c5b298628ccdf6073af35162062002b73))

# [6.12.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.11.0...v6.12.0) (2026-09-06)


### Features

* **py-017:** require the released version to come from a committed file ([eea6966](https://github.com/mini-app-polis/ecosystem-standards/commit/eea6966a4a6241b18d6b67e248767958f36acdd2))

# [6.11.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.10.0...v6.11.0) (2026-09-05)


### Features

* **registry:** record each shared library's distribution name ([9afd546](https://github.com/mini-app-polis/ecosystem-standards/commit/9afd546be667711684ec90104382816cd6be37bb))

# [6.10.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.9.1...v6.10.0) (2026-09-04)


### Features

* **SEC-007:** require automated dependency updates covering every ecosystem used ([7627e02](https://github.com/mini-app-polis/ecosystem-standards/commit/7627e0260c7025fe29601549e8b66d502c24f0e6))

## [6.9.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.9.0...v6.9.1) (2026-09-04)


### Bug Fixes

* **ecosystem:** declare transcription-cog's real repository name ([6bf27f8](https://github.com/mini-app-polis/ecosystem-standards/commit/6bf27f8b183e8b3f8e60fcc581d105d4a9208567))

# [6.9.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.8.0...v6.9.0) (2026-09-04)


### Features

* **ecosystem:** declare deejaytools-com's branch as dev ([f3db103](https://github.com/mini-app-polis/ecosystem-standards/commit/f3db1031adca0a1683b0ba335d4549607b0e34f1))

# [6.8.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.7.0...v6.8.0) (2026-09-04)


### Features

* **security:** call the shared security workflow ([f3d2f74](https://github.com/mini-app-polis/ecosystem-standards/commit/f3d2f740bd07ad260549c9e18ba831dd0990d943))

# [6.7.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.6.0...v6.7.0) (2026-09-04)


### Features

* **ecosystem:** park wiki-curator-cog as development, not active ([c33d864](https://github.com/mini-app-polis/ecosystem-standards/commit/c33d864f2ebf772c42eea21278d09e44c7faa6ef))

# [6.6.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.5.0...v6.6.0) (2026-09-04)


### Bug Fixes

* **delivery:** CD-019 (2) names what the check flags, and exempts retirement records ([fae621b](https://github.com/mini-app-polis/ecosystem-standards/commit/fae621b748ac54e697b4f03add85ff9cf3c07e41))


### Features

* **ecosystem:** register the shared-workflows repo type and .github ([c1430e7](https://github.com/mini-app-polis/ecosystem-standards/commit/c1430e73f07512004362ef45e97983d57a48fc7f))
* **ecosystem:** register wiki-curator-cog ([589ac99](https://github.com/mini-app-polis/ecosystem-standards/commit/589ac9907f6f08ff4111c60151e69bb0aff07359))

# [6.5.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.4.2...v6.5.0) (2026-09-03)


### Features

* **security:** accept a shared workflow in place of an inline step ([1a38a5d](https://github.com/mini-app-polis/ecosystem-standards/commit/1a38a5d1d24711c9d0b796772de7242582163904))

## [6.4.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.4.1...v6.4.2) (2026-09-03)


### Bug Fixes

* **operations:** retire the five rules that only produced paperwork ([56234dc](https://github.com/mini-app-polis/ecosystem-standards/commit/56234dcf14a3d154f7792e1ebe2df550762a5236))

## [6.4.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.4.0...v6.4.1) (2026-09-03)


### Bug Fixes

* **sec-006:** separate the vulnerability severity vocabulary ([6c8b3ab](https://github.com/mini-app-polis/ecosystem-standards/commit/6c8b3ab7cb2bb3dd3c5f9fb0f190b58c56ad7aa7))

# [6.4.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.3.0...v6.4.0) (2026-09-02)


### Features

* add the operational_readiness dimension and OPS-001 through OPS-007 ([a5ac6c1](https://github.com/mini-app-polis/ecosystem-standards/commit/a5ac6c1e85cc650a299c24555d0fd7e085c5caee))

# [6.3.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.2.0...v6.3.0) (2026-09-02)


### Features

* add XSTACK-006 and XSTACK-007, the two ways a repo goes quiet ([cdf4e78](https://github.com/mini-app-polis/ecosystem-standards/commit/cdf4e78e4c27b2306280455d7a25f42a7ce79ca5))

# [6.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.1.0...v6.2.0) (2026-09-02)


### Features

* add the security_posture dimension and SEC-001 through SEC-006 ([3d929d5](https://github.com/mini-app-polis/ecosystem-standards/commit/3d929d5130fd0792e36cac08d414cc7a0bda2185))

# [6.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.0.1...v6.1.0) (2026-09-02)


### Features

* add CD-020, the lockfile is released with the version it locks ([7a8d2e4](https://github.com/mini-app-polis/ecosystem-standards/commit/7a8d2e4ca8ba2be3bfa287cfaba0088c28110c17))

## [6.0.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v6.0.0...v6.0.1) (2026-09-02)


### Bug Fixes

* correct the route counts in ADR-008 ([5128fda](https://github.com/mini-app-polis/ecosystem-standards/commit/5128fda42895c33601cb60c106c96dac604f839b))

# [6.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v5.1.0...v6.0.0) (2026-09-02)


* feat!: replace CD-012 and AUTH-001 with the named-machine-key contract ([4bf81c5](https://github.com/mini-app-polis/ecosystem-standards/commit/4bf81c583390da0a0212031fd814f172553a02c9))


### Bug Fixes

* **auth-003:** specify a check the source scanner can actually run ([870523d](https://github.com/mini-app-polis/ecosystem-standards/commit/870523d1c2f353f9ddb174ddf2dca8c3707818d0))
* **cd-019:** do not flag legitimate Clerk backend-API use ([43bf8bf](https://github.com/mini-app-polis/ecosystem-standards/commit/43bf8bf8bf3877a4e52232482b3a61c036b548a0))


### Features

* register identity and record the auth patterns in the ecosystem inventory ([f87f8b5](https://github.com/mini-app-polis/ecosystem-standards/commit/f87f8b5926ccc6149f84b5e9f3b7792a32252ba3))


### BREAKING CHANGES

* CD-012 and AUTH-001 are retired IDs. evaluator-cog
registers deterministic checks under both — check_clerk_m2m_auth in
engine/deterministic/auth.py and check_auth_py_docstring in
engine/deterministic/docs.py, dispatched from runner.py — and those
checks will emit findings against rule IDs the catalog no longer
contains until they are removed. The CD-012 check also encodes the
inverted requirement: it tells repos to acquire Clerk M2M JWTs and to
replace static keys, which is now backwards. New checks are needed for
CD-019, AUTH-003 and AUTH-004; the AUTH-003 check must enumerate the
route table rather than scan decorator paths. Per-repo evaluator.yaml
files referencing CD-012 or AUTH-001 need updating — evaluator-cog's own
carries a stale CD-012 comment.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HJwgLbtFfS8bbgoZmzikCR

# [5.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v5.0.1...v5.1.0) (2026-05-17)


### Features

* updated with notes restructure ([4af8160](https://github.com/mini-app-polis/ecosystem-standards/commit/4af81606ecef8b680a2304740847393e6cd8022d))

## [5.0.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v5.0.0...v5.0.1) (2026-05-10)


### Bug Fixes

* documentation for pipeline evals ([bf484ea](https://github.com/mini-app-polis/ecosystem-standards/commit/bf484eae59c15f31420b6f8249b581c4eb389f85))

# [5.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.2.2...v5.0.0) (2026-04-23)


### Features

* **py-013:** rework from prescriptive to detective ([acb7e6a](https://github.com/mini-app-polis/ecosystem-standards/commit/acb7e6ad9cf4e01fadc3581a322f184c614d514a))


### BREAKING CHANGES

* **py-013:** PY-013's title, description, and check_notes have
changed meaningfully. Cogs that were failing PY-013 with a deferral
because they use non-file-rename dedup strategies will pass the new
rule cleanly once the checker is updated. Cogs that were passing
PY-013 by matching possible_duplicate_ continue to pass (the
substring 'duplicate' is one of the new signals). No cog should
fail PY-013 post-upgrade that passed pre-upgrade, but the rule's
semantic meaning is different — consumers should re-read the new
description and check_notes.

Made-with: Cursor

## [4.2.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.2.1...v4.2.2) (2026-04-23)


### Bug Fixes

* **meta-001:** declare semantic-release and plugins in package.json devDependencies ([cde35fc](https://github.com/mini-app-polis/ecosystem-standards/commit/cde35fca93aeb357d743a2debc82ef1a00e1e267))

## [4.2.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.2.0...v4.2.1) (2026-04-23)


### Bug Fixes

* **pipe-008:** reclassify to WARN and tighten check_notes to distinguish drift from legitimate patterns ([11241ca](https://github.com/mini-app-polis/ecosystem-standards/commit/11241ca02078cafb8d8462fc1f7c22e55758c448))

# [4.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.1.1...v4.2.0) (2026-04-23)


### Features

* uprev ([9605ba1](https://github.com/mini-app-polis/ecosystem-standards/commit/9605ba1bfa3f6e119c7f4e53d317d5bd88a02a03))

## [4.1.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.1.0...v4.1.1) (2026-04-22)


### Bug Fixes

* false positives from definition of rules ([71527e0](https://github.com/mini-app-polis/ecosystem-standards/commit/71527e0723a57a260257dbed0433ef74d4eea627))

# [4.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v4.0.0...v4.1.0) (2026-04-21)

### Features

- add XSTACK-001 to logger-primitive exemption; add per-repo downgrades to evaluator.yaml schema ([c916c26](https://github.com/mini-app-polis/ecosystem-standards/commit/c916c26de825a8e1f59377324e4460cb37021247))

# [4.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.8.1...v4.0.0) (2026-04-21)

- feat!: applies_to carries a single meaning; remove evaluator-service pseudo-type ([9f84d2b](https://github.com/mini-app-polis/ecosystem-standards/commit/9f84d2bf5b0841092a2ac15e135703607f892d27))
- feat!: schema clarity audit — document all rule fields, formalize traits, specify dispatch precedence ([2d8cea0](https://github.com/mini-app-polis/ecosystem-standards/commit/2d8cea090a3fc572cb79b53f2703505d8340c278))

### Bug Fixes

- **ci:** derive required rule fields from schema.rule_fields instead of hardcoding ([f9ebf29](https://github.com/mini-app-polis/ecosystem-standards/commit/f9ebf29960c291f12a091a1a34b52e8ac9f6f4b7))

### BREAKING CHANGES

- `index.yaml` schema.rule_fields now documents all 11 rule fields (from 1 previously). Traits carry structured `exempts:` and `downgrades:` fields; `pre-rule` trait removed. Statuses reduced to requirement/convention/gap; advisory and idea removed. Rules gain optional `modifies:` field. New `dispatch:` section documents precedence order. See ADR-005. Evaluator-cog must be updated to honor the new schema before the new major version is fully functional.

Made-with: Cursor

- is now optional and means only "repo types the conformance scanner scans for this rule." Rules not tied to repo-source scanning (EVAL-003, MONO-003, EVAL-007) omit the field. The  entry is removed from . Evaluator-cog must be updated to dispatch rules without  based on  content. See ADR-004.

Made-with: Cursor

## [3.8.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.8.0...v3.8.1) (2026-04-21)

### Bug Fixes

- **standards:** add trigger-cog to Python/test rules and shared-library/standards-repo to VER/CD rules; sharpen evaluator-service definition ([e332df6](https://github.com/mini-app-polis/ecosystem-standards/commit/e332df69605423d7fe24b908e7e62bb9ab052835))

# [3.8.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.7.0...v3.8.0) (2026-04-21)

### Features

- splitting prefixes to correct files and formal clean up restructure ([cc4a839](https://github.com/mini-app-polis/ecosystem-standards/commit/cc4a839e7ba5cab12ead48ab9d20552a6d57d73d))

# [3.7.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.6.0...v3.7.0) (2026-04-21)

### Features

- **ci:** enforce META-002, META-005, META-006 in validation; read enums from source ([f32f01e](https://github.com/mini-app-polis/ecosystem-standards/commit/f32f01e157c430529fc5897486560aac2c4a1ba2))

# [3.6.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.5.1...v3.6.0) (2026-04-21)

### Features

- **meta:** add META-006 prefix/file correlation and META-007 append-only IDs. ([e96ea35](https://github.com/mini-app-polis/ecosystem-standards/commit/e96ea35d9f454bf5d44d7dfde474393738b53af4))

## [3.5.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.5.0...v3.5.1) (2026-04-21)

### Bug Fixes

- refactor(standards) apply review clarifications ([fe91cbe](https://github.com/mini-app-polis/ecosystem-standards/commit/fe91cbe355c6742794bf1280c9d72de1a12ed46d))

# [3.5.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.4.2...v3.5.0) (2026-04-21)

### Features

- feat(CD-012), feat(META-005), refactor(standards): prefix sweep, refactor(standards): reorder rules, chore: delete drift tooling, docs: README + ADR-003 ([7eba66e](https://github.com/mini-app-polis/ecosystem-standards/commit/7eba66e59f07aad49f3fbcf244c57c2239bbc6db))

## [3.4.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.4.1...v3.4.2) (2026-04-20)

### Bug Fixes

- api spec ([808a3c5](https://github.com/mini-app-polis/ecosystem-standards/commit/808a3c54af88e0a9923a340df292140f537f895c))

## [3.4.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.4.0...v3.4.1) (2026-04-20)

### Bug Fixes

- clarifying intent on api definitions ([c0b8ed3](https://github.com/mini-app-polis/ecosystem-standards/commit/c0b8ed3fdc30946929c87618a29bc5ef063eddf5))
- yaml ([7bccf94](https://github.com/mini-app-polis/ecosystem-standards/commit/7bccf94d3ce0797defb22ba22a1ae5299820db71))

# [3.4.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.3.0...v3.4.0) (2026-04-19)

### Features

- sharpen 15 fuzzy rules, promote CD-012 (Keystone done), EVAL-003 + MONO-003 (new evaluator-service type), demote 8 principles ([edf5e01](https://github.com/mini-app-polis/ecosystem-standards/commit/edf5e01cb69d28e3ec131da9ac46557f3ccb4763))

# [3.3.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.2.0...v3.3.0) (2026-04-19)

### Features

- sharpen 15 fuzzy rules, promote CD-012 (Keystone done), EVAL-003 + MONO-003 (new evaluator-service type), demote 8 principles ([0230c4e](https://github.com/mini-app-polis/ecosystem-standards/commit/0230c4ec1e3d27d3e40ffa1c2ee67ca17fae91b5))

# [3.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.1.1...v3.2.0) (2026-04-19)

### Features

- four rule splits, META prefix for standards-repo rules, DOC-012 deletion, EVAL-007 scope fix, sharpen eleven rules to checkable, rewrite CD-012 for clarity, upgrade dimensions manifest ([05698ba](https://github.com/mini-app-polis/ecosystem-standards/commit/05698ba4e393bed754d66bd366d9af2bc9e187d5))

## [3.1.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.1.0...v3.1.1) (2026-04-19)

### Bug Fixes

- realign package.json with latest release and fix changelog duplicate ([39b82f6](https://github.com/mini-app-polis/ecosystem-standards/commit/39b82f695eaf2306e4eaac36247bfac39fbe904a))

# [3.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.0.1...v3.1.0) (2026-04-19)

### Features

- document canonical severity and source enums, runtime-resolution pattern for standards_version ([f701aa0](https://github.com/mini-app-polis/ecosystem-standards/commit/f701aa0f8c5aa1247fd29174aa05f54697433174))

## [3.0.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v3.0.0...v3.0.1) (2026-04-06)

### Bug Fixes

- removing exceptions in this repo. each repo now owns their exceptions ([5c7da81](https://github.com/mini-app-polis/ecosystem-standards/commit/5c7da81e7ab45a1a746d75fcac30ba36e5236386))

# [3.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.5.1...v3.0.0) (2026-04-06)

- feat!: v3.0.0 — type/trait taxonomy, federated evaluator.yaml schema, EVAL-008 ([8fe3d42](https://github.com/mini-app-polis/ecosystem-standards/commit/8fe3d422b7d3c2dd255e1455bbe1df3cb0633972))

### Bug Fixes

- update CI applies_to validation to v3.0.0 type names ([8389da2](https://github.com/mini-app-polis/ecosystem-standards/commit/8389da294bd86e70b01b98a7dc8ec1c56dee5a8b))

### BREAKING CHANGES

- applies_to values in all standards files updated from dod_type names to repo type names (new_cog → pipeline-cog, new_fastapi_service → api-service, new_hono_service → api-service, new_frontend_site → static-site, new_react_app → react-app, library → shared-library). Evaluator-cog versions pinned to standards < v3.0.0 will not correctly scope rules by type until updated.

## [2.5.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.5.0...v2.5.1) (2026-04-06)

### Bug Fixes

- **DOC-013:** extend applies_to to frontend site and React app ([59938e6](https://github.com/mini-app-polis/ecosystem-standards/commit/59938e64b2533d374a21892b2459350d7fb7347e))

# [2.5.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.4.2...v2.5.0) (2026-04-05)

### Features

- findings quality pass — false positive fixes, deduplication, missing rules ([48ddf81](https://github.com/mini-app-polis/ecosystem-standards/commit/48ddf8179cb7d3c44a9aca507cd590a92d6c3d60))

## [2.4.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.4.1...v2.4.2) (2026-04-05)

### Bug Fixes

- removing workspace dep causing false positive ([23edf88](https://github.com/mini-app-polis/ecosystem-standards/commit/23edf88cfe46306a5e759970ab92e5d65a71cdc8))

## [2.4.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.4.0...v2.4.1) (2026-04-05)

### Bug Fixes

- updating with monorepo ([2ab79a7](https://github.com/mini-app-polis/ecosystem-standards/commit/2ab79a730c1a4fd5ad631e7e39a7fba29fa4f375))

# [2.4.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.3.1...v2.4.0) (2026-04-05)

### Features

- add monorepo evaluation schema and standards/evaluator drift detection ([3ab2bb9](https://github.com/mini-app-polis/ecosystem-standards/commit/3ab2bb964da1c0e7b6559811a13e3967c30ef1e4))

## [2.3.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.3.0...v2.3.1) (2026-04-05)

### Bug Fixes

- uprev ([5d3471b](https://github.com/mini-app-polis/ecosystem-standards/commit/5d3471b8f9e2162743177665bae91a63bb92189d))

# [2.3.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.2.0...v2.3.0) (2026-04-05)

### Features

- addressing false positives ([86f242d](https://github.com/mini-app-polis/ecosystem-standards/commit/86f242d8371099aa4f347fe2475a99200b2454e2))

# [2.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.1.0...v2.2.0) (2026-04-05)

### Features

- add PIPE-009 runtime concurrency slot requirement for pipeline cogs ([a278caa](https://github.com/mini-app-polis/ecosystem-standards/commit/a278caa606e3b2dd29c1919406c4f6391e37972f))

# [2.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v2.0.0...v2.1.0) (2026-04-04)

### Features

- add PIPE-010 and TEST-013 — retry delays and operational waits sourced from config ([b9f86f6](https://github.com/mini-app-polis/ecosystem-standards/commit/b9f86f666d4595a0dfd50b3a82bc1b019b13ff40))

# [2.0.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.9.1...v2.0.0) (2026-04-04)

- feat!: structured check_exceptions, dod_type mapping, applies_to on all rules ([f1e3ec5](https://github.com/mini-app-polis/ecosystem-standards/commit/f1e3ec5fb74c2342d45660717a615225e35b42b7))

### Features

- add 9 new rules — CORS, health endpoint, migrations, async SQLAlchemy, pnpm, env var naming, Cloudflare Pages, Prefect serve(), releaserc assets ([438e47a](https://github.com/mini-app-polis/ecosystem-standards/commit/438e47af7ab1444629fbee1b28e3fe5127688310))

### BREAKING CHANGES

- check_exceptions migrated from flat string list to
{rule, reason} objects. ecosystem.yaml adds dod_type to all active
services. All standards rules now have applies_to field. Evaluator-cog
must be updated to handle new schema before conformance checks resume.

Made-with: Cursor

## [1.9.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.9.0...v1.9.1) (2026-04-04)

### Bug Fixes

- remove hand-written CHANGELOG section, add repo to ecosystem inventory, enforce checkable/check_notes in CI ([dfff725](https://github.com/mini-app-polis/ecosystem-standards/commit/dfff725104bc7f51b45c1a6d41cb17bc9a6bc41c))

# [1.9.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.8.0...v1.9.0) (2026-04-04)

### Features

- add check_notes to 14 LLM-assisted rules — checkable coverage 65% → 77% ([f874824](https://github.com/mini-app-polis/ecosystem-standards/commit/f87482485c95d847ab9e564e174175619bd166b7))

# [1.8.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.7.2...v1.8.0) (2026-04-04)

### Features

- add check_notes to 20 uncheckable rules — checkable coverage 46% → 65% ([9530f3f](https://github.com/mini-app-polis/ecosystem-standards/commit/9530f3ff889946b976f32f02ad68a40476cf8054))

## [1.7.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.7.1...v1.7.2) (2026-04-04)

### Bug Fixes

- ecosystem cleanup — check_exceptions, retired services, index changelog, rule ordering ([3aee88b](https://github.com/mini-app-polis/ecosystem-standards/commit/3aee88b2c434f4d50f75056fceed5d2750444169))

## [1.7.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.7.0...v1.7.1) (2026-04-04)

### Bug Fixes

- cleanup ([b3633a5](https://github.com/mini-app-polis/ecosystem-standards/commit/b3633a5ce4572c079aa0172de5a4bae7107b62e4))
- cleanup ([c8df968](https://github.com/mini-app-polis/ecosystem-standards/commit/c8df96813319cee46f5ab3d6fd60ca2da145204c))
- cleanup ([8770b53](https://github.com/mini-app-polis/ecosystem-standards/commit/8770b539ac6a99453b82d8caf39aee657cac3871))

# [1.7.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.6.3...v1.7.0) (2026-04-04)

### Bug Fixes

- yaml formatting ([a831641](https://github.com/mini-app-polis/ecosystem-standards/commit/a8316410769b14e7a911ae37feac947f489f67a5))

### Features

- add notes-ingest-cog to ecosystem inventory and fix: scope CD-007 to trigger cogs only ([c6a809f](https://github.com/mini-app-polis/ecosystem-standards/commit/c6a809f2c283367bebce29baa04182cdf2a62aca))

## [1.6.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.6.2...v1.6.3) (2026-04-03)

### Bug Fixes

- scope CD-007 to trigger cogs only ([5ee6718](https://github.com/mini-app-polis/ecosystem-standards/commit/5ee6718524f790d08c4182f3531e1f4973acd534))

## [1.6.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.6.1...v1.6.2) (2026-04-02)

### Bug Fixes

- static site detection ([d54f674](https://github.com/mini-app-polis/ecosystem-standards/commit/d54f67456e2d24714408aa6f032ff5b7082c7444))

## [1.6.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.6.0...v1.6.1) (2026-04-02)

### Bug Fixes

- suppress DOC-013 Python README check on TypeScript services ([4139e96](https://github.com/mini-app-polis/ecosystem-standards/commit/4139e96648b64f3f6df298061fad5a3580476436))

# [1.6.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.5.0...v1.6.0) (2026-03-31)

### Features

- add check_exceptions and cog_subtype to ecosystem inventory ([a390c27](https://github.com/mini-app-polis/ecosystem-standards/commit/a390c270ea6fe73fd3fe28cd20f8a4476f57bf9a))

# [1.5.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.4.0...v1.5.0) (2026-03-30)

### Features

- add deejaytools-com to ecosystem inventory, mark kaiano-ts-utils active. ([228c6f2](https://github.com/mini-app-polis/ecosystem-standards/commit/228c6f235b9be15e8a8b44a32db0b447f5331da7))

# [1.4.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.3.1...v1.4.0) (2026-03-29)

### Features

- mark kaiano-ts-utils as active ([3a68ca1](https://github.com/mini-app-polis/ecosystem-standards/commit/3a68ca142724fc28789e1cc290cedbc9514e1e5f))

## [1.3.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.3.0...v1.3.1) (2026-03-29)

### Bug Fixes

- updating plans for evaluation ([9b5a5d9](https://github.com/mini-app-polis/ecosystem-standards/commit/9b5a5d97d57c21962706460f605402910132db8a))

# [1.3.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.5...v1.3.0) (2026-03-29)

### Features

- adding content for feature flag and secret management ([f9d0166](https://github.com/mini-app-polis/ecosystem-standards/commit/f9d0166e8d747dadb7c907dc524e603a910e30e8))

## [1.2.5](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.4...v1.2.5) (2026-03-28)

### Bug Fixes

- use findngs update ([87a6c2f](https://github.com/mini-app-polis/ecosystem-standards/commit/87a6c2f4cc5d6cc0b54ecd67f8bb200cc84b33dd))

## [1.2.4](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.3...v1.2.4) (2026-03-28)

### Bug Fixes

- update gap findings ([3e8d279](https://github.com/mini-app-polis/ecosystem-standards/commit/3e8d27902df407fd1183362e825c9aea82fd34c5))

## [1.2.3](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.2...v1.2.3) (2026-03-28)

### Bug Fixes

- updating with use findings ([d15384e](https://github.com/mini-app-polis/ecosystem-standards/commit/d15384e539c4371be9a06b12e04a1ea70cda51bc))

## [1.2.2](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.1...v1.2.2) (2026-03-28)

### Bug Fixes

- updating with use findings ([32b3e32](https://github.com/mini-app-polis/ecosystem-standards/commit/32b3e32235939d2c80fb896df8e835d1105d71f0))

## [1.2.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.2.0...v1.2.1) (2026-03-28)

### Bug Fixes

- minor clean up of terminology references ([15a46fc](https://github.com/mini-app-polis/ecosystem-standards/commit/15a46fcb61330695c20cd2677852c2c29af52622))

# [1.2.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.1.0...v1.2.0) (2026-03-28)

### Features

- adding terminology and new project expectations ([5ef303a](https://github.com/mini-app-polis/ecosystem-standards/commit/5ef303abd4c821553851deba512d21504cf6d880))

# [1.1.0](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.0.1...v1.1.0) (2026-03-28)

### Features

- orchestration architecture, logging standards, ecosystem inventory, service renames ([5250010](https://github.com/mini-app-polis/ecosystem-standards/commit/5250010800a354cd94bb33a7f7bdf75b668d27fe))

## [1.0.1](https://github.com/mini-app-polis/ecosystem-standards/compare/v1.0.0...v1.0.1) (2026-03-27)

### Bug Fixes

- clean up ([d5e5559](https://github.com/mini-app-polis/ecosystem-standards/commit/d5e5559cbf9c8c00352a7e14eefbcb06fab0e326))

# 1.0.0 (2026-03-27)

### Bug Fixes

- moving definition of done ([0822b79](https://github.com/mini-app-polis/ecosystem-standards/commit/0822b79a2cc164ac0aaf628fb8b9aa9a6a332c5c))

### Features

- first workable draft ([974f5d0](https://github.com/mini-app-polis/ecosystem-standards/commit/974f5d0b5e4ce5fd1be4a2979615888e7bc614c1))
