# Changelog

All notable changes to netbox-kea-ng are documented in this file.

This project follows [Conventional Commits](https://www.conventionalcommits.org/) and
uses [Semantic Versioning](https://semver.org/). python-semantic-release writes every
entry below from the commits on `main` and inserts each new release directly under the
marker, so nothing here is edited by hand.

Entries for v1.0.4 and earlier are empty. They are the release tags of
[devon-mar/netbox-kea](https://github.com/devon-mar/netbox-kea), which this project
forked, and predate its conventional-commit history.

<!-- version list -->

## v3.15.3 (2026-12-24)

### Bug Fixes

- Lock an existing DHCP plugin row before the DHCP Import saves it
  ([`251210e`](https://github.com/marcinpsk/netbox-kea-ng/commit/251210e0a2536caf311d97512b1505c786f1ed31))

- Refuse the DHCP Import when a Subnet that holds a wanted ID is deleted
  ([`7f4c9c7`](https://github.com/marcinpsk/netbox-kea-ng/commit/7f4c9c77b96ac8b865193d158cc2d73a48919a10))

### Chores

- **deps**: Bump the github-actions group with 3 updates
  ([`c627d72`](https://github.com/marcinpsk/netbox-kea-ng/commit/c627d72700a5df32ba267c5be4614d5660d5b13d))

- **deps-dev**: Bump markdown from 3.11 to 3.11.4
  ([`c77c1a1`](https://github.com/marcinpsk/netbox-kea-ng/commit/c77c1a14e35048832957fb620a1899198da0c27f))

- **deps-dev**: Bump pymdown-extensions from 12.1 to 14.0
  ([`2f68b7a`](https://github.com/marcinpsk/netbox-kea-ng/commit/2f68b7a22681cc72dde83fe96af4b6e09bbdd725))

- **deps-dev**: Bump pytest-xdist from 3.8.0 to 3.9.0
  ([`e4af39f`](https://github.com/marcinpsk/netbox-kea-ng/commit/e4af39f8d0322462075564235be24f0ae587a974))

- **deps-dev**: Bump types-pyyaml
  ([`e03454b`](https://github.com/marcinpsk/netbox-kea-ng/commit/e03454b55025218b4766845d5c3981bdf569b718))

- **opengrep**: Allow getattr() of an own attribute with a listed private name
  ([`250e626`](https://github.com/marcinpsk/netbox-kea-ng/commit/250e626238574e2275d3d0a3d37afc48b47ca96a))

### Testing

- Give the mapping index plan test enough rows to have one cheapest index
  ([`4b7c3c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/4b7c3c9e7aed1c3ae78e546ebda2d3d94f8ede36))


## v3.15.2 (2026-12-19)

### Bug Fixes

- Keep code examples out of the docs media placeholders
  ([`765054d`](https://github.com/marcinpsk/netbox-kea-ng/commit/765054d050011c4e6864601c406d4c22c12257c7))

- Read admonition edge cases in the docs media placeholders as zensical does
  ([`0330b07`](https://github.com/marcinpsk/netbox-kea-ng/commit/0330b07d44be3dc50334000d84dcf0b3d1789de9))

### Chores

- **deps**: Bump django
  ([`88b2846`](https://github.com/marcinpsk/netbox-kea-ng/commit/88b284678fda3c843c2829d45539abce60792031))

- **deps**: Bump filelock
  ([`dbdc722`](https://github.com/marcinpsk/netbox-kea-ng/commit/dbdc722e0cb78fdef719a673c04d47c862b463ff))

- **deps**: Bump the github-actions group with 2 updates
  ([`3acb43c`](https://github.com/marcinpsk/netbox-kea-ng/commit/3acb43c477b20008dfe1741d1150e5e9a9ba0979))

- **deps-dev**: Bump cryptography from 51.0.0 to 51.0.1
  ([`582c700`](https://github.com/marcinpsk/netbox-kea-ng/commit/582c7009273f979891dda026dbb95803124df5ff))

- **deps-dev**: Bump playwright from 1.65.2 to 1.65.3
  ([`fc3888c`](https://github.com/marcinpsk/netbox-kea-ng/commit/fc3888c63c3edf5b12c32f985d31bdaf5d172a68))

- **deps-dev**: Bump tree-sitter from 0.26.1 to 0.27.0
  ([`686251a`](https://github.com/marcinpsk/netbox-kea-ng/commit/686251ab97854f2b61483998f9db37f4de175507))

- **deps-dev**: Bump types-pyyaml
  ([`e82c7f0`](https://github.com/marcinpsk/netbox-kea-ng/commit/e82c7f0cf04075d85dc7d6eca7a960727fb8446f))

- **deps-dev**: Bump zensical from 0.1.3 to 0.1.7
  ([`1bc0867`](https://github.com/marcinpsk/netbox-kea-ng/commit/1bc08672761f09dbfef6759a08acac5134d67b21))

### Continuous Integration

- Give the lint docs build a placeholder for each captured image
  ([`e25901b`](https://github.com/marcinpsk/netbox-kea-ng/commit/e25901be461b97fb2454c2e8d91f8463210f2598))

### Refactoring

- Render the pages with Python-Markdown in the docs media placeholders
  ([`4f566cd`](https://github.com/marcinpsk/netbox-kea-ng/commit/4f566cd737c010c50ab9fcd31fc6732b45000eba))


## v3.15.1 (2026-12-06)

### Bug Fixes

- Keep the Shared Network choice of a form shown without the list
  ([`5b18564`](https://github.com/marcinpsk/netbox-kea-ng/commit/5b18564dc0c33578103eb5a482aff74c7a48a7d0))

- Open a Subnet change page only when its write can run
  ([`c696bfa`](https://github.com/marcinpsk/netbox-kea-ng/commit/c696bfaa168555ec2cc92f232ee529751197527d))

- Read the Catalogue again for the Pool add Reservation warning
  ([`6a9c749`](https://github.com/marcinpsk/netbox-kea-ng/commit/6a9c749829c3fd5e2b1a37641da6aed5e93462e8))

- Read the Pool add warning Catalogue without the display cache
  ([`aa7ef1e`](https://github.com/marcinpsk/netbox-kea-ng/commit/aa7ef1e9f96854af91f61d847d13d872eba3b61a))

- Refuse a Subnet edit page without the Shared Network list
  ([`7faabfa`](https://github.com/marcinpsk/netbox-kea-ng/commit/7faabfa8816c5e2bb4dabfac198a614a1d681b80))

- Run the candidate checks of set_subnet_options in its prepare read
  ([`ccff4b6`](https://github.com/marcinpsk/netbox-kea-ng/commit/ccff4b6b58fe1f9365113dfa6782aa4ffe0aebe1))

### Chores

- **deps**: Bump astral-sh/setup-uv
  ([`f0182a6`](https://github.com/marcinpsk/netbox-kea-ng/commit/f0182a6e964c230661363d45de0f913ce636a33d))

- **deps**: Bump astral-sh/setup-uv
  ([`467ea70`](https://github.com/marcinpsk/netbox-kea-ng/commit/467ea701dd586dbaf3f76d67b027f5d0c53f79e7))

- **deps**: Bump netboxlabs-netbox-branching in /.github
  ([`0cea97f`](https://github.com/marcinpsk/netbox-kea-ng/commit/0cea97f7d9fb0b926822cd27e7e381aa7f5a1fff))

- **deps**: Bump pyyaml from 6.0.3 to 6.0.4
  ([`e07cbfd`](https://github.com/marcinpsk/netbox-kea-ng/commit/e07cbfde208f5118be2bad21edf803c543146834))

- **deps**: Bump the github-actions group with 2 updates
  ([`84637b9`](https://github.com/marcinpsk/netbox-kea-ng/commit/84637b92b18804dfbf07a71babca2785b51e165c))

- **deps-dev**: Bump cryptography from 50.0.2 to 51.0.0
  ([`5b60873`](https://github.com/marcinpsk/netbox-kea-ng/commit/5b6087396e20ba3e60c627e85e95f00891343dd6))

- **deps-dev**: Bump imageio-ffmpeg from 0.8.1 to 0.8.2
  ([`41dc32d`](https://github.com/marcinpsk/netbox-kea-ng/commit/41dc32d234473d3e24221c51d6f793f0cdf73052))

- **deps-dev**: Bump playwright from 1.65.0 to 1.65.2
  ([`e5a8b9d`](https://github.com/marcinpsk/netbox-kea-ng/commit/e5a8b9d4283dbaa57db68c21878dbd4eb8337d0b))

- **deps-dev**: Bump ruff from 0.17.3 to 0.17.5
  ([`18dd307`](https://github.com/marcinpsk/netbox-kea-ng/commit/18dd3073970e12748c65459ee4da6be8e5fde03b))

- **deps-dev**: Bump ruff from 0.17.5 to 0.17.6
  ([`9cfb0fa`](https://github.com/marcinpsk/netbox-kea-ng/commit/9cfb0fa29495bc3ea88f517e4e209cef28f593bc))

- **deps-dev**: Bump types-pyyaml
  ([`2b92aa3`](https://github.com/marcinpsk/netbox-kea-ng/commit/2b92aa3cf5352d0a5060b915da756d70a1fd5cc4))

- **deps-dev**: Bump types-pyyaml
  ([`fb95001`](https://github.com/marcinpsk/netbox-kea-ng/commit/fb95001f19e9d1b9b4d6e793a86fdb78f972598a))

- **deps-dev**: Bump zensical from 0.1.1 to 0.1.2
  ([`330463d`](https://github.com/marcinpsk/netbox-kea-ng/commit/330463d8ff9ed655b44f9f7d8b7bd70974ebd649))

- **deps-dev**: Bump zensical from 0.1.2 to 0.1.3
  ([`66af231`](https://github.com/marcinpsk/netbox-kea-ng/commit/66af2313dc8cc5ac7bdb21042dcede50ea473b17))

### Documentation

- Amend ADR 0005 with the prepare read of a Subnet change page
  ([`5d6f17f`](https://github.com/marcinpsk/netbox-kea-ng/commit/5d6f17f8c5f16c4e02b6fbd35092b6347ac7ec10))

### Testing

- Catch age rounding and the Server order in the read age tests
  ([`55d924f`](https://github.com/marcinpsk/netbox-kea-ng/commit/55d924f6b186ac0acea1aa5e865c16d069636606))

- Check that a change page open keeps the display cache generations
  ([`36a0e75`](https://github.com/marcinpsk/netbox-kea-ng/commit/36a0e75c9a5ed2f0fe33ff8dd111787879fc4f7f))

- Prove that a change page reads Kea live and leaves the display cache
  ([`31e9bf8`](https://github.com/marcinpsk/netbox-kea-ng/commit/31e9bf8ee6d20f6897b85166e110e21d6dd786f8))

- Stop the clocks in the Reservation read age tests
  ([`0fb357a`](https://github.com/marcinpsk/netbox-kea-ng/commit/0fb357a0f9fbc3db595114c1dc8e235c8434c9c5))

- Type the option-data fixture of the parity table
  ([`77e51e9`](https://github.com/marcinpsk/netbox-kea-ng/commit/77e51e99dbc606c03a533ca91a28a961daa60f0b))

- Type the selector helper and the failing cache of the change page tests
  ([`849dcd2`](https://github.com/marcinpsk/netbox-kea-ng/commit/849dcd212abe5eb20ffd591283a9af5e6716cfc4))


## v3.15.0 (2026-11-18)

### Bug Fixes

- **opengrep**: Report a nested call after a function-local mutation import
  ([`b0bc81c`](https://github.com/marcinpsk/netbox-kea-ng/commit/b0bc81c26b88a67137837a8c0ce2155790789a65))

- **opengrep**: Stop reporting a parameter call before a local import of its name
  ([`69bdb60`](https://github.com/marcinpsk/netbox-kea-ng/commit/69bdb6081f25b2e2bd9b60d77faa878b73f93ffd))

### Chores

- **deps**: Bump soupsieve
  ([`c09aa21`](https://github.com/marcinpsk/netbox-kea-ng/commit/c09aa211713314137f249899b3b0a57c40d3f47b))


## v3.14.2 (2026-11-15)

### Bug Fixes

- **dhcp-import**: Import the Reservation record that Kea serves
  ([`df5466c`](https://github.com/marcinpsk/netbox-kea-ng/commit/df5466c37138e948f76a7008c838b4035edde384))

- **dhcp-import**: Keep the Reservation results of the written store change
  ([`1616160`](https://github.com/marcinpsk/netbox-kea-ng/commit/1616160b23fa8c971a64872efb70533c49f67984))

- **dhcp-import**: The written store holds the DHCP server and each skipped Option
  ([`eff41bb`](https://github.com/marcinpsk/netbox-kea-ng/commit/eff41bb293bb8e6f23007651746917315c9c4a16))

- **ipam**: Claim only the Reservation record that Kea serves
  ([`26cc8f9`](https://github.com/marcinpsk/netbox-kea-ng/commit/26cc8f9f6871231edf4e611053ea955fa2345ae1))

### Chores

- **deps**: Bump pydantic from 2.14.2 to 2.14.3
  ([`425e5c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/425e5c9205bb12999011f4adf3fd1d5bd7d3001b))

- **deps-dev**: Bump markdown-it-py from 4.2.0 to 4.3.0
  ([`aa5c57a`](https://github.com/marcinpsk/netbox-kea-ng/commit/aa5c57adfc60ba83283b180cd93a314c46deb894))

- **deps-dev**: Bump playwright from 1.64.1 to 1.65.0
  ([`8354153`](https://github.com/marcinpsk/netbox-kea-ng/commit/83541539ec39880fa11496e4bbb6197a1215fcb6))

- **deps-dev**: Bump tree-sitter from 0.26.0 to 0.26.1
  ([`4726c82`](https://github.com/marcinpsk/netbox-kea-ng/commit/4726c82aeba7e9cd827baf909847ca23f6693326))

- **deps-dev**: Bump zensical from 0.0.74 to 0.1.1
  ([`bb1fd24`](https://github.com/marcinpsk/netbox-kea-ng/commit/bb1fd2410c3552e571cd8603aa0689211df250b1))

### Documentation

- Pin the reverted MAC event of a sync row as an accepted limit
  ([`1cf5859`](https://github.com/marcinpsk/netbox-kea-ng/commit/1cf585975b9e563f493378b22ec9e0344563061d))

### Refactoring

- **dhcp-import**: One written store per run replaces the mutated hand-offs
  ([`08b4541`](https://github.com/marcinpsk/netbox-kea-ng/commit/08b4541050511fc4df371e06ac9380baff9705ec))

- **dhcp-import**: The plan names the children of each object
  ([`1ce0c60`](https://github.com/marcinpsk/netbox-kea-ng/commit/1ce0c60de1275f8b668bcd8fa6a5d44ada835372))

- **ipam**: One address row step for claim and reconcile
  ([`b56f66b`](https://github.com/marcinpsk/netbox-kea-ng/commit/b56f66b84572ddd6b091578d704aa213e077e9e4))

### Testing

- Provoke the Reservation add row error with a failed IP address write
  ([`b279d3b`](https://github.com/marcinpsk/netbox-kea-ng/commit/b279d3b2cb31df9ace18cf6dfe6adb4f88cb466f))

- Run the hand-built DHCP Import hand-offs through the import
  ([`db349c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/db349c94e482a750eac9a08d5acd424c20c1145c))

- **dhcp-import**: Check the served Options after a shadowed record is replaced
  ([`771d699`](https://github.com/marcinpsk/netbox-kea-ng/commit/771d699c87f68dc9668a7f59c1f76f4cd4376728))

- **ipam**: Run the concurrent Reservation imports through import_server_config
  ([`8168525`](https://github.com/marcinpsk/netbox-kea-ng/commit/81685250166838460c19c7f8b854dff761bbd226))

- **ipam**: Skip the two concurrent import tests without netbox_dhcp
  ([`1f875b8`](https://github.com/marcinpsk/netbox-kea-ng/commit/1f875b871f09895e2deed9770e2c7cadc78caaab))

- **sync**: Check the per-row event batch of a bulk sync with two Reservations
  ([`143e082`](https://github.com/marcinpsk/netbox-kea-ng/commit/143e08216b65f55cf79cded63308eb985bbe7cce))


## v3.14.1 (2026-11-12)

### Bug Fixes

- **opengrep**: See a Server permission passed to has_perm() by keyword
  ([`c576241`](https://github.com/marcinpsk/netbox-kea-ng/commit/c5762414e73f2355bcf17ecd0d90ca68e6e9e303))

- **views**: Apply the refusal rule to every Server route and permitted Server
  ([`9235f11`](https://github.com/marcinpsk/netbox-kea-ng/commit/9235f110690971f8661c93b9999d0db76fb77141))

- **views**: Keep the disabled-family page off views of the whole Server
  ([`d535498`](https://github.com/marcinpsk/netbox-kea-ng/commit/d5354987c857f9e7858b9b196a1e83752188b6fd))

- **views**: Refuse every method of the Server switch on a hidden Server
  ([`f0253c0`](https://github.com/marcinpsk/netbox-kea-ng/commit/f0253c095089c52dffdc249af039688fd9d3f1e0))

### Documentation

- Run Now and the Sync toggle need view and change permission on the Server
  ([`286f374`](https://github.com/marcinpsk/netbox-kea-ng/commit/286f374fe2a7b5c79dbb5d057a3cbaaf211197ea))

### Refactoring

- Make every private name that another module imports public
  ([`119fd62`](https://github.com/marcinpsk/netbox-kea-ng/commit/119fd62a71df4803e3baa362d2543066b8b768fe))

- **views**: Drop the login mixin behind the gate and share the writable set
  ([`528d0db`](https://github.com/marcinpsk/netbox-kea-ng/commit/528d0db4c2bef4e7ed3715a90a432b39c9c88fdc))

- **views**: One Server access gate for every Server view
  ([`44ded7f`](https://github.com/marcinpsk/netbox-kea-ng/commit/44ded7f29ac92e7d42a5c52cb020f1ef1f48a0c7))

### Testing

- **branching**: Expect no Create Reservation link on the IP page in a branch
  ([`06b4320`](https://github.com/marcinpsk/netbox-kea-ng/commit/06b4320d2b9d375869bf473edc95a32f0fadd25e))


## v3.14.0 (2026-11-12)

### Bug Fixes

- Allow an OpenGrep message code span that ends in a backslash
  ([`22d57ff`](https://github.com/marcinpsk/netbox-kea-ng/commit/22d57ffbba4401c0f8e531ec550117553dd91f83))

- Exit 0 after the OpenGrep README script writes the table
  ([`a9ac404`](https://github.com/marcinpsk/netbox-kea-ng/commit/a9ac404a21cb0d290c3ae78f2f68f9a05580b404))

- Leave Server persist_config out of GraphQL, as on the REST API
  ([`6dbb19d`](https://github.com/marcinpsk/netbox-kea-ng/commit/6dbb19deb26c643409ede3f5a90530253e1e6357))

- Read OpenGrep README code spans and markers as GitHub does
  ([`9e75a21`](https://github.com/marcinpsk/netbox-kea-ng/commit/9e75a214bbd3a32a553ba2d5d4824639a28e1a51))

### Build System

- Require netaddr 1.3.0 or later, with no upper bound
  ([`9cefb1e`](https://github.com/marcinpsk/netbox-kea-ng/commit/9cefb1eeac93bb29f1a96633d4b6d17b0f38b21e))

### Documentation

- Say that a failed Option write leaves the import receipt
  ([`034b2c6`](https://github.com/marcinpsk/netbox-kea-ng/commit/034b2c64f54d1ed6bd84316c29053fa93ef7aaaf))

- Say that the Server API fields leave out persist_config
  ([`279f0d4`](https://github.com/marcinpsk/netbox-kea-ng/commit/279f0d489037af87cb1ba91fb19f1419f0c7ec04))

- Say when a skipped Reservation leaves the delegated-prefix source incomplete
  ([`cf31df6`](https://github.com/marcinpsk/netbox-kea-ng/commit/cf31df6e53da160d6a8eddef4a7d22a0bfaa6593))

- Write the OpenGrep README rules table from the ruleset
  ([`c8e835a`](https://github.com/marcinpsk/netbox-kea-ng/commit/c8e835a01d78430c9f78c1fd4df401e1d27f5de3))

### Features

- Journal and signal a Lease edit, as a Lease add and delete do
  ([`31a0d75`](https://github.com/marcinpsk/netbox-kea-ng/commit/31a0d7563205481abfe5b5d5b50defb9323038a1))

### Refactoring

- **dhcp-import**: One record of IPAM claim outcomes
  ([`49bacf7`](https://github.com/marcinpsk/netbox-kea-ng/commit/49bacf71d0a1a1102f87e9fac06f625a8778d547))

### Testing

- Count a twice-claimed delegated Prefix disagreement once
  ([`188c78d`](https://github.com/marcinpsk/netbox-kea-ng/commit/188c78d3edaf00707b7d2cd2a7139002d5a617d6))

- Narrow the Reservation step of the skipped-Reservation helper for mypy
  ([`4aa465e`](https://github.com/marcinpsk/netbox-kea-ng/commit/4aa465e58d636480a8563af90939a83ce74d39c4))


## v3.13.2 (2026-11-10)

### Chores

- **deps**: Bump netboxlabs-netbox-branching in /.github
  ([`1241acd`](https://github.com/marcinpsk/netbox-kea-ng/commit/1241acda017da405a13e2f0e5a6484b3f032fad3))

- **deps**: Bump netboxlabs-netbox-branching in /.github
  ([`2291908`](https://github.com/marcinpsk/netbox-kea-ng/commit/229190874ce7f554640ebb13f62af89268b54f6e))

- **deps**: Bump the github-actions group with 2 updates
  ([`928f5fe`](https://github.com/marcinpsk/netbox-kea-ng/commit/928f5fe334109f5c6d8eeafe5d2231f2ea05f973))

- **deps-dev**: Bump djangorestframework-stubs from 3.18.0 to 3.18.1
  ([`4fea983`](https://github.com/marcinpsk/netbox-kea-ng/commit/4fea9831685a3d0212d175b1665bf360a70837f3))

- **deps-dev**: Bump djangorestframework-stubs from 3.18.1 to 3.18.2
  ([`4b63c20`](https://github.com/marcinpsk/netbox-kea-ng/commit/4b63c20cf098e5926ab0b458fa53a4023234e4b5))

- **deps-dev**: Bump imageio-ffmpeg from 0.7.0 to 0.8.0
  ([`69b2a2d`](https://github.com/marcinpsk/netbox-kea-ng/commit/69b2a2d4b12922ce59633eac6b379655b71189cf))

- **deps-dev**: Bump imageio-ffmpeg from 0.8.0 to 0.8.1
  ([`7eb8fd1`](https://github.com/marcinpsk/netbox-kea-ng/commit/7eb8fd1c18e16aee3df61bf7ec9ad8fa4d7f4569))

- **deps-dev**: Bump reuse from 6.2.0 to 6.3.0
  ([`9e6f15e`](https://github.com/marcinpsk/netbox-kea-ng/commit/9e6f15e1bbde0999c72174cea16928af20003d6b))

- **deps-dev**: Bump types-pyyaml
  ([`9292e27`](https://github.com/marcinpsk/netbox-kea-ng/commit/9292e27b017912f94a9b31110f8574da1c121f69))

- **deps-dev**: Bump types-pyyaml
  ([`50d84aa`](https://github.com/marcinpsk/netbox-kea-ng/commit/50d84aa9efe094a724e0e10344c08dd511ef69fa))

- **deps-dev**: Bump zensical from 0.0.69 to 0.0.74
  ([`e385368`](https://github.com/marcinpsk/netbox-kea-ng/commit/e385368818f6936180527d97898b337b26c7bd7c))

### Testing

- Match the netbox-branching 1.2.2 unready-branch refusal
  ([`d3d14c3`](https://github.com/marcinpsk/netbox-kea-ng/commit/d3d14c3d7ab9879dd98e8e8b150730e23114391e))


## v3.13.1 (2026-11-05)

### Bug Fixes

- **deps**: Drop mypy-baseline again after the main merge restored it
  ([`84b9721`](https://github.com/marcinpsk/netbox-kea-ng/commit/84b972138b7ed2efc0ee76008470b8067117af45))

### Documentation

- Say that the mypy gate skips untyped function bodies
  ([`6793238`](https://github.com/marcinpsk/netbox-kea-ng/commit/67932380bbe43c73fb15fc3acaee557b80ded279))

### Testing

- Render the lease lifetime cells, including the infinite lifetime
  ([`c797943`](https://github.com/marcinpsk/netbox-kea-ng/commit/c7979430ec85374d364a4f0c10b0f325e01c7135))


## v3.13.0 (2026-11-05)

### Bug Fixes

- **migrations**: Keep a malformed IPAM observation receipt in migration 0032
  ([`53b1ce0`](https://github.com/marcinpsk/netbox-kea-ng/commit/53b1ce0862528adff516cad601873b51b954bcdf))

- **migrations**: Let 0032 reverse to 0031 with any Mapping that 0031 holds
  ([`dd3c80f`](https://github.com/marcinpsk/netbox-kea-ng/commit/dd3c80f7bdc07afeb19988cb1a307ac7a54744d1))

### Chores

- **deps**: Bump https://github.com/compilerla/conventional-pre-commit
  ([`fceed84`](https://github.com/marcinpsk/netbox-kea-ng/commit/fceed8444218a204587d950703eeafec3f4087a6))

- **deps**: Bump pydantic from 2.14.1 to 2.14.2
  ([`3f1e130`](https://github.com/marcinpsk/netbox-kea-ng/commit/3f1e13048b9408c08729e8a87ea746d1f1e194b2))

- **deps-dev**: Bump mypy from 2.3.1 to 2.4.1
  ([`ab392a3`](https://github.com/marcinpsk/netbox-kea-ng/commit/ab392a3785219f76c5d30c186fdb35270db0a8f9))

- **deps-dev**: Bump pre-commit from 4.6.2 to 4.7.0
  ([`a66a6d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/a66a6d654562b6cdda2f479ea187fca1c7502ec7))

- **deps-dev**: Bump pynetbox from 7.8.0 to 7.9.0
  ([`eef9552`](https://github.com/marcinpsk/netbox-kea-ng/commit/eef95525c08d4de16fb76d02f335dcf1fe8bec6d))

- **deps-dev**: Bump types-requests
  ([`2f46d45`](https://github.com/marcinpsk/netbox-kea-ng/commit/2f46d451a62c38264ffcb92d1dea61645ac71017))

### Features

- **server**: Probe only the DHCP services whose connection changed
  ([`f548161`](https://github.com/marcinpsk/netbox-kea-ng/commit/f548161ca4bbdb7064dc385d464d43363fd74c19))

### Refactoring

- **dhcp-import**: Add a public plugin_model lookup
  ([`7171e0c`](https://github.com/marcinpsk/netbox-kea-ng/commit/7171e0cddc7740926a81ee4224801a1885a788c5))

- **dhcp-import**: Give the DHCP Import Mapping store one home
  ([`e512951`](https://github.com/marcinpsk/netbox-kea-ng/commit/e512951f470cc3342e8f8a596edc85bc9469242e))

- **dhcp-import**: List the modules of the apply step in AGENTS.md
  ([`e5bcfdb`](https://github.com/marcinpsk/netbox-kea-ng/commit/e5bcfdb69c36d50e8f1df14a5a2ac66659ea13a3))

- **dhcp-import**: Make the mapping lock key public
  ([`3e0894a`](https://github.com/marcinpsk/netbox-kea-ng/commit/3e0894a3d9ec751db68715da045397c48db986f5))

- **dhcp-import**: Move classes, networks and pools to dhcp_import_networks
  ([`1d50c67`](https://github.com/marcinpsk/netbox-kea-ng/commit/1d50c67bdd6358973ee64b47ff51b245aee8402f))

- **dhcp-import**: Move ImportSummary to dhcp_import_summary
  ([`36959ee`](https://github.com/marcinpsk/netbox-kea-ng/commit/36959ee44a41ab626f702feaefb4a494261af509))

- **dhcp-import**: Move Option Definitions and Options to dhcp_import_options
  ([`9c91559`](https://github.com/marcinpsk/netbox-kea-ng/commit/9c91559df48c134f79424dc6199cc23cefa5ff87))

- **dhcp-import**: Move Reservations to dhcp_import_reservations
  ([`481dc1e`](https://github.com/marcinpsk/netbox-kea-ng/commit/481dc1efad0ced29a56bc25f4089248303846d1d))

- **dhcp-import**: Move the DHCPServer to dhcp_import_server
  ([`4ae17a6`](https://github.com/marcinpsk/netbox-kea-ng/commit/4ae17a69f3aa7c6233e8ed8f38751f6a3b6fdc74))

- **dhcp-import**: Move the planned settings values to dhcp_import_values
  ([`22029b3`](https://github.com/marcinpsk/netbox-kea-ng/commit/22029b3a4105998fefcb40a9ccb7bdfb9b6b78c3))

- **dhcp-import**: Move the Stale judgment and removal to dhcp_import_stale
  ([`c520fab`](https://github.com/marcinpsk/netbox-kea-ng/commit/c520fab71904512cf8b77c14c0f8da2ad5f6b949))

- **ipam**: Move the completion receipts and the upgrade barrier out
  ([`da4306c`](https://github.com/marcinpsk/netbox-kea-ng/commit/da4306c44cfb6616bd466528a0a391ebcc59df28))

- **ipam**: Move the IPAM Ownership reads out of ipam_reconciliation
  ([`a414269`](https://github.com/marcinpsk/netbox-kea-ng/commit/a414269d8ad0a5cfb584c71c8f6c63a52c6b5b5f))

- **ipam**: One table of IPAM Ownership sources
  ([`5df132f`](https://github.com/marcinpsk/netbox-kea-ng/commit/5df132fead906db189f8831b8cc326d1cae47289))

- **ipam**: Rename the Reservation delegated prefix source
  ([`5a86539`](https://github.com/marcinpsk/netbox-kea-ng/commit/5a86539c3a2b2f9c253de3506a5cbeeffd72a87c))

- **server**: Build the Kea client from the connection as one unit
  ([`83813f7`](https://github.com/marcinpsk/netbox-kea-ng/commit/83813f734a4f3b495e6288b2a0211de5d3a38542))

### Testing

- **server**: Require each Server field to be a connection field or listed
  ([`ce3ed09`](https://github.com/marcinpsk/netbox-kea-ng/commit/ce3ed0948293c02c433fe5ad028c0d566080ee50))


## v3.12.1 (2026-11-04)

### Bug Fixes

- **opengrep**: Accept a Kea client in a with that has no name
  ([`2d95fa7`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d95fa7b9d340ca32649cd061a4de331b9ee72d5))

### Chores

- **deps**: Bump filelock
  ([`18e05af`](https://github.com/marcinpsk/netbox-kea-ng/commit/18e05af35f10f4619e4ab482fad38f015f82db7f))

- **opengrep**: Allow a private alias of a public Reservation read name
  ([`f6536b9`](https://github.com/marcinpsk/netbox-kea-ng/commit/f6536b96347d16a10e131f2be4c5cde2c300e741))

- **opengrep**: Match the imported names of the Reservation read modules structurally
  ([`6bb4180`](https://github.com/marcinpsk/netbox-kea-ng/commit/6bb4180f48776077968f54835e712150025d977b))

- **opengrep**: Refuse a change client that no with closes
  ([`1d92162`](https://github.com/marcinpsk/netbox-kea-ng/commit/1d921628abfce90ddeb85c13d0acd5d5855637b7))

- **opengrep**: Refuse a Kea client that no with closes
  ([`cac3390`](https://github.com/marcinpsk/netbox-kea-ng/commit/cac3390ed51cef2322fa5c71b02cd31cc39d28ed))

- **opengrep**: Refuse private names of the Reservation read modules
  ([`df034b3`](https://github.com/marcinpsk/netbox-kea-ng/commit/df034b30854100a54bf1aad186e7de1e8ec7d76a))

### Continuous Integration

- **dependabot**: Update the hook revs of .pre-commit-config.yaml
  ([`365eb0b`](https://github.com/marcinpsk/netbox-kea-ng/commit/365eb0b6c1eee04b6f2504f2e1b34a7879e18ae4))

### Documentation

- State the client lifetime in the architecture overview
  ([`5dfb6c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/5dfb6c9342cf6beac2e71d0fa939122e0c060810))

### Refactoring

- **kea**: Close each Kea client after one operation
  ([`3ff657d`](https://github.com/marcinpsk/netbox-kea-ng/commit/3ff657ddd48b3e5342778374771ba3cbfb171a84))

- **kea**: Name the invalid client settings with one message
  ([`bc501dc`](https://github.com/marcinpsk/netbox-kea-ng/commit/bc501dca16a9c48080a81c104916f9f23cb57529))

- **reservations**: Move the Reservation read out of the views
  ([`92b34aa`](https://github.com/marcinpsk/netbox-kea-ng/commit/92b34aabb88b18195dfe3d5fdaa2bb46496a19aa))

- **views**: Name the client settings in the Lease row badge
  ([`be20661`](https://github.com/marcinpsk/netbox-kea-ng/commit/be206618fe89cf6238f68344950049e51463d22c))

- **views**: Route the combined pages by family
  ([`482e456`](https://github.com/marcinpsk/netbox-kea-ng/commit/482e45630cdc89fd2923e00d534064d1b7ba344d))

- **views**: Route the Configuration and DHCP control pages by family
  ([`99495f3`](https://github.com/marcinpsk/netbox-kea-ng/commit/99495f31df63a9bc2bf72a28b4df9b26266679f1))

- **views**: Route the Lease and Reservation pages by family
  ([`d36364c`](https://github.com/marcinpsk/netbox-kea-ng/commit/d36364cc1b1abb8b75a0a855933785eadbdab64d))

- **views**: Route the Subnet and Shared Network pages by family
  ([`2278213`](https://github.com/marcinpsk/netbox-kea-ng/commit/22782136df46c068e256d3059f3dc2d332afad16))

### Testing

- **api**: Pin the refusal of a Reservation Subnet that is not verified
  ([`f044484`](https://github.com/marcinpsk/netbox-kea-ng/commit/f0444849cc71e5feaab7c8392556ce3bc0a0e79f))

- **urls**: Refuse a route name or path pair per address family
  ([`4b32ff7`](https://github.com/marcinpsk/netbox-kea-ng/commit/4b32ff7ac6775418b3a272d00deef30ada969654))


## v3.12.0 (2026-11-04)

### Performance Improvements

- **dhcp-import**: Read the class lists of all stale rows together
  ([`72d1b3f`](https://github.com/marcinpsk/netbox-kea-ng/commit/72d1b3f780eb32a86e4c93a41a0e6a241ecdf711))


## v3.11.0 (2026-11-02)

### Bug Fixes

- **types**: Fix the mypy findings of the 3.12 target and shrink the baseline
  ([`a95b5eb`](https://github.com/marcinpsk/netbox-kea-ng/commit/a95b5eb8444fcc0e086b43a90db78c95b71ee3a7))

### Chores

- **deps**: Remove the unused typing-extensions dependency
  ([`1fe603f`](https://github.com/marcinpsk/netbox-kea-ng/commit/1fe603f4ddbcedf6958a1dd33c8bba4eb635ba8b))

### Features

- Support Python 3.12 to 3.14
  ([`3f93e90`](https://github.com/marcinpsk/netbox-kea-ng/commit/3f93e90e5bdcdf902c71b8d27235c6413d0448a4))

### Refactoring

- Apply the ruff rules of the Python 3.12 target
  ([`fe59720`](https://github.com/marcinpsk/netbox-kea-ng/commit/fe59720318d218d0cb74a9d2e2dca30f378061e6))

- Use StrEnum for the DHCP Import vocabulary
  ([`a986f4a`](https://github.com/marcinpsk/netbox-kea-ng/commit/a986f4af510d71d14572c2e27b56e96ae41b502f))


## v3.10.4 (2026-11-02)

### Bug Fixes

- **dhcp-import**: Drop a Kea Subnet without a subnet ID as invalid Kea data
  ([`bfe5634`](https://github.com/marcinpsk/netbox-kea-ng/commit/bfe56347607c12c4679ba723efbeb34f51492b9c))

- **dhcp-import**: Let a DHCP Import Mapping hold every Kea subnet ID
  ([`1fbde2c`](https://github.com/marcinpsk/netbox-kea-ng/commit/1fbde2c2d7130589a6e26325a8c3e221e3e2adc5))

- **dhcp-import**: Map a DHCP Option whatever the length of its identity
  ([`c18f300`](https://github.com/marcinpsk/netbox-kea-ng/commit/c18f30048cd78195eed5f7c754b43b26f02841b3))

- **migrations**: Refuse a reverse of 0031 while a subnet ID is too wide for 0030
  ([`ef510b5`](https://github.com/marcinpsk/netbox-kea-ng/commit/ef510b52b3e7bea9c3e35e7588c185c7e34bfb99))

- **migrations**: Refuse a reverse of 0031 while an identity is too long for 0029
  ([`c14e4aa`](https://github.com/marcinpsk/netbox-kea-ng/commit/c14e4aac4faccd3fbb513c77ba857355ce1d924d))

- **sync**: Report a ValueError of a Manual Sync as a failed sync
  ([`2727546`](https://github.com/marcinpsk/netbox-kea-ng/commit/2727546f1110d597e30870740921d75b42256455))

- **sync**: Show the permission refusal before a failed Lease read-back
  ([`ee8c3fc`](https://github.com/marcinpsk/netbox-kea-ng/commit/ee8c3fc2d485b12757796d1184b39a8dfc4a2984))

### Continuous Integration

- **opengrep**: Refuse a DHCP Import object path rendered outside its key
  ([`e2d364b`](https://github.com/marcinpsk/netbox-kea-ng/commit/e2d364b2b978baddde2ae98e0b387b9c634ba208))

- **opengrep**: Refuse a DHCP Import row write outside write_row
  ([`55df40e`](https://github.com/marcinpsk/netbox-kea-ng/commit/55df40e16b65f0ea1b6d36c59dd0524b7d2b02fa))

### Documentation

- **leases**: Record the shared after-apply steps and the Lease facts
  ([`f5d0c8d`](https://github.com/marcinpsk/netbox-kea-ng/commit/f5d0c8daa370654d3edd95d201b9b4c3bb3ae0b8))

- **sync**: Record the Manual Sync term and amend ADR 0011 and ADR 0012
  ([`a59a1b2`](https://github.com/marcinpsk/netbox-kea-ng/commit/a59a1b2bbe1812e57e0b7d677005b412fd9a5774))

### Refactoring

- **dhcp-import**: Look up a mapping from its source columns and name the subnet ID bounds in tests
  ([`c82835e`](https://github.com/marcinpsk/netbox-kea-ng/commit/c82835e538e85cc31e8bdc2c5f30e415de624715))

- **dhcp-import**: Name the shared row write helpers and fail fast on a missing state
  ([`e4f2881`](https://github.com/marcinpsk/netbox-kea-ng/commit/e4f2881b55022ddf8f9616932f44fa71d937eddd))

- **dhcp-import**: One key per planned object owns its source, decode and Kea path
  ([`01c33dc`](https://github.com/marcinpsk/netbox-kea-ng/commit/01c33dcde5abee2b258cc8f8dd84f07a4bcf98c4))

- **dhcp-import**: One row write protocol for every imported DHCP plugin row
  ([`59c2647`](https://github.com/marcinpsk/netbox-kea-ng/commit/59c2647872317e8ab4e9124827e50d8850b862ec))

- **dhcp-import**: Take the parent path of planned Options from the parent key
  ([`6118785`](https://github.com/marcinpsk/netbox-kea-ng/commit/61187857c2a9c6563cb86767f747a9190d488ed1))

- **dhcp-import**: Take the server and parent Subnet sources from their keys
  ([`3ba228a`](https://github.com/marcinpsk/netbox-kea-ng/commit/3ba228a8deb5271e0bc8ed6d9f0280a95915ce7a))

- **jobs**: Derive the job's no-source check from the shared source map
  ([`622af0b`](https://github.com/marcinpsk/netbox-kea-ng/commit/622af0bf6923d52c2992ac7e374cbade5aa0e3fa))

- **jobs**: Take the per-Server sync decision from the shared rule
  ([`48fae61`](https://github.com/marcinpsk/netbox-kea-ng/commit/48fae61791e0cea5f1eb129aebfd46b84efd3a74))

- **leases**: Rank side-effect statuses in one place and drop dead signal handlers
  ([`4e08249`](https://github.com/marcinpsk/netbox-kea-ng/commit/4e082497040bf20e891200b112518771d74ed020))

- **leases**: Return typed Lease after-apply facts from shared steps
  ([`fa8451e`](https://github.com/marcinpsk/netbox-kea-ng/commit/fa8451ece2c99a1ad8593cb1e7397c71dcc95b43))

- **sync**: Build the sync job's sources from one Sync Plan
  ([`a65374c`](https://github.com/marcinpsk/netbox-kea-ng/commit/a65374c94f3f6dbbeb0c26df06ebb83759afa8fb))

- **sync**: One Manual Sync of one Lease or Reservation, with a typed outcome
  ([`75162d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/75162d18a455852aae00dc66d4f1821bbe19a877))

- **sync**: Share the served families and pin the Run Now receipt rule
  ([`e89621a`](https://github.com/marcinpsk/netbox-kea-ng/commit/e89621aa44ad86b8bbfc47a8ce4310cb87274ced))

- **views**: Drive the Sync tab type badges from the shared sync rule
  ([`500862b`](https://github.com/marcinpsk/netbox-kea-ng/commit/500862b45eeaede6f1b27c687db121fb47d69c3f))

### Testing

- Check that a complete sync run records exactly the sources that completion requires
  ([`9b97acc`](https://github.com/marcinpsk/netbox-kea-ng/commit/9b97accd16649cd486fd568c13ad3a31893f10bb))

- Check that a Run Now of a switched-off Server reads exactly its plan
  ([`de5f1c1`](https://github.com/marcinpsk/netbox-kea-ng/commit/de5f1c181a6330b5ff648ff23b2466b9f2ab3144))

- Check the Sync tab badges against an explicit truth table
  ([`03fe0c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/03fe0c4198227c06c6d50edfd12284d7849a4d07))

- Cover the DHCPv6 reads in the sync switch matrix
  ([`04a37d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/04a37d2092dd6a38c934f395e1b91b8486f9ea9d))

- Pin the source and path of each DHCP Import key kind
  ([`0100d6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/0100d6bec4644e49937adefccd0f25b41281a5ce))

- **dhcp-import**: One table of the row write of every imported kind through apply_plan
  ([`41eba3d`](https://github.com/marcinpsk/netbox-kea-ng/commit/41eba3d8b5a62c7287061ee18eece1a2892babbf))

- **dhcp-import**: Restore the assertions of the replaced tests in the row write table
  ([`162d2c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/162d2c496f24c85f834bfae76dc2987801b8a598))

- **sync**: A Stale Lease and failed claim events give 200 row replies
  ([`2f83afe`](https://github.com/marcinpsk/netbox-kea-ng/commit/2f83afec356850ad8e4406e4a8b541ff3355e096))


## v3.10.3 (2026-10-31)

### Bug Fixes

- **deps-dev**: Bump imageio-ffmpeg from 0.6.0 to 0.7.0
  ([`3ffb525`](https://github.com/marcinpsk/netbox-kea-ng/commit/3ffb5256b7e6c9bb87b82881d101ca4b96cd8a91))

- **deps-dev**: Bump pytest from 9.1.1 to 9.2.0
  ([`f7afefb`](https://github.com/marcinpsk/netbox-kea-ng/commit/f7afefbc8803b38a89598f341910d3d054cda5c6))

- **deps-dev**: Bump ruff from 0.17.1 to 0.17.3
  ([`7fada31`](https://github.com/marcinpsk/netbox-kea-ng/commit/7fada31b2bfd2351ce64e90a708c5faacb51f587))


## v3.10.2 (2026-10-31)

### Bug Fixes

- **deps**: Bump astral-sh/setup-uv
  ([`a71acae`](https://github.com/marcinpsk/netbox-kea-ng/commit/a71acaebfa807ff190a7d926322bd24a23176687))


## v3.10.1 (2026-10-31)

### Bug Fixes

- **dhcp-import**: Give the Options of a taken-ID Reservation its reason
  ([`bea7e33`](https://github.com/marcinpsk/netbox-kea-ng/commit/bea7e33cf4247a456a48765a0b2a9aba2cccdb2f))

- **dhcp-import**: Give the Options under a taken Subnet ID the clash entry
  ([`17a4ec9`](https://github.com/marcinpsk/netbox-kea-ng/commit/17a4ec9032a800d76447e8290259c587e549547c))

- **dhcp-import**: Record the DHCP Options of a skipped In-Subnet Reservation
  ([`46aee32`](https://github.com/marcinpsk/netbox-kea-ng/commit/46aee32e654e46c3e502604bd2084b08e2189f6d))

- **dhcp-import**: Skip the Reservations of a mapped Subnet whose write failed
  ([`8a6dd91`](https://github.com/marcinpsk/netbox-kea-ng/commit/8a6dd91fdde71d2a85706e706a956081276eeacb))

- **kea**: Read each reply failure as a Kea reply error in KeaClient
  ([`c99cd43`](https://github.com/marcinpsk/netbox-kea-ng/commit/c99cd4328ac98003b45489b9fb747c4859a2790e))

- **views**: Follow the global sync switch in the add forms
  ([`8c84702`](https://github.com/marcinpsk/netbox-kea-ng/commit/8c84702ad2aa6c3f785cb128b97342a2a90f3da7))

- **views**: Name the scheduled DHCP Import in the Reservation sync help
  ([`c9e5a21`](https://github.com/marcinpsk/netbox-kea-ng/commit/c9e5a217e4fd8f2646d9893fd9db96c117c54589))

- **views**: Name the scheduled DHCP Import only for a supported DHCP plugin
  ([`751f5e3`](https://github.com/marcinpsk/netbox-kea-ng/commit/751f5e3b433e65f6ce32ca9f89f0012e7e9bdcb6))

### Build System

- Require uv 0.11.0, the first release with --system-certs
  ([`c0e9952`](https://github.com/marcinpsk/netbox-kea-ng/commit/c0e9952aa02326a9b9379c0eeb0e8c8cfefa5f11))

- **deps**: Declare playwright and require a release with Ubuntu 26.04
  ([`f4a753b`](https://github.com/marcinpsk/netbox-kea-ng/commit/f4a753b19f1b9a780e3a589ebe592d72d5c46363))

### Continuous Integration

- Replace the deprecated uv --native-tls with --system-certs
  ([`87b2b29`](https://github.com/marcinpsk/netbox-kea-ng/commit/87b2b295ff209f801338f53a2090fae9bfbe00d2))

- Run uv without a TLS flag
  ([`2ccea4d`](https://github.com/marcinpsk/netbox-kea-ng/commit/2ccea4dbe684dcbd95d65d52008addd5363b4688))

### Documentation

- **adr**: Record ADR 0015 on the classification of Kea read failures
  ([`8fb4289`](https://github.com/marcinpsk/netbox-kea-ng/commit/8fb42891b4f5f9977273c5f338bd433776868344))

- **dhcp-import**: Name the DHCP Options in the Subnet ID clash entries
  ([`1689b9d`](https://github.com/marcinpsk/netbox-kea-ng/commit/1689b9d71c6c5d3902cc9f118dc76af5ebf70140))

### Refactoring

- Classify Kea read failures in one module
  ([`9e5f64e`](https://github.com/marcinpsk/netbox-kea-ng/commit/9e5f64ed028a7f391168c4d78f19fbbade15aca5))

- **dhcp-import**: Record a taken ID's Option entries in _skip_options
  ([`eabf2fb`](https://github.com/marcinpsk/netbox-kea-ng/commit/eabf2fbaaa1a3feae507a5c1f6b93d13473fe272))

### Testing

- Allow only the exact errors of a real POST in the Kea stub
  ([`e59cb10`](https://github.com/marcinpsk/netbox-kea-ng/commit/e59cb10e79f2967c05e79aaabdb19b9fa9a794d2))

- Assert the Lease Notice in the HTMX Lease read failure test
  ([`058ba44`](https://github.com/marcinpsk/netbox-kea-ng/commit/058ba447265488545c721fc4a84f3f9a41b7a3b2))

- Catch a malformed Kea reply in the black-box harness check
  ([`f32aaa5`](https://github.com/marcinpsk/netbox-kea-ng/commit/f32aaa5ddd172ec1c17dd9feb3f16091dcac0e25))

- Check raising callables and every real POST error in the Kea stub
  ([`4121e3f`](https://github.com/marcinpsk/netbox-kea-ng/commit/4121e3ff04df4c6d8b01ec85d319461ef420c26b))

- Compare the mypy gate commands without the TLS flag
  ([`b816c26`](https://github.com/marcinpsk/netbox-kea-ng/commit/b816c26417b833df6df964a82c44605426d90198))

- Count a with-body assignment only after known non-suppressing managers
  ([`204af84`](https://github.com/marcinpsk/netbox-kea-ng/commit/204af84e77828e94b5e8e3bf019dd47aa2177699))

- Do not count a skipped comparator as a rebinding in the subTest guard
  ([`f6bd05b`](https://github.com/marcinpsk/netbox-kea-ng/commit/f6bd05b6cea681ace771b6ee01ba8bc961467e1e))

- Fail the Subnet write with a pre_save receiver
  ([`a1069c6`](https://github.com/marcinpsk/netbox-kea-ng/commit/a1069c639a98fa20411e4c92738c03cb57a76aaf))

- Follow the active integer digit limit and stub the landing page
  ([`c777c0f`](https://github.com/marcinpsk/netbox-kea-ng/commit/c777c0f2207c3a44ae05f506962b02beb74ee95c))

- Match the subTest guard's context managers by their dotted name
  ([`aacf07e`](https://github.com/marcinpsk/netbox-kea-ng/commit/aacf07ed304731a1b931903ec49e2d3b04a66197))

- Refuse a JSONDecodeError at the Kea stub POST
  ([`7452f86`](https://github.com/marcinpsk/netbox-kea-ng/commit/7452f861d4016d30061b7bda4a933241db2249a9))

- Refuse an exception that a real POST cannot raise in the Kea stub
  ([`b0e8455`](https://github.com/marcinpsk/netbox-kea-ng/commit/b0e845574087cba2fc836c834b6e9a36eafc9ed6))

- Refuse an HTTPError at the Kea stub POST
  ([`b9c1c5a`](https://github.com/marcinpsk/netbox-kea-ng/commit/b9c1c5a6608ccae3b781136a3e293396e9efd543))

- Refuse the plugin's own exceptions at the Kea stub POST
  ([`d5250e8`](https://github.com/marcinpsk/netbox-kea-ng/commit/d5250e84be1b30ea67a59a592e222049d541c1a2))

- Stop autovacuum from refusing the cleanup policy lock
  ([`e5769ae`](https://github.com/marcinpsk/netbox-kea-ng/commit/e5769aed1a660fe15e35a90331654b028361f66a))

- Treat patch() as a non-suppressing context manager in the subTest guard
  ([`abf16f5`](https://github.com/marcinpsk/netbox-kea-ng/commit/abf16f5e2c8f8a10237b141587428d293eebb0a3))


## v3.10.0 (2026-10-29)


## v3.9.0 (2026-10-29)


## v3.8.4 (2026-10-25)

### Bug Fixes

- **deps**: Bump the uv group across 1 directory with 2 updates
  ([`64b3e94`](https://github.com/marcinpsk/netbox-kea-ng/commit/64b3e9439b101dbf959eb13b860cc53e6c3fcc73))


## v3.8.3 (2026-10-25)

### Bug Fixes

- **deps**: Bump the github-actions group with 4 updates
  ([`07c0b66`](https://github.com/marcinpsk/netbox-kea-ng/commit/07c0b66b46fb60c9a3ac71c8210ddb46906ee9cb))


## v3.8.2 (2026-10-24)

### Bug Fixes

- **deps-dev**: Bump ruff from 0.17.0 to 0.17.1
  ([`3baabef`](https://github.com/marcinpsk/netbox-kea-ng/commit/3baabefee17a17b054a8596b9582a41d9faadcc4))


## v3.8.1 (2026-10-22)

### Bug Fixes

- **deps**: Bump the uv group across 1 directory with 2 updates
  ([#154](https://github.com/marcinpsk/netbox-kea-ng/pull/154),
  [`540fd92`](https://github.com/marcinpsk/netbox-kea-ng/commit/540fd92933cfa9c1aac92525033e2a23c378d566))


## v3.8.0 (2026-10-20)

### Bug Fixes

- **options**: Keep csv-format when an option row replaces its data
  ([`80b0104`](https://github.com/marcinpsk/netbox-kea-ng/commit/80b0104a0011bb61920fb54805ce8bae3e91b8de))

- **options**: Refuse an added or changed DHCP Option whose identity another entry holds
  ([`cb1d513`](https://github.com/marcinpsk/netbox-kea-ng/commit/cb1d513b00102457ea9f571f303b8b4566ce4fd8))

### Testing

- **options**: Use hexadecimal data where csv-format is false
  ([`7027533`](https://github.com/marcinpsk/netbox-kea-ng/commit/7027533dbdb0e5bde56a17a0eb1e5b722a1887d8))


## v3.7.0 (2026-10-18)

### Bug Fixes

- Build every Kea failure text with kea_error_message
  ([`ceedada`](https://github.com/marcinpsk/netbox-kea-ng/commit/ceedada2eea1036cf763ffd7c670bff694c8089e))

- Classify raw TLS reply failures as unknown
  ([`06ce765`](https://github.com/marcinpsk/netbox-kea-ng/commit/06ce765bf8366ce814f6c3d06ab937a6bbfdf7a3))

- Give unknown for every TLS failure of a command
  ([`5971e15`](https://github.com/marcinpsk/netbox-kea-ng/commit/5971e155636de255dc7ca96b3f6f2eaa4d0f8e63))

- Name DHCP import failure families and align diagnostic tests
  ([`3788ffb`](https://github.com/marcinpsk/netbox-kea-ng/commit/3788ffbe8d251746f67162d3215d05fc72ec8416))

- Preserve Kea reply text in unsupported-command and unreachable-daemon errors
  ([`103e5d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/103e5d2e48d7325c1cac9b0a119484b0dd3bcafe))

- Reject a change that Kea answers with result 2
  ([`65015fb`](https://github.com/marcinpsk/netbox-kea-ng/commit/65015fb3711b662c2bdd3dc74e0a15fb499722d9))

- Reject a change that never reached Kea's command handler
  ([`2d309b6`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d309b6a3f338155e2c8b97826a864b4c4a029ef))

- Show a stopped DHCP service and a changed target as warnings
  ([`6f05907`](https://github.com/marcinpsk/netbox-kea-ng/commit/6f0590742eb9342ff28bfbd300d90c90e5f818f2))

- Stop a loop of changes when the Kea client cannot be built
  ([`a6e0429`](https://github.com/marcinpsk/netbox-kea-ng/commit/a6e0429c0364a0e04914b198c650c28b1e398753))

- Treat only proof that Kea did not run a command as not sent
  ([`fe1912d`](https://github.com/marcinpsk/netbox-kea-ng/commit/fe1912d3aae5c0b945974e4c5fdd34afa73573f6))

- **config**: Treat a config-test that cannot reach the daemon as not sent
  ([`ebc11eb`](https://github.com/marcinpsk/netbox-kea-ng/commit/ebc11ebf373a9552e504f1831998a69d96a4f99c))

- **kea**: Check the reply envelope of a Lease write before its result
  ([`75e96be`](https://github.com/marcinpsk/netbox-kea-ng/commit/75e96be6219a77c3eeaf592d28eb589f1f853654))

- **kea**: Never follow a redirect for a Kea command
  ([`d7916c2`](https://github.com/marcinpsk/netbox-kea-ng/commit/d7916c231d7626e20dc3b6f29d7e3f94e12c743f))

- **kea**: Report credentials that requests cannot encode as a request error
  ([`72cf485`](https://github.com/marcinpsk/netbox-kea-ng/commit/72cf48542c481f7d1ea105b85e3cd0f20283d6c6))

- **kea**: Treat an encode failure after the send as a request error that can have reached Kea
  ([`b39a726`](https://github.com/marcinpsk/netbox-kea-ng/commit/b39a726193497969b80257778ff4705c0b1c33c3))

- **leases**: Keep the Line and Address columns of the import report narrow
  ([`b94ef46`](https://github.com/marcinpsk/netbox-kea-ng/commit/b94ef4650f66d7f2e24005435c32d8fd85f4fe50))

- **leases**: List each row of a Lease CSV import under its own status
  ([`6b88260`](https://github.com/marcinpsk/netbox-kea-ng/commit/6b88260bab3ede2904ecefbd8408d7c5cb2fd826))

- **leases**: Report an applied Lease add when its sync events fail
  ([`4c50ebf`](https://github.com/marcinpsk/netbox-kea-ng/commit/4c50ebf1fecc1fc68469ca8c0d9290e4c5417b8d))

- **leases**: Send lease_added for an imported row before the next row goes to Kea
  ([`0811ee2`](https://github.com/marcinpsk/netbox-kea-ng/commit/0811ee2d9f4d81be8d2da3c5177aeb150010ea1b))

- **opengrep**: Limit the reported dispatch error to the IPAM sync after a Runtime Change
  ([`533a6b4`](https://github.com/marcinpsk/netbox-kea-ng/commit/533a6b4a5c1b86f7d26b638d1875949a618fc931))

- **reservations**: Apply the review findings of the Configuration Change move
  ([`88c397a`](https://github.com/marcinpsk/netbox-kea-ng/commit/88c397a10e8a626bb9223d29c5c646e7a6cd1313))

- **reservations**: Send Reservation writes as Configuration Changes
  ([`a927981`](https://github.com/marcinpsk/netbox-kea-ng/commit/a927981432844cdba002430ce9dae3d7513b926f))

- **views**: Run the view read ladders through load_snapshot and load_target
  ([`f9f34f1`](https://github.com/marcinpsk/netbox-kea-ng/commit/f9f34f11c7b34fc62e6af7a9b8cbd72d2e7fc977))

- **views**: Show the Catalogue Notice when a Reservation load cannot confirm its Subnet
  ([`997c2fc`](https://github.com/marcinpsk/netbox-kea-ng/commit/997c2fc211758b4e3007f846391eaebfdf1994e9))

### Chores

- **deps**: Bump pydantic from 2.13.5 to 2.14.1
  ([`f37bb6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/f37bb6b66c98539707894a41360ac604f29f5d02))

- **deps**: Bump the github-actions group with 4 updates
  ([`e02c953`](https://github.com/marcinpsk/netbox-kea-ng/commit/e02c9536b422d0fc3861f7f745cdf25b6055859e))

- **deps-dev**: Bump markdown-it-py from 4.0.0 to 4.2.0
  ([`7ea04dd`](https://github.com/marcinpsk/netbox-kea-ng/commit/7ea04ddfe7cd98db351c7ab746fca4c56243f239))

- **deps-dev**: Bump pytest-playwright from 0.9.0 to 0.10.0
  ([`58ac0eb`](https://github.com/marcinpsk/netbox-kea-ng/commit/58ac0eb18d7a5c830dbab6c4d64992c8ff11c248))

- **deps-dev**: Bump ruff from 0.16.10 to 0.17.0
  ([`91ecc1c`](https://github.com/marcinpsk/netbox-kea-ng/commit/91ecc1ce5912b8abf48d8f3505c84f64c9bf229c))

- **opengrep**: Refuse a Kea read ladder in a view
  ([`01179f0`](https://github.com/marcinpsk/netbox-kea-ng/commit/01179f0027583ba885a27011b3c77c3dd06975ef))

- **opengrep**: Refuse a Reservation write primitive outside config_write
  ([`4d8a900`](https://github.com/marcinpsk/netbox-kea-ng/commit/4d8a9005ad4234fbd5db9e9a19af7befb6143973))

- **opengrep**: Require a raise or messages.error() in a dispatch-error clause
  ([`2a41aca`](https://github.com/marcinpsk/netbox-kea-ng/commit/2a41aca730b7d8fbbb1f7e1f6d7b37a1f1554e5a))

### Continuous Integration

- **opengrep**: Check migrations for a Runtime Change write
  ([`362045b`](https://github.com/marcinpsk/netbox-kea-ng/commit/362045bb33b50dbebbb40d156e2d2a646d6c4953))

- **opengrep**: Refuse a Runtime Change write outside runtime_change
  ([`c959422`](https://github.com/marcinpsk/netbox-kea-ng/commit/c9594227e98b469c81cd3230de8166848cd299d6))

### Documentation

- Clarify that Kea result 2 may indicate a missing hook library
  ([`d4180ae`](https://github.com/marcinpsk/netbox-kea-ng/commit/d4180ae239fd60cc486482590088e3d088568994))

- Describe failed_load and the credential encoding error
  ([`7ac6f17`](https://github.com/marcinpsk/netbox-kea-ng/commit/7ac6f17d996e5c7178b7f63ca90fee3d305f88ee))

- Describe load_target and the Kea line of a failed read
  ([`3c2f0b9`](https://github.com/marcinpsk/netbox-kea-ng/commit/3c2f0b9a2986e0b0430efe271b832965ad890649))

- Describe Reservation writes as Configuration Changes
  ([`3a5f3b2`](https://github.com/marcinpsk/netbox-kea-ng/commit/3a5f3b2f85580a80984e2f14cb0a903d81d9ddca))

- Record the DHCP Import parity decisions
  ([`a1bb5ad`](https://github.com/marcinpsk/netbox-kea-ng/commit/a1bb5ad8f633537a57b4f2f707a77e6959cba3ac))

- **adr**: List every failure that means a Configuration Change was not sent
  ([`943b67e`](https://github.com/marcinpsk/netbox-kea-ng/commit/943b67e499b5d52686789bd7d4af32985e969e3a))

- **design**: Describe the Lease update after the Runtime Change move
  ([`f77b3c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/f77b3c4280033ddf50f945894c522f7dcf6b24f6))

- **design**: Say that a Lease edit compares the fresh Lease with the shown facts
  ([`46d3cee`](https://github.com/marcinpsk/netbox-kea-ng/commit/46d3cee8344548d90489ac2f9e3299e2d4daa908))

- **guide**: Say that a delete or an import stops when the client cannot be built
  ([`591399e`](https://github.com/marcinpsk/netbox-kea-ng/commit/591399ef3bb4b671aff0e6e2c19781f82e76cdb8))

- **signals**: State when a Lease CSV import stops
  ([`179a3d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/179a3d282f5393bba126bda2776c27d8730fc45c))

### Features

- Send Runtime Changes through runtime_change
  ([`ef12a50`](https://github.com/marcinpsk/netbox-kea-ng/commit/ef12a507bb4949409b741ece1e13a8aa63633c91))

- Show Kea's own reply text through one formatter
  ([`cd4b0ac`](https://github.com/marcinpsk/netbox-kea-ng/commit/cd4b0ac90f7666e67a48e5263348656dd85565ca))

### Refactoring

- Give mutate an explicit failure policy
  ([`f8f98c7`](https://github.com/marcinpsk/netbox-kea-ng/commit/f8f98c737a5ddd6014ce74db4a0bf730e187c164))

- Move the change classifier into change_outcome
  ([`170fc46`](https://github.com/marcinpsk/netbox-kea-ng/commit/170fc4643f2b7c8f023645ab74602bb0dd24842f))

- **leases**: Take a list of addresses in _add_lease_journal
  ([`a5bc2c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/a5bc2c4a9ffdfee31b37183c926725cbd48ba4c5))

- **views**: Share the journal and signal helpers of an applied change
  ([`56db04a`](https://github.com/marcinpsk/netbox-kea-ng/commit/56db04a814b590774304187ea7d90bab5204472e))

### Testing

- Accept the HTTPError that KeaClient.command builds for a redirect
  ([`1a164b8`](https://github.com/marcinpsk/netbox-kea-ng/commit/1a164b8d12797045a8ac5e1845bfe22f1352ffc6))

- Allow TLS exception types at the client boundary
  ([`7cd69cb`](https://github.com/marcinpsk/netbox-kea-ng/commit/7cd69cb3a8ac0dae931cae4959b8d1d86076481a))

- Assert the unconfirmed lease delete report
  ([`d330f9c`](https://github.com/marcinpsk/netbox-kea-ng/commit/d330f9ce8e4a8dc54e97a0052e74aa2a67a35e6e))

- Gate the DHCP integration regression on its real dependency
  ([`3d678a5`](https://github.com/marcinpsk/netbox-kea-ng/commit/3d678a52e23d2928a9f3ed5148d972aafc88fd0e))

- Keep the broken TLS record ahead of the close in the stub server
  ([`771f3f4`](https://github.com/marcinpsk/netbox-kea-ng/commit/771f3f4a8928c9bbff9431821ca3251efd2976bc))

- Make the self-signed TLS certificate with cryptography
  ([`b0894bf`](https://github.com/marcinpsk/netbox-kea-ng/commit/b0894bfcce070dde1cdb8a486d7a4532abb64f15))

- Pin that a Kea command is never retried
  ([`466012b`](https://github.com/marcinpsk/netbox-kea-ng/commit/466012b40e3aeaeeed7b1eabfff78e781cf87d8e))

- Pin the separate error of a failed side effect after an applied change
  ([`98721a1`](https://github.com/marcinpsk/netbox-kea-ng/commit/98721a118c681dad72e949321242842cf624b668))

- Refuse TLS versions before 1.2 in the stub TLS server
  ([`77ac3a7`](https://github.com/marcinpsk/netbox-kea-ng/commit/77ac3a77c4bdb8a87ab728a20eca6dfdad9c73cf))

- **ui**: Expect the CSV import to stop at the row that Kea did not confirm
  ([`375073a`](https://github.com/marcinpsk/netbox-kea-ng/commit/375073adc3085f67671d309c6cdb3e78bf8cdecc))


## v3.6.2 (2026-10-17)

### Bug Fixes

- **plugin**: Show the fork name and author in the Plugins table
  ([`52feb6e`](https://github.com/marcinpsk/netbox-kea-ng/commit/52feb6e6c9cccfa4a97b12dd8417ca2c9e91bd80))

### Documentation

- Use unknown for an outcome that Kea did not confirm
  ([`3792caf`](https://github.com/marcinpsk/netbox-kea-ng/commit/3792caf81ad2a4d80d98a4bbfd8d298021833654))

- **adr**: Classify a failed Lease wipe as unknown
  ([`388f9bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/388f9bcfc1a72bae6cd60eee0f0c5f6281ca8ff4))

- **adr**: Give unknown for a failed Lease write and define side-effect errors
  ([`ab068a3`](https://github.com/marcinpsk/netbox-kea-ng/commit/ab068a3d1a53b089eadafee36e580025ff9d29be))

- **adr**: Give unknown for a failed Reservation write
  ([`686a610`](https://github.com/marcinpsk/netbox-kea-ng/commit/686a610347bb79b781ca1fe9c7abb002ceb76890))

- **adr**: Give unknown for every TLS failure of a command
  ([`3571132`](https://github.com/marcinpsk/netbox-kea-ng/commit/357113267e3dccf1ca84482353d86da105090eeb))

- **adr**: Narrow the not-sent rule to answers that Kea never ran
  ([`52302ae`](https://github.com/marcinpsk/netbox-kea-ng/commit/52302ae1f04f963272f0f086d6c8d04cd806617c))

- **adr**: Read a Lease again after a failed Lease write
  ([`4f2862a`](https://github.com/marcinpsk/netbox-kea-ng/commit/4f2862a24f39c7cf1d3a9c2b6ecc372379ddcf60))

- **adr**: Record Runtime Changes and Reservation writes as typed changes
  ([`e062600`](https://github.com/marcinpsk/netbox-kea-ng/commit/e062600f35f801ddc573c8930dbb2c6247a7d18d))

- **adr**: Reject a change that Kea did not run
  ([`6f8304b`](https://github.com/marcinpsk/netbox-kea-ng/commit/6f8304b40ff12058a1cf19d16aab02b2ef1fe167))


## v3.6.1 (2026-10-16)

### Bug Fixes

- **leases**: Refuse a Kea lease with a scoped IPv6 address
  ([`b3e3557`](https://github.com/marcinpsk/netbox-kea-ng/commit/b3e3557bdf4db301f4a913799f156fe99b36c6e7))

- **leases**: Show the Lease Synchronization State from the ownership read
  ([`097c426`](https://github.com/marcinpsk/netbox-kea-ng/commit/097c4268c1a4d27bde98a81d8a456c438ac24533))

- **reservations**: Build the Row Sync badge from the ownership read
  ([`1e4ba93`](https://github.com/marcinpsk/netbox-kea-ng/commit/1e4ba9311a0904146ee98a0af92438f150c2d422))

- **reservations**: Keep a Row Sync result when the ownership read fails
  ([`2e6d80e`](https://github.com/marcinpsk/netbox-kea-ng/commit/2e6d80e85aa3d316354aa9bc3aa7c469bb997f13))

- **reservations**: Read the Reservation sync state from the ownership links
  ([`168fe39`](https://github.com/marcinpsk/netbox-kea-ng/commit/168fe39ded76c8a7df1ca19003198c0d8b5c2271))

- **reservations**: Return no advisory when the ownership read fails
  ([`9aa6d14`](https://github.com/marcinpsk/netbox-kea-ng/commit/9aa6d148138a1b9cd5a5e598c8bc022ff5b75e55))

### Chores

- **opengrep**: Refuse a Prefix ownership read in a view without a DatabaseError handler
  ([`c654cae`](https://github.com/marcinpsk/netbox-kea-ng/commit/c654cae21fcd9cc12eb1c34432227887be1e6064))

- **opengrep**: Refuse an ownership read in a view without a DatabaseError handler
  ([`1ca34d5`](https://github.com/marcinpsk/netbox-kea-ng/commit/1ca34d53d229c527dd5bd236d2d8ed25693c9235))

### Code Style

- **leases**: Keep a gap between the state badge and Sync when the cell wraps
  ([`34b604e`](https://github.com/marcinpsk/netbox-kea-ng/commit/34b604e95bfbc95aa452913cacd41215c5ad7197))

### Documentation

- **context**: Define ownership of the Reservation and Lease Synchronization States
  ([`293d5b3`](https://github.com/marcinpsk/netbox-kea-ng/commit/293d5b3dded258cc95de7fad312f27386961d248))

### Refactoring

- **ipam**: Read the ownership of a Prefix with the rules of an IP address
  ([`f54bb6d`](https://github.com/marcinpsk/netbox-kea-ng/commit/f54bb6d4188cebe21fa6744f72538362876f2569))

- **ipam**: Take the ownership link field from the model and pin the Lease state labels
  ([`2d47d57`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d47d570500bf4ee2f76fd488cf7a011d5ab0fcc))

- **reservations**: Name the ownership states after CONTEXT.md
  ([`7c4cf80`](https://github.com/marcinpsk/netbox-kea-ng/commit/7c4cf8036d2b6f6cb5d5da61373993c1651afe17))


## v3.6.0 (2026-10-15)

### Bug Fixes

- **leases**: Raise a new failure object for each Lease that needs a failed lookup
  ([`6c4d48d`](https://github.com/marcinpsk/netbox-kea-ng/commit/6c4d48de6911dcf9239d4d26a52f9549fa16c39b))

### Chores

- Fix semver squash
  ([`df50303`](https://github.com/marcinpsk/netbox-kea-ng/commit/df50303af5acdfd750106060c65238cbcca6636b))

### Testing

- **leases**: Read the Kea reply of each Global Reservation subtest
  ([`7a3637d`](https://github.com/marcinpsk/netbox-kea-ng/commit/7a3637d7def1815b52103bcb4211c47320e1cdd5))


## v3.5.0 (2026-10-14)

### Bug Fixes

- **reservations**: Leave the Lease badges unknown when the settings read for them fails
  ([`b931d4e`](https://github.com/marcinpsk/netbox-kea-ng/commit/b931d4ebd858eef007362d78f06f4cbf300c35b5))

### Performance Improvements

- **dhcp-plugin**: Read the integration switch once on the DHCP plugin page
  ([`b044e57`](https://github.com/marcinpsk/netbox-kea-ng/commit/b044e5735d787c576fcaf8c9a242e6bb2b1d1e1e))

### Testing

- Wait for TomSelect's filter refresh before the filtered Attribute pick
  ([`3db87d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/3db87d2e72f89a8c9dfbb86efb6bfc4d86083162))


## v3.4.0 (2026-10-13)

### Bug Fixes

- **fan-out**: Read the Kea client settings once on the request thread
  ([`f572ee1`](https://github.com/marcinpsk/netbox-kea-ng/commit/f572ee1d1d837fd77a0ce76d5c047479d203e0a9))

- **settings**: Check the 0018 switches and keep each test's settings
  ([`4f5f7cf`](https://github.com/marcinpsk/netbox-kea-ng/commit/4f5f7cf37898ebb9bbef6538d15914be62deda06))

### Documentation

- **settings**: Name the Settings page as the home of every runtime setting
  ([`3f75f58`](https://github.com/marcinpsk/netbox-kea-ng/commit/3f75f58c689a170aced262257b72783ff75e5558))

### Features

- **settings**: Move the PLUGINS_CONFIG runtime keys into Settings singletons
  ([`d5777d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/d5777d6167599e243276988625e69499332b2310))


## v3.3.0 (2026-10-13)

### Bug Fixes

- **api**: Give KeaDhcpLink a brief serializer for the change log API
  ([`6945ff8`](https://github.com/marcinpsk/netbox-kea-ng/commit/6945ff84e39e201ca806c4d5ba063296f306e6f8))

- **cache**: Key display Snapshots by the Server connection settings
  ([`df270bf`](https://github.com/marcinpsk/netbox-kea-ng/commit/df270bfbb1d9010fa52ca4146c90263918ec3ecc))

- **catalogue**: Treat a CIDR or address as absent only when both sources agree
  ([`a1640c2`](https://github.com/marcinpsk/netbox-kea-ng/commit/a1640c2e66599d28367adb7e9120491b553cd83a))

- **reservations**: Match a hook by its library name, not by its path
  ([`0d96d0b`](https://github.com/marcinpsk/netbox-kea-ng/commit/0d96d0b5867ce31aa65fe79ca0cebd2681cbc10d))

### Documentation

- **settings**: Clarify that saving Sync Configuration requires view and change permissions
  ([`e84146b`](https://github.com/marcinpsk/netbox-kea-ng/commit/e84146bdfa439d55a6a4ce2c049cb778f78ba450))

### Features

- **settings**: Add a Settings page with the change-logged SyncConfig form
  ([`f90bbc0`](https://github.com/marcinpsk/netbox-kea-ng/commit/f90bbc032a2a3634e92d4bb6cc82cd82e2158d6b))

### Refactoring

- **config**: Read Reservation capabilities and the Lease search Subnet through one config-get
  authority
  ([`649252e`](https://github.com/marcinpsk/netbox-kea-ng/commit/649252eb4a7d163870fc1b70fb3045ebb1bf8ad7))

### Testing

- **cache**: Cover the display cache after a Server change through each path
  ([`713d263`](https://github.com/marcinpsk/netbox-kea-ng/commit/713d2631342c4caabf2c8b1c6f715a6c8a83e1f7))

- **settings**: Require the Settings menu item for a viewer of any section
  ([`866d3d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/866d3d183d2eabc9e625ec272d4d06b0fbac8d08))


## v3.2.0 (2026-10-12)

### Bug Fixes

- Keep a one-Server export on the combined view
  ([`12f30c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/12f30c913f77befccb82cace00899a64bfe10b95))

- Keep an empty Server selection explicit and keep the section filters on Apply
  ([`dfeda9a`](https://github.com/marcinpsk/netbox-kea-ng/commit/dfeda9a1535d4ababfb77058be071af1d2e9b4ba))

- Let the Server selector apply several Servers and keep exports on redirect
  ([`ed1d9d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/ed1d9d2a007bbf5f16e400bba24991a6950b38d3))

- Read the last value of a repeated lease search field on the chooser
  ([`5601edc`](https://github.com/marcinpsk/netbox-kea-ng/commit/5601edc83e62b84eb8b8b94eeacc25b1f3dd3e10))

- Refuse a combined export when a selected Server lacks the family
  ([`3f0d72b`](https://github.com/marcinpsk/netbox-kea-ng/commit/3f0d72b3b3fbb75cc3befbecfdf3d0b012e647d0))

- Stack the invalid Server selection text in its alert
  ([`210a938`](https://github.com/marcinpsk/netbox-kea-ng/commit/210a938917bb398d15d0199a0336afb5bcea2e22))

- **ci**: Collect plugin static files in the integration harness
  ([`2af6927`](https://github.com/marcinpsk/netbox-kea-ng/commit/2af69270527f93e3c313f556808e2317eb85295b))

- **types**: Annotate the shared Reservation form helpers
  ([`f6859fa`](https://github.com/marcinpsk/netbox-kea-ng/commit/f6859fa08e63229424ced7bc2a384070eb50449f))

- **ui**: Build export refusal redirects from named routes
  ([`39baf6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/39baf6bf03e08e07703534003840cc3293b7614f))

- **ui**: Disable the lease Search value during an Attribute change
  ([`f86d1a9`](https://github.com/marcinpsk/netbox-kea-ng/commit/f86d1a93e1d574a17db190b06ff0a9177f93274b))

- **ui**: Drop the CIDR example from the Subnet dropdown help
  ([`9339124`](https://github.com/marcinpsk/netbox-kea-ng/commit/93391245705adfdbb79085ac7b41cfcc526d40f0))

- **ui**: Keep exhausted Servers in the All Servers Subnet ID choices
  ([`0baab1c`](https://github.com/marcinpsk/netbox-kea-ng/commit/0baab1ccebcdb79bb4f5fa321b0be88b7b4b7634))

- **ui**: Keep Lease search controls stable during submit
  ([`99c500c`](https://github.com/marcinpsk/netbox-kea-ng/commit/99c500c76b803fd460f150140e7bae3edfd80235))

- **ui**: Keep the URL when a lease search does not change it
  ([`0de0f5f`](https://github.com/marcinpsk/netbox-kea-ng/commit/0de0f5f35a22784c93013826788280377c58c28d))

- **ui**: Label unlisted Subnets "not listed" and show Catalogue warnings
  ([`c1d7f4c`](https://github.com/marcinpsk/netbox-kea-ng/commit/c1d7f4ca5eecd0e53c8afad32cb3f958a5babfe8))

- **ui**: Move the Add Lease IPAM sync notice into the checkbox help
  ([`0994ab2`](https://github.com/marcinpsk/netbox-kea-ng/commit/0994ab28870429129408d9e283e6b1fd2604c91a))

- **ui**: Report a failed Catalogue in the All Servers Subnet ID choices
  ([`298afd1`](https://github.com/marcinpsk/netbox-kea-ng/commit/298afd1714458c8eaa6ef2a43dadde85f5d1a12d))

- **ui**: Show the code markup in the Subnet edit help
  ([`9985c54`](https://github.com/marcinpsk/netbox-kea-ng/commit/9985c540a29daf73538f1ec3a6722d2d72182c13))

- **ui**: Space the Recent Runs header link with flex
  ([`05a7bfb`](https://github.com/marcinpsk/netbox-kea-ng/commit/05a7bfbad686be0670849695037a58099fecaee6))

- **ui**: Wrap card header badges below the title on narrow screens
  ([`ac003c5`](https://github.com/marcinpsk/netbox-kea-ng/commit/ac003c573459a2244048e17651e9a65233ebaea4))

- **ui**: Wrap long Server names in the workspace
  ([`8d59694`](https://github.com/marcinpsk/netbox-kea-ng/commit/8d596943c8dc318513c33f2b4d1886cb9d6b1e2c))

- **workspace**: Keep the origin on Overview status controls
  ([`218e3fa`](https://github.com/marcinpsk/netbox-kea-ng/commit/218e3fadabb63898f5cd84c72dd3d1579d8783d9))

- **workspace**: Preserve chooser origin and align CI guards
  ([`3ce1a4e`](https://github.com/marcinpsk/netbox-kea-ng/commit/3ce1a4e1ab2ff922c9aff6814603ff9e0a5709b2))

- **workspace**: Retain list queries in row action returns
  ([`80bae63`](https://github.com/marcinpsk/netbox-kea-ng/commit/80bae639f5e1f5428be1fa67f41fed7afd093868))

### Documentation

- Drop remote-id from the Reservation identifier types
  ([`1c14f61`](https://github.com/marcinpsk/netbox-kea-ng/commit/1c14f61e1dd1dbd6dbdd29972a205d7d929f84bb))

- **adr**: Cache display reads and move runtime settings to the database
  ([`568d6e0`](https://github.com/marcinpsk/netbox-kea-ng/commit/568d6e0950693e6ca243fe04817f43480462c647))

- **adr**: Say that a stale entry shows until the first read after its TTL
  ([`7c46dad`](https://github.com/marcinpsk/netbox-kea-ng/commit/7c46dad98cb11f8d0ae9c6d4c9a657f9c4e2ed19))

### Features

- Add the shared combined workspace shell
  ([`6a6b2f4`](https://github.com/marcinpsk/netbox-kea-ng/commit/6a6b2f48c2c77dc60392fce92f811d5fc429adb9))

- Replace the combined lease search with a Server chooser
  ([`5c56aef`](https://github.com/marcinpsk/netbox-kea-ng/commit/5c56aefbf24e48fed3aa9526809e080044ca9876))

- Resolve the Server Scope of combined pages in one place
  ([`5f15d56`](https://github.com/marcinpsk/netbox-kea-ng/commit/5f15d561ee7f0ffe3d0d2cfab6a4ec89cea36011))

- **ui**: Collapse the DHCP plugin import mapping notes
  ([`ecee678`](https://github.com/marcinpsk/netbox-kea-ng/commit/ecee67850f4661ff9c6f15fc4447f259aba5e4a1))

- **ui**: Keep workspace state when switching Servers
  ([`ebdd444`](https://github.com/marcinpsk/netbox-kea-ng/commit/ebdd44409ec70722da0ffbaef413e67b2fe6c40b))

- **ui**: Move DHCP Plugin under Sync and native tabs into the main row
  ([`ea0de93`](https://github.com/marcinpsk/netbox-kea-ng/commit/ea0de93d8d00f5e4832c2990aa048459162727b6))

- **ui**: Offer Subnet dropdowns and move Reservation form notes into help
  ([`2b29811`](https://github.com/marcinpsk/netbox-kea-ng/commit/2b29811a5bc8f3e3d2ab7a3670d3bf2981e0927f))

- **ui**: Retain workspace return paths
  ([`e43e56b`](https://github.com/marcinpsk/netbox-kea-ng/commit/e43e56bbbda265b5e6b044c5d510f47a34c74139))

- **ui**: Unify Server workspace navigation
  ([`0700979`](https://github.com/marcinpsk/netbox-kea-ng/commit/0700979608c167564eadf7e9b3640e804481655c))

### Testing

- Export one Server from the combined views again
  ([`048415b`](https://github.com/marcinpsk/netbox-kea-ng/commit/048415b499f0d0e7953c612bdc2251b13e39777b))

- Verify chooser filters and local export redirects
  ([`980f648`](https://github.com/marcinpsk/netbox-kea-ng/commit/980f6486bc19417be69eca432c452c6b72fa971b))

- **ui**: Assert that page 2 sends no Reservation read to an exhausted Server
  ([`4be1934`](https://github.com/marcinpsk/netbox-kea-ng/commit/4be1934bc35a1fe9b62402e81f6abb3bb37b2eb9))

- **ui**: Make two browser tests pass on NetBox 4.3 and after a filtered pick
  ([`9ffc7c2`](https://github.com/marcinpsk/netbox-kea-ng/commit/9ffc7c261384e03b5dad60107e6b2e42f0bfbbed))

- **ui**: Match the subnet delete link by its path
  ([`de4586f`](https://github.com/marcinpsk/netbox-kea-ng/commit/de4586f86d008bc727d601054a08d000cccd3808))


## v3.1.2 (2026-10-11)

### Bug Fixes

- Name client settings errors on Reservation forms
  ([`d33560c`](https://github.com/marcinpsk/netbox-kea-ng/commit/d33560c607680c0a212a4f76c6f288d7394cdf23))

### Continuous Integration

- Skip the Release run that the release commit starts
  ([`9e08841`](https://github.com/marcinpsk/netbox-kea-ng/commit/9e088416281740174871f2d54b184de921928d66))

### Documentation

- Play each recording when the reader scrolls to it
  ([`91757fc`](https://github.com/marcinpsk/netbox-kea-ng/commit/91757fc9dedac71afb8e940ce5fb1239cc6bdfb7))


## v3.1.1 (2026-10-11)

### Bug Fixes

- Check page media URLs under the site URL in the docs media check
  ([`9d0ce04`](https://github.com/marcinpsk/netbox-kea-ng/commit/9d0ce049f6c2f51f9a92966befebb47cd963d706))

- Read README images with a CommonMark parser in the docs media check
  ([`106d282`](https://github.com/marcinpsk/netbox-kea-ng/commit/106d28286d44ef49b586dec471446713d559cbeb))

### Build System

- **deps**: Bump actions/upload-artifact
  ([`5177216`](https://github.com/marcinpsk/netbox-kea-ng/commit/5177216bba3c3d7da8bce912a2f2f3b1a2964579))

### Continuous Integration

- Deploy only the latest release tag to the documentation site
  ([`6332b1b`](https://github.com/marcinpsk/netbox-kea-ng/commit/6332b1b7b394d3460ce932d9f4b27c9b81db76d9))

- Deploy the documentation site from the release tag after a release
  ([`71d1c79`](https://github.com/marcinpsk/netbox-kea-ng/commit/71d1c79043db1b545fde62ad888166c8267b369a))

- Keep every waiting documentation deployment in the pages queue
  ([`694808e`](https://github.com/marcinpsk/netbox-kea-ng/commit/694808e4a709faecff68010f4290c193e1c75f03))

### Documentation

- Add CI-recorded workflow clips to the documentation site
  ([`43219da`](https://github.com/marcinpsk/netbox-kea-ng/commit/43219dac15b3778f3ac40a540d21f278d0d7a066))

- Give the Kea Control Agent its real deprecation and removal versions
  ([`1cc4666`](https://github.com/marcinpsk/netbox-kea-ng/commit/1cc46669ca008d80d31fac87b9050a93fa128a7e))

- Remove the last committed screenshot and refuse new ones in pre-commit
  ([`01f7aa4`](https://github.com/marcinpsk/netbox-kea-ng/commit/01f7aa498e10e98f42eb48b528ac25a635e233cb))

- Set the docs harness variant for the setup command only
  ([`288900a`](https://github.com/marcinpsk/netbox-kea-ng/commit/288900ae5ad4ec1e28322b8ce8fbe51b145befb7))

- State that a manual Sync by grant needs an active user
  ([`6a13712`](https://github.com/marcinpsk/netbox-kea-ng/commit/6a1371205af643a2cc5af107d426de3a8e1b930f))

- Tell an API client to drop an unusable X-NetBox-Branch header
  ([`b83b536`](https://github.com/marcinpsk/netbox-kea-ng/commit/b83b53681c5eea846c1904d180c21f849e4ed428))

### Testing

- Delete only the claimed Sync rows and cut each clip from its page
  ([`ca4ab1f`](https://github.com/marcinpsk/netbox-kea-ng/commit/ca4ab1f5e17fee686066632852879bf533f60d74))

- Give the edit-lease toast check the request timeout
  ([`5015dd1`](https://github.com/marcinpsk/netbox-kea-ng/commit/5015dd1b719bd51837e0aa79967f9d724aea70e1))

- Record the documentation clips on a harness that persists Kea's configuration
  ([`305e593`](https://github.com/marcinpsk/netbox-kea-ng/commit/305e5937ba069d0f9599ee20a0a614e7b6d156bf))


## v3.1.0 (2026-10-10)


## v3.0.0 (2026-10-10)

### Bug Fixes

- A lease does not rewrite the MAC description of a reserved host
  ([`35c2241`](https://github.com/marcinpsk/netbox-kea-ng/commit/35c22419abfc904f3f1babd4e258f6b523d56635))

- Check a created Lease against its request and show a Reservation of the other kind
  ([`cb91d86`](https://github.com/marcinpsk/netbox-kea-ng/commit/cb91d86e82515a7b3eddffb97766415dc42398f1))

- Fail only the claim rows of a Reservation without a known published name
  ([`9f17762`](https://github.com/marcinpsk/netbox-kea-ng/commit/9f177623bc19f47b7e5c840b11fb8e1c931f4e80))

- Import an addressless Reservation without a known published name
  ([`5fc1584`](https://github.com/marcinpsk/netbox-kea-ng/commit/5fc1584b1d60c72b5126658ac914d083e9623b82))

- Keep proxy values out of the setup script trace
  ([`83ba776`](https://github.com/marcinpsk/netbox-kea-ng/commit/83ba776e93b514f613d51f47565eb15ec901965b))

- Keep Reservation claims free of Kea reads
  ([`eb6af05`](https://github.com/marcinpsk/netbox-kea-ng/commit/eb6af05c4b48c118e5bfa830a1d77ccfed512466))

- Lock the legacy IP during repair and gate lease Sync on its IPAM permissions
  ([`76dcaba`](https://github.com/marcinpsk/netbox-kea-ng/commit/76dcaba615f7be3fa35d5006b85d12e19bbe2652))

- Name every source of the qualifying suffix in the Reservation hostname help
  ([`3ba83c8`](https://github.com/marcinpsk/netbox-kea-ng/commit/3ba83c83d482bcbadba2520fdf80572fef95060f))

- Name the changed lease facts as a list with "and"
  ([`156626b`](https://github.com/marcinpsk/netbox-kea-ng/commit/156626b5479e646097321c58ec9e2cb6b3caacce))

- Name the file line of a lease CSV row in import errors
  ([`e5e21a3`](https://github.com/marcinpsk/netbox-kea-ng/commit/e5e21a37f65ca953c0e46c93c7315ad69a120c04))

- Open the edit form of an addressless Reservation under a Pool suffix
  ([`1eb3cff`](https://github.com/marcinpsk/netbox-kea-ng/commit/1eb3cfffd541de73efb3408277e24a342d8f1f55))

- Open the Reservation edit form when the DDNS suffix is unknown
  ([`8cd906b`](https://github.com/marcinpsk/netbox-kea-ng/commit/8cd906b40fd26c34a99380e21ec012dba825d1d6))

- Prefill the published name of a lease in its Reserve link
  ([`487579d`](https://github.com/marcinpsk/netbox-kea-ng/commit/487579d81a7a8062734dc3c224d918dfb516d6eb))

- Refuse a DHCP plugin import without unconstrained DHCP plugin grants
  ([`8404997`](https://github.com/marcinpsk/netbox-kea-ng/commit/84049978023714797fdd10b4c588cda737c2919f))

- Reject two statistics rows for one Subnet
  ([`9da05b2`](https://github.com/marcinpsk/netbox-kea-ng/commit/9da05b220f79f671190d3047e99e5e2171a8fd50))

- Select the Leases tab on the lease import page and show a full example file
  ([`aa2c909`](https://github.com/marcinpsk/netbox-kea-ng/commit/aa2c90978e2d1aea38491349f7066d269729fd02))

- Show an unknown qualifying suffix on the hostname field
  ([`496d19a`](https://github.com/marcinpsk/netbox-kea-ng/commit/496d19a7760bffedd897718ec05d8f2814c93327))

- Sync the published name from both the lease and the Reservation source
  ([`a72ff57`](https://github.com/marcinpsk/netbox-kea-ng/commit/a72ff57681deb8a8664c7e90904669a88a25a9b9))

- Take a Pool DDNS qualifying suffix from the Pool of the address
  ([`4559ecb`](https://github.com/marcinpsk/netbox-kea-ng/commit/4559ecbebeebf13217a5b63aa8018aee76396d8a))

- Warn when Kea refuses the Subnet utilization read
  ([`2d6b5ce`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d6b5ce4ae0fe180ad92e89474afd0cf8822269b))

- **jobs**: Write the traceback of an unhandled server error to the worker log
  ([`6923b58`](https://github.com/marcinpsk/netbox-kea-ng/commit/6923b584ace271ddc4a600feb301c8a2177a960a))

- **leases**: Compare the hostname of a created lease without case
  ([`ab653a7`](https://github.com/marcinpsk/netbox-kea-ng/commit/ab653a72c63d4d1985bbd0c818ef9cc5ca8c293d))

- **sync**: Classify the legacy link of a delegated prefix that is not current
  ([`eb771ed`](https://github.com/marcinpsk/netbox-kea-ng/commit/eb771ed91b64917e88f091604858a69155464dbf))

### Build System

- **deps**: Bump pydantic from 2.12.5 to 2.13.5
  ([`b65ec3e`](https://github.com/marcinpsk/netbox-kea-ng/commit/b65ec3e46e18ad9261668d24324bb16837ce9baf))

- **deps-dev**: Bump ruff from 0.16.9 to 0.16.10
  ([`4ad2d8a`](https://github.com/marcinpsk/netbox-kea-ng/commit/4ad2d8ae4b9d8c9972b960b10b8c845d38473572))

- **deps-dev**: Bump types-requests
  ([`80caee0`](https://github.com/marcinpsk/netbox-kea-ng/commit/80caee07f13dd3372bddb0feb556f5190fc816ae))

### Chores

- Guard the sync against a hostname that is not the published name
  ([`31ceb88`](https://github.com/marcinpsk/netbox-kea-ng/commit/31ceb8870ee99e3231e64300a8853ce30c9daaaa))

- Match only a reported hostname in kea-sync-hostname-unpublished
  ([`b51ccb0`](https://github.com/marcinpsk/netbox-kea-ng/commit/b51ccb0cce4f8724ac6ca2cb34cd489c69c0848c))

- **templates**: Remove the orphan dashboard and global templates
  ([`3faf8f9`](https://github.com/marcinpsk/netbox-kea-ng/commit/3faf8f9d089885fdc28851d5b99d2c86cbb93ff1))

### Documentation

- Describe the Lease action, creation and signal contract
  ([`4362b52`](https://github.com/marcinpsk/netbox-kea-ng/commit/4362b52689f472fd495f59654614f83483daa4c5))

- Describe the published name of a Reservation hostname
  ([`bd09763`](https://github.com/marcinpsk/netbox-kea-ng/commit/bd097634a8dc66ff5c11a4217ff2bba374079aee))

- **context**: Name the Lease hostname as the lease source's IPAM name
  ([`923d2ab`](https://github.com/marcinpsk/netbox-kea-ng/commit/923d2abc69fb51fdc69d7f0e763acf66459bd910))

- **ipam**: Say why a Global Reservation falls through to its link reports
  ([`0d4865f`](https://github.com/marcinpsk/netbox-kea-ng/commit/0d4865f72df8d6c01e14e23a7adb3a2c2aef0abd))

### Features

- Add one owner for the name that Kea publishes for a reserved hostname
  ([`814a8c2`](https://github.com/marcinpsk/netbox-kea-ng/commit/814a8c287c452e65e829007c9c1867e771c91c34))

- Check a fresh read before a Lease edit or delete, and create Leases from typed requests
  ([`52ce99b`](https://github.com/marcinpsk/netbox-kea-ng/commit/52ce99be8c9648658b2e3121d5a18aaf5150aa68))

- Preview the published name in the Reservation form
  ([`666a4d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/666a4d21e0ad8e6781ff16a05ec15eea586aa8da))

- Reconcile live delegated-prefix Lease ownership safely
  ([`14448c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/14448c97800d5f6ab310433ea14cdbae93da2ce6))

- Reserve a delegated-prefix Lease as a Reservation prefix
  ([`bd748bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/bd748bcd8258647c00c270e20fe64643e061feea))

- Resolve the effective DDNS qualifying suffix of each Subnet
  ([`5779002`](https://github.com/marcinpsk/netbox-kea-ng/commit/5779002e70fc29d3e5ff5eb4a000e49f767e16c1))

- Take the published name in the Reservation add and edit forms
  ([`e3ac265`](https://github.com/marcinpsk/netbox-kea-ng/commit/e3ac2652430960d4621acd21f31396f6d10e77c8))

### Performance Improvements

- **sync**: Skip the lease link classification when no link is unclassified
  ([`e265d5d`](https://github.com/marcinpsk/netbox-kea-ng/commit/e265d5d1f9675a0e99abb0be36b928522ec172ce))

### Refactoring

- Address the review notes on the published-name change
  ([`738ba9e`](https://github.com/marcinpsk/netbox-kea-ng/commit/738ba9e71f6f7be66ab6bd69b76d9403aad2c46e))

- Require the catalogue for a Reservation claim
  ([`cc1e491`](https://github.com/marcinpsk/netbox-kea-ng/commit/cc1e49116297e558a12ff9dc5df05fed22cfefe0))

### Testing

- Check that each sortable htmx table sits inside its container
  ([`3901123`](https://github.com/marcinpsk/netbox-kea-ng/commit/3901123d9ffff1a2c1eb6bc38ecda52f0e4f6d72))

- Pass the verifying catalogue to the Reservation sync state claims
  ([`3aed9d0`](https://github.com/marcinpsk/netbox-kea-ng/commit/3aed9d00cbd424659dc25804357116bc8d3704fe))

- Post a hardware address so the lease journal error tests reach the journal
  ([`3120413`](https://github.com/marcinpsk/netbox-kea-ng/commit/312041379d26e7409cbddf24b6133485d6b31932))

- Record the lease edit and delete replies of a real Kea 3.2
  ([`095a7ba`](https://github.com/marcinpsk/netbox-kea-ng/commit/095a7bab76a554e7a704543e7251678178cd15b8))

- **ipam**: Keep a legacy-marked Prefix in a DNS view syncable
  ([`05d0639`](https://github.com/marcinpsk/netbox-kea-ng/commit/05d0639b6e8a7fbd37f655739c694e8a8f79bfea))

- **jobs**: Move the unhandled server error test next to the DNS view regression
  ([`ca32c6c`](https://github.com/marcinpsk/netbox-kea-ng/commit/ca32c6c1a062775ef7251fa3a4808f83da9ce821))

- **stub**: Derive the transaction time of a lease add from its expire
  ([`32c255b`](https://github.com/marcinpsk/netbox-kea-ng/commit/32c255bd900f9c34a058f2b7f5f0f53fa72aad27))

### Breaking Changes

- The lease_added signal sends creation (the LeaseRequest that Kea confirmed) and lease (the Lease
  that the read back observed, or None), instead of ip_address, hw_address and hostname. The
  leases_deleted signal sends leases (the Lease values whose deletion Kea confirmed) instead of
  ip_addresses. A refused, changed or failed action sends no signal. The DHCPv4 lease CSV import
  requires the hw-address column, and the import result shows the row number and the address of each
  failed row instead of the raw row.


## v2.0.0 (2026-10-08)

### Bug Fixes

- Accept only a local path as a return URL
  ([`51bb3b7`](https://github.com/marcinpsk/netbox-kea-ng/commit/51bb3b720342001e569255783b07f20bfbb7b9ff))

- Bound Subnet ID lease queries to the Kea range
  ([`66a2ca5`](https://github.com/marcinpsk/netbox-kea-ng/commit/66a2ca5c400fb6516ee58202d479681126ccc2ed))

- Check all Reservation MACs before the first MAC write
  ([`910f9bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/910f9bc1c50c6013ddbf3627795568fcfdcf498c))

- Check each Reservation MAC once with a bounded query
  ([`fcca25c`](https://github.com/marcinpsk/netbox-kea-ng/commit/fcca25cf0633714e8646df604d34ad26d169cb00))

- Close coverage and relationship gaps in Lease reads
  ([`4a5d670`](https://github.com/marcinpsk/netbox-kea-ng/commit/4a5d670632e557617c640691b3ba31073bd36640))

- Delete a selected delegated-prefix lease as a prefix
  ([`4d647d0`](https://github.com/marcinpsk/netbox-kea-ng/commit/4d647d0bed6dd849362121f42163eea637c29895))

- Do not link a delegated-prefix lease row to a NetBox IP Address
  ([`b87e539`](https://github.com/marcinpsk/netbox-kea-ng/commit/b87e5390ad9748609427e05f67da5e22d7da4b18))

- Fail one lease delete on a malformed Kea reply
  ([`ce44a99`](https://github.com/marcinpsk/netbox-kea-ng/commit/ce44a99d1aee739790b2518e5207ad0ed07cedc0))

- Hide the background_job label on the lease bulk-delete page
  ([`fd68664`](https://github.com/marcinpsk/netbox-kea-ng/commit/fd68664d2a7fa460dcf00d7c575c1177ef52493c))

- Keep a blank lease search query in the return URL
  ([`e479069`](https://github.com/marcinpsk/netbox-kea-ng/commit/e47906943af97a38a20ea28956fdaa7295fd8373))

- Keep a Reservation conflict a conflict when its MAC does not resolve
  ([`82dd7eb`](https://github.com/marcinpsk/netbox-kea-ng/commit/82dd7ebc3b1f3c8d4d308a5415bcdbe3af17d174))

- Make one event write per MAC sync and check Reservation MACs first
  ([`7d45edc`](https://github.com/marcinpsk/netbox-kea-ng/commit/7d45edcacb3baf94a5355758e9f3ed773ba5ed42))

- Offer lease Sync and Edit only for address leases
  ([`83af234`](https://github.com/marcinpsk/netbox-kea-ng/commit/83af2343ecb170734c260580ff8b708505b20ad5))

- Offer the create-reservation link only for address leases
  ([`7b1866e`](https://github.com/marcinpsk/netbox-kea-ng/commit/7b1866e69c642343a97cd030fe9c7c9016c54bd8))

- Parse lease Subnet IDs as ASCII decimal digits only
  ([`5b9f157`](https://github.com/marcinpsk/netbox-kea-ng/commit/5b9f15781917230c21fbd04f6d636760733258a9))

- Refuse lease Subnet IDs above the Kea range before any request
  ([`298e9a1`](https://github.com/marcinpsk/netbox-kea-ng/commit/298e9a1d100ee42f8e19addb3cb0b505a1ebdf8a))

- Register each Option Definition view once
  ([`8dfc7f1`](https://github.com/marcinpsk/netbox-kea-ng/commit/8dfc7f147c8fccd56bb6aee1e93b46b9c9fe6ca4))

- Render Subnet, Shared Network and Lease page controls in the content block
  ([`81d8257`](https://github.com/marcinpsk/netbox-kea-ng/commit/81d8257490691730bc25902cf1f496bf6067687a))

- Report a Kea reply body that is not a JSON list as a malformed reply
  ([`840f21f`](https://github.com/marcinpsk/netbox-kea-ng/commit/840f21f4708e9614e33f4e6133d5e7ab746c4bd2))

- Return 502 for every Kea transport failure on REST lease search
  ([`06eedc3`](https://github.com/marcinpsk/netbox-kea-ng/commit/06eedc362705aceec916bea364db05bb3782b520))

- Return 502 for every malformed Kea reply on REST lease search
  ([`5107877`](https://github.com/marcinpsk/netbox-kea-ng/commit/5107877e8b86a96e8b6de164174b438647db9b4a))

- Return to the lease search after a lease edit
  ([`5f518f5`](https://github.com/marcinpsk/netbox-kea-ng/commit/5f518f5058ebdda0f982ee76137cecf3b6cbda28))

- Return to the search from the Reserve and Add Reservation links
  ([`e07628d`](https://github.com/marcinpsk/netbox-kea-ng/commit/e07628d883db4fdbc052a85f34b782c877bfb779))

- Run every caught plugin transaction through event_scope.atomic
  ([`b046b5d`](https://github.com/marcinpsk/netbox-kea-ng/commit/b046b5dda09ddf189065151d52fe49153f9d188b))

- Select the Reservations tab on the Reservation import page
  ([`f5f6530`](https://github.com/marcinpsk/netbox-kea-ng/commit/f5f65303ecc214c9bcbc21374100c66860ac32c9))

- Select units from NetBox 4.6.9, where event_tracking first nests
  ([`fb2fb0f`](https://github.com/marcinpsk/netbox-kea-ng/commit/fb2fb0f8b9255ef9256aeacffefe4df4c841c227))

- Serve the lease CSV import at one URL per family
  ([`6ea0120`](https://github.com/marcinpsk/netbox-kea-ng/commit/6ea0120515112ecd65cb0ec5a6cc7748e95dec3e))

- Show a hostname-only Reservation as a host reservation
  ([`efd88f8`](https://github.com/marcinpsk/netbox-kea-ng/commit/efd88f8ba05ee194972e918a00aa47cb889355c0))

- Show a readable message for Kea result 4
  ([`9524bc0`](https://github.com/marcinpsk/netbox-kea-ng/commit/9524bc08f117ef0d939900d594546295675078b1))

- Show no empty meta fields box on the lease bulk-delete page
  ([`00910e7`](https://github.com/marcinpsk/netbox-kea-ng/commit/00910e751385792dbbf726b7d72d1d17a7782a22))

- Show the prefix length on a delegated-prefix lease row
  ([`0acf285`](https://github.com/marcinpsk/netbox-kea-ng/commit/0acf285698d03554802f31af2b472ec255ce2e00))

- Space header icons and tidy the lease import page
  ([`48a1cdf`](https://github.com/marcinpsk/netbox-kea-ng/commit/48a1cdf7a63a5cfabf536255e404503a83cdb020))

### Chores

- Flag a RequestException handler without a RuntimeError sibling
  ([`067cb4d`](https://github.com/marcinpsk/netbox-kea-ng/commit/067cb4d70a9d88fe703ece75b6208bd4a3a81a76))

- **opengrep**: Flag Exception and BaseException inside tuple handlers
  ([`6fef7d5`](https://github.com/marcinpsk/netbox-kea-ng/commit/6fef7d5502b296f1156d2da6c33d7e3c83f1cd55))

- **opengrep**: Guard plugin transactions and NetBox event internals
  ([`a214975`](https://github.com/marcinpsk/netbox-kea-ng/commit/a2149752f7ff9291a54401e60eed6c807a7a0fe8))

### Continuous Integration

- Run the event-rollback tests on NetBox 4.3
  ([`1850b07`](https://github.com/marcinpsk/netbox-kea-ng/commit/1850b07492ea4bcd059dacce32434d4c7a3d7cc7))

### Documentation

- Design for queued events of a rolled-back plugin transaction
  ([`462566d`](https://github.com/marcinpsk/netbox-kea-ng/commit/462566d23ee1493b32eb6ddbf2232d61b6944353))

- Document the Lease observation, REST and CSV contract
  ([`7391ec5`](https://github.com/marcinpsk/netbox-kea-ng/commit/7391ec5e53282b502598c0881e304c8aac509687))

- List the complete Lease export columns and read edges
  ([`4797a3f`](https://github.com/marcinpsk/netbox-kea-ng/commit/4797a3fe69f463d8aac96bb7b2cfdcec66e28e39))

- Name the unit gate in AGENTS.md without a NetBox patch release
  ([`92d83d0`](https://github.com/marcinpsk/netbox-kea-ng/commit/92d83d0438bcd4255a0856770b2e0e124f29a8bf))

- State the NetBox 4.6.9 unit boundary in the design summary
  ([`ae1202f`](https://github.com/marcinpsk/netbox-kea-ng/commit/ae1202f7f6dbe177cef06f0115dcf371989a9195))

- State when event rules see plugin changes, and the known limits
  ([`c3abcd9`](https://github.com/marcinpsk/netbox-kea-ng/commit/c3abcd9c0f00ca3cb29faa0660320fedd0dc8a2c))

### Features

- Add event_scope.atomic as the owner of plugin transactions
  ([`36401ae`](https://github.com/marcinpsk/netbox-kea-ng/commit/36401ae49a720ac3cb4179dfcb0b648e37754f73))

- Read Leases as typed observations in every read consumer
  ([`7ceaad1`](https://github.com/marcinpsk/netbox-kea-ng/commit/7ceaad1997e81402795d626e655c6588d9d3b10e))

### Refactoring

- Catch DatabaseError without its own subclasses
  ([`64eef13`](https://github.com/marcinpsk/netbox-kea-ng/commit/64eef13033477ef441739f7a9f96f08c922cf4b3))

- Catch only the exceptions that each Kea-adjacent try can raise
  ([`25708ab`](https://github.com/marcinpsk/netbox-kea-ng/commit/25708ab8b34103d5aa79fd673eb0d66e28a7ece8))

### Testing

- Answer lease get-all in the branching guard read stub
  ([`9e96255`](https://github.com/marcinpsk/netbox-kea-ng/commit/9e962551662358a4196c415c4df137cf4b168ced))

- Assert a lease with a string subnet-id is excluded and diagnosed
  ([`8c2911d`](https://github.com/marcinpsk/netbox-kea-ng/commit/8c2911d79fe46e90f1185459ca0f156b011dab82))

- Derive the unit gate from the NetBox version, not from event_scope
  ([`d5d4c36`](https://github.com/marcinpsk/netbox-kea-ng/commit/d5d4c362cabca631351daf7cb928bf3020b2122b))

- Exercise missing and null lease subnet-id before reservation lookup
  ([`492f027`](https://github.com/marcinpsk/netbox-kea-ng/commit/492f027488df61de5b745739d1721bcb35dd4d67))

- Expect the not-found warning when a lease vanishes before delete
  ([`7dfe0c6`](https://github.com/marcinpsk/netbox-kea-ng/commit/7dfe0c623280db89017ec0bf047bf4c6a551593e))

- Give the branching guard lease fixtures that a real Kea sends
  ([`e7dd3be`](https://github.com/marcinpsk/netbox-kea-ng/commit/e7dd3be8971e8e472d14fbf3b89fca67826d3c3d))

- Pin the event limits of a late delete guard and a branch merge
  ([`349911d`](https://github.com/marcinpsk/netbox-kea-ng/commit/349911d9c5a08be1fa11d6f6bbfcc91ecf12c93c))

- Remove a prefix Reservation test that pinned a wrong badge
  ([`f32b262`](https://github.com/marcinpsk/netbox-kea-ng/commit/f32b2625ecc27c837fd7de479880e19c1e87f276))

### Breaking Changes

- Export All Leases and All Data use the documented columns family, kind, address, prefix_length,
  subnet_id, state, current, hostname, valid_lifetime, last_transaction, infinite, expires_at, then
  hw_address and client_id for DHCPv4, or duid, iaid, hw_address and preferred_lifetime for DHCPv6.
  A Subnet CIDR search for an unconfigured CIDR is refused instead of returning no leases.

- The leases4 and leases6 REST actions return a normalized Lease observation: count, results,
  diagnostics, complete, next_cursor, query, coverage and evaluated_at. Each result is the public
  Lease projection (family, kind, address, prefix_length, subnet_id, state, current, binding,
  hostname, valid_lifetime, last_transaction and expiration). The UI-enriched keys, the Kea
  extension values and the display labels are gone. Lease CSV exports add the Family, Kind and
  Prefix Length columns and drop the Type, Reserved and NetBox IP columns. Export All Leases and All
  Data refuse an observation with a malformed record. The Current View export is labeled limited
  coverage and is named leases_limited_coverage.csv.


## v1.14.0 (2026-10-07)

### Bug Fixes

- Resolve branch control targets without the script prefix
  ([`fb5175f`](https://github.com/marcinpsk/netbox-kea-ng/commit/fb5175f9acf10d6b3941486da3f0f8802aa47eb9))

- Show a pending reservation on a lease, not Reserved
  ([`07a46fe`](https://github.com/marcinpsk/netbox-kea-ng/commit/07a46fe40d494c448f8419b88a062cc08964a4fb))

### Continuous Integration

- Copy the CA bundle into the compose project for the build secret
  ([`522ba29`](https://github.com/marcinpsk/netbox-kea-ng/commit/522ba29ff5e9f816b53cfef5df95f5dcc8549068))

### Documentation

- Separate the D12 completion note from the snapshot() follow-up
  ([`484e969`](https://github.com/marcinpsk/netbox-kea-ng/commit/484e969c7e86acb8acc62ac4fa0d610e2d4f08fa))

- State that get_client() raises ValueError only
  ([`a3b4715`](https://github.com/marcinpsk/netbox-kea-ng/commit/a3b4715be9d68b74178271b154db07cb434057ae))

### Testing

- Count every runtime snapshot in the documented inventory check
  ([`2ad984d`](https://github.com/marcinpsk/netbox-kea-ng/commit/2ad984d2d51be45a1d08603ada0abae33b9df18d))

- Match branching job test paths at a path boundary
  ([`bfcb8bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/bfcb8bc54b931728b7b0a0f171a283842e8fe0d9))

- Reject a compose secret source that expands to an empty path
  ([`e0acf7a`](https://github.com/marcinpsk/netbox-kea-ng/commit/e0acf7aa135dccb292dffd550983c61bb2ed161a))


## v1.13.0 (2026-10-05)

### Bug Fixes

- A legacy marker kind ends at a word boundary
  ([`0a0eeec`](https://github.com/marcinpsk/netbox-kea-ng/commit/0a0eeec461b1384071793a0ee04bc33462d70c32))

- A plain OSError from a sync snapshot fails only that phase
  ([`b127f39`](https://github.com/marcinpsk/netbox-kea-ng/commit/b127f398cd627bf41351d6b7a3c7124fb63976f4))

- Align ownership routing and sync VRF guidance
  ([`3c0c93c`](https://github.com/marcinpsk/netbox-kea-ng/commit/3c0c93cbb3d8e3c341a63cf678fe52cb6951063e))

- An unknown stale_ip_cleanup mode fails the old cleanup like the reconciliation
  ([`41cd92d`](https://github.com/marcinpsk/netbox-kea-ng/commit/41cd92d5303b785357b325bb4a2feb92ca427377))

- Claim IPAM ownership for per-row sync and lease add
  ([`4530703`](https://github.com/marcinpsk/netbox-kea-ng/commit/453070392f2ecd49392e022aa3b335f06dc55403))

- Clean expired leases when Reservation sync is disabled
  ([`3fcf7d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/3fcf7d67e4514495a1fac86279563e75e04bb22d))

- Cleanup gives an object the hostname of its remaining links
  ([`a37afb3`](https://github.com/marcinpsk/netbox-kea-ng/commit/a37afb381d1c5a9cb3bb233892106a0b3f9ccbf8))

- Drop the per-Server unowned count from sync summaries
  ([`1432d09`](https://github.com/marcinpsk/netbox-kea-ng/commit/1432d095c80cd0fd5477c02c77a9dcd9f4eb55c7))

- Freeze adoption policy only for final-link cleanup
  ([`9264a0c`](https://github.com/marcinpsk/netbox-kea-ng/commit/9264a0cb8e1b60aa10507f86e090f2203f7d8685))

- Handle malformed lease claims and cover reconciliation boundaries
  ([`9d2c0f5`](https://github.com/marcinpsk/netbox-kea-ng/commit/9d2c0f504958def17b6f4110e30cdb8b3df54b43))

- Isolate MAC synchronization writes in a savepoint
  ([`f77c1d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/f77c1d66f6fd8c3319731e4e85132330c26f5e4e))

- KeaClient takes timeout and max_unpaged_leases with no default
  ([`7057edb`](https://github.com/marcinpsk/netbox-kea-ng/commit/7057edb18f69637e2e5b87ed6f1e2c36f2123cd4))

- Keep Server receipts on a forced update
  ([`e6b7b4e`](https://github.com/marcinpsk/netbox-kea-ng/commit/e6b7b4e43467f1041a1c014c4b0aa80c467fb13a))

- Lock ownership links before adoption policy
  ([`f5825b1`](https://github.com/marcinpsk/netbox-kea-ng/commit/f5825b185289669c2a7a984e6a7b9402f9927f40))

- NetBox refuses to start with an unknown stale_ip_cleanup value
  ([`52a1cbd`](https://github.com/marcinpsk/netbox-kea-ng/commit/52a1cbd00fddca89ef464d8a43474e9a387a15ae))

- NetBox validates every netbox_kea setting at startup
  ([`4c0f3d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/4c0f3d6a88c8191cb5d3e926913f89d3c80ef33e))

- NetBox validates sync_enabled at startup too
  ([`928f3b2`](https://github.com/marcinpsk/netbox-kea-ng/commit/928f3b29921d7ac83c0ffd0292b99a9ae03a3c6b))

- One phase compares its own reports with the owner hostname rule
  ([`a7df8f2`](https://github.com/marcinpsk/netbox-kea-ng/commit/a7df8f2efb78ea216c89f22c174321245673c729))

- Permit ownership checks during receipt completion
  ([`f920215`](https://github.com/marcinpsk/netbox-kea-ng/commit/f920215ca3000bf1e86355c000d9e3ee6db966fc))

- Preserve branch refusals and assert cleanup outcomes
  ([`17fe719`](https://github.com/marcinpsk/netbox-kea-ng/commit/17fe7193a7858da3efa3efe538cc1028c6f4e2c3))

- Preserve IPAM upgrade receipts and scoped summaries
  ([`5b9a323`](https://github.com/marcinpsk/netbox-kea-ng/commit/5b9a323c7c2ec1143508e9e5359c960bb4344641))

- Preserve network import completion with invalid global options
  ([`1b2a98e`](https://github.com/marcinpsk/netbox-kea-ng/commit/1b2a98ec1e70a06998bbca245098d06a4335c8c0))

- Preserve operator notes when claiming IP addresses
  ([`eca1ade`](https://github.com/marcinpsk/netbox-kea-ng/commit/eca1ade62d12a8ed62d24ccb335c48b07747daee))

- Preserve prechange data for plugin updates
  ([#233](https://github.com/marcinpsk/netbox-kea/pull/233),
  [`3c43fc2`](https://github.com/marcinpsk/netbox-kea-ng/commit/3c43fc2600e12774175a0f60ee2e7e2a96c99594))

- Preserve shared prefix markers and claimed MAC results
  ([`9290c28`](https://github.com/marcinpsk/netbox-kea-ng/commit/9290c28bb0482447382b8661bcdb7491709694e4))

- Record IPAM sync changes in the changelog
  ([#234](https://github.com/marcinpsk/netbox-kea/pull/234),
  [`33dd3e4`](https://github.com/marcinpsk/netbox-kea-ng/commit/33dd3e4fb0584bd6a382584f744ffb71036f04b1))

- Refuse busy cleanup identities in outer transactions
  ([`792046b`](https://github.com/marcinpsk/netbox-kea-ng/commit/792046b5450d95a42d1a4e8a5c2b10995b40b4cd))

- Refuse busy ownership rows during cleanup
  ([`0ee7ad3`](https://github.com/marcinpsk/netbox-kea-ng/commit/0ee7ad395b3cba21c6d1fb516d95e981897e0287))

- Reject malformed lease subnet IDs before reconciliation
  ([`9ebd9d3`](https://github.com/marcinpsk/netbox-kea-ng/commit/9ebd9d313cbd1b5018393908584afdc5cedef7f1))

- Release deprecated IP ownership after operator edits
  ([`88674c5`](https://github.com/marcinpsk/netbox-kea-ng/commit/88674c517f36c60092d742445d6eb633a3ed69ab))

- Remove obsolete lease mask resolver import
  ([`147d12f`](https://github.com/marcinpsk/netbox-kea-ng/commit/147d12fc23995218721051125db5ebaf8a5e9e58))

- Resolve lease ownership facts from the Kea catalogue
  ([`c7a91b7`](https://github.com/marcinpsk/netbox-kea-ng/commit/c7a91b75ca61c55f0a09ae3139b99303a311b61e))

- Retain delegated-prefix failure diagnostics
  ([`7b41592`](https://github.com/marcinpsk/netbox-kea-ng/commit/7b4159291ccd83abda360abb8cd75d03cc27174f))

- Retain every commit's release guidance in changelog
  ([`c724167`](https://github.com/marcinpsk/netbox-kea-ng/commit/c72416775b11d0152192f8e571a9e99666fc773d))

- Serialize adoption cleanup with policy changes
  ([`58b5a94`](https://github.com/marcinpsk/netbox-kea-ng/commit/58b5a9488124669ca9063be7e501ab79d390241f))

- Sync manually added leases without explicit Subnet IDs
  ([`d892bfa`](https://github.com/marcinpsk/netbox-kea-ng/commit/d892bfad54c4564e45cec284f69c3530216a2efc))

- The MAC address sync does not write the MAC address to the log
  ([`efe1584`](https://github.com/marcinpsk/netbox-kea-ng/commit/efe1584901e3b0aedd52eb6135b7ebb11e0e8584))

- The MAC address sync logs only the exception type
  ([`c640a61`](https://github.com/marcinpsk/netbox-kea-ng/commit/c640a613877bdea8e0879b72b342c79632200a8e))

- The old stale cleanup decides each row under the identity lock
  ([`2ed6c39`](https://github.com/marcinpsk/netbox-kea-ng/commit/2ed6c39eba840b6b6c82224a0caa11fc3e6090fe))

- The old sync paths leave an object unchanged when the marker does not fit
  ([`7a34f07`](https://github.com/marcinpsk/netbox-kea-ng/commit/7a34f0767325c4803b3b0ba253e4fff36f4a90ab))

### Chores

- Drop the upstream author from the pyproject authors
  ([`becd5d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/becd5d106b3947c5ffe55a0d5163565106e5a704))

- Put SPDX copyright headers in each file, with the holders from git blame
  ([`284ecb2`](https://github.com/marcinpsk/netbox-kea-ng/commit/284ecb2fc5b4770e134286242fc10b3d00a3d613))

- **deps**: Bump the github-actions group with 2 updates
  ([`6ed2548`](https://github.com/marcinpsk/netbox-kea-ng/commit/6ed25481a14dc5d75790587ed5d79fdefbfde55f))

- **deps**: Bump virtualenv
  ([`059edae`](https://github.com/marcinpsk/netbox-kea-ng/commit/059edae798e32ea71cfdb26fbdeb6d23a6248987))

- **deps-dev**: Bump ruff from 0.16.8 to 0.16.9
  ([`c048769`](https://github.com/marcinpsk/netbox-kea-ng/commit/c04876986102acec5c5a71ec3aa704702fc2daa3))

- **opengrep**: The IPAM sync job catches OSError, not RequestException
  ([`bd38c9f`](https://github.com/marcinpsk/netbox-kea-ng/commit/bd38c9f7800057f219d89d53630905d65d0120dc))

### Code Style

- Drop em-dashes from the truncation log and the job summary list
  ([`3368d49`](https://github.com/marcinpsk/netbox-kea-ng/commit/3368d498c8e3fc19181d0c3843235becdd24cb3f))

### Continuous Integration

- Codecov waits for both coverage uploads before it reports
  ([`da527e2`](https://github.com/marcinpsk/netbox-kea-ng/commit/da527e2606c099d069366303c7ceb7f6d79f1fe6))

### Documentation

- A branch delete of an object that a Kea server owns is refused
  ([`2723979`](https://github.com/marcinpsk/netbox-kea-ng/commit/2723979f6e3f921e9518e3ed543325e8732e6efd))

- ADR 0006, README and AGENTS.md describe the Reservation phase
  ([`b2d0e72`](https://github.com/marcinpsk/netbox-kea-ng/commit/b2d0e72442d240415c5917b7b6a643cb46f274c6))

- ADR 0006, README and CONTEXT describe the marker and owner rules as built
  ([`025964b`](https://github.com/marcinpsk/netbox-kea-ng/commit/025964b5899a287ebcb4eb970fd20698df17da24))

- Generate IPAM ownership upgrade notes
  ([`0dfe335`](https://github.com/marcinpsk/netbox-kea-ng/commit/0dfe335e7b17ab9ce11b9eef48bfa76b91451ecf))

- IPAM Ownership links stay in main, and a branch delete that reaches one is refused
  ([`2d42645`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d42645038dd9b66b2c09dd3117fcd96aef3de93))

- Lease IP addresses use the Sync VRF, and the summary counts owner disagreements
  ([`6996b6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/6996b6bd31c03c6129dfc2fd3b1e8ccf4e080dc1))

- Refresh generated upgrade notes after develop rebase
  ([`41b50d7`](https://github.com/marcinpsk/netbox-kea-ng/commit/41b50d72f66798c4170d05f8025c54599f866810))

- Regenerate complete IPAM upgrade guidance
  ([`e6ee457`](https://github.com/marcinpsk/netbox-kea-ng/commit/e6ee4570d18e8e6831a2d37799be94c28affcf6e))

- Scope the two-phase last-link rule to IP addresses
  ([`f93902f`](https://github.com/marcinpsk/netbox-kea-ng/commit/f93902fcbb73872556fa538d50762c3bcb9b2d6e))

### Features

- Add the IPAM ownership link model and the confirmation sequence
  ([`2adedde`](https://github.com/marcinpsk/netbox-kea-ng/commit/2adedde4ab0c0824e56a8ee3c4f42993d9ba785e))

- Reconcile Prefixes and IP Ranges with optional deprecation
  ([`c2428c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/c2428c400047f8afb36a071ea4c57bd9fbf7eff2))

- Refuse a branch delete that reaches an IPAM ownership link through NetBox's AbortRequest
  ([`976c15d`](https://github.com/marcinpsk/netbox-kea-ng/commit/976c15d94370e9f54cc9fae268945c0f5cf3ad99))

- The job's lease phase runs through reconcile() and owns its rows through links
  ([`fceb54e`](https://github.com/marcinpsk/netbox-kea-ng/commit/fceb54ef0cd8b2c56ac1dfbadee6e0075a1cf717))

- The job's Reservation phase runs through reconcile()
  ([`1464be7`](https://github.com/marcinpsk/netbox-kea-ng/commit/1464be7330d5c2354eab5af0046b5e2e00481697))

- The old stale cleanup never touches an IP address with an ownership link
  ([`51559a9`](https://github.com/marcinpsk/netbox-kea-ng/commit/51559a900e4e6e4947d8e080f03617d0a62324ca))

- The sync marker is a block that keeps the operator note after it
  ([`9bdd4dd`](https://github.com/marcinpsk/netbox-kea-ng/commit/9bdd4dd66b1ee949ab99f7f29d777e1abed3cb17))

### Performance Improvements

- Skip snapshots for unchanged sync objects
  ([`027b8c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/027b8c9afdfb5c4415910deaf6abe5dd62b687d1))

### Refactoring

- A failed lease snapshot goes through SyncReport.fail_snapshot
  ([`b095fe0`](https://github.com/marcinpsk/netbox-kea-ng/commit/b095fe065f741db052adb678b069e559fd251c52))

- A stale link records the cutoff number of its mark
  ([`a50241b`](https://github.com/marcinpsk/netbox-kea-ng/commit/a50241bf0983d2f4d1ab6e8e2f051bdfeedc3240))

- Adopt IPAM rows and remove legacy sync paths
  ([`aece546`](https://github.com/marcinpsk/netbox-kea-ng/commit/aece546d5ae622b404407a17920a851d9c7580e9))

- Claim DHCP import IPAM ownership
  ([`31ea5dc`](https://github.com/marcinpsk/netbox-kea-ng/commit/31ea5dcdf783b8ab2585dd4930831ad8890f724f))

- Drop Marker.note, which only tests read
  ([`251b033`](https://github.com/marcinpsk/netbox-kea-ng/commit/251b0333a9998bcf9b878644c2820373d0e2acac))

- Remove obsolete claim guards and verify upgrade states
  ([`8b1d9b9`](https://github.com/marcinpsk/netbox-kea-ng/commit/8b1d9b970e29b40a3b3aa5dbf76167f9c60404e4))

- Run bulk Reservation Sync through reconciliation
  ([`afddbfa`](https://github.com/marcinpsk/netbox-kea-ng/commit/afddbfac0dd69f9924ddb53d1894aee74a5aba62))

- The old sync paths drop the two-pass status mode
  ([`c1b885f`](https://github.com/marcinpsk/netbox-kea-ng/commit/c1b885f294a8335d0a1faeec9984c1c427d9bbca))

### Testing

- An incomplete Reservation snapshot keeps a Reservation link that is not the last
  ([`d65f461`](https://github.com/marcinpsk/netbox-kea-ng/commit/d65f461fb48c608f834c34d7eff17c4df39cfbb7))

- Concurrent lease phases, row locks and operator edits on separate connections
  ([`4d6ba2f`](https://github.com/marcinpsk/netbox-kea-ng/commit/4d6ba2f549d55835e32af08422ed9c8dc2c6d0b2))

- Guard 2 pins the relations that a delete in a branch reaches
  ([`66245fb`](https://github.com/marcinpsk/netbox-kea-ng/commit/66245fbc3a90640a49070870f9cdc743da0d9a14))

- IPAM ownership links stay in main through branch sync, discard, merge and revert
  ([`534ba21`](https://github.com/marcinpsk/netbox-kea-ng/commit/534ba21172609db963144de056004780f95b6e00))

- **ui**: The browser cleanup finds its NetBox IP by the sync marker
  ([`f8c5d09`](https://github.com/marcinpsk/netbox-kea-ng/commit/f8c5d091b160660191ef636cb3537f899eeaec99))

### Additional Release Information

- `stale_ip_cleanup = "remove"` now removes expired leases, deleted Reservations and hostless leases
  after their last ownership link becomes stale. On upgrade, it removes only lease rows that expire
  after adoption. Rows already stale get no owner and stay unowned and counted.

- When every configured Server uses the same non-global sync_vrf, an unowned global marker address
  moves into it with its primary key and changelog intact. An existing owner or destination
  collision prevents the move. Mixed VRFs keep the global row. The read-only
  Server.ipam_first_complete_at field records initial completion across enabled job and DHCP import
  observations.


## Unreleased

### Bug Fixes

- A legacy marker kind ends at a word boundary
  ([`8d04bdd`](https://github.com/marcinpsk/netbox-kea/commit/8d04bdde5bdf8c782efd2d20636183b10c09ca88))

- A plain OSError from a sync snapshot fails only that phase
  ([`726a0a3`](https://github.com/marcinpsk/netbox-kea/commit/726a0a3700dca3055cdc4228879d4dea3da30036))

- Align ownership routing and sync VRF guidance
  ([`a5feaeb`](https://github.com/marcinpsk/netbox-kea/commit/a5feaeba8eb4f08afd1064e44814e36a549006be))

- An unknown stale_ip_cleanup mode fails the old cleanup like the reconciliation
  ([`198cbf7`](https://github.com/marcinpsk/netbox-kea/commit/198cbf7ff48101e4e5a24e912cbfdf8d7154047c))

- Claim IPAM ownership for per-row sync and lease add
  ([`98784ed`](https://github.com/marcinpsk/netbox-kea/commit/98784ed6f6ee99a05a00948a60799bd05bb116f9))

- Cleanup gives an object the hostname of its remaining links
  ([`59f9670`](https://github.com/marcinpsk/netbox-kea/commit/59f967094d0388707b6251ee5c1e32019f764632))

- KeaClient takes timeout and max_unpaged_leases with no default
  ([`30c276c`](https://github.com/marcinpsk/netbox-kea/commit/30c276c3913f1d9fda01a8d394f5b53706faa226))

- NetBox refuses to start with an unknown stale_ip_cleanup value
  ([`ad3789d`](https://github.com/marcinpsk/netbox-kea/commit/ad3789d56e82337c10d66680cca1a6c9b816175e))

- NetBox validates every netbox_kea setting at startup
  ([`d2fcc4a`](https://github.com/marcinpsk/netbox-kea/commit/d2fcc4a526d754fc09f16b4c1f61694d7b631115))

- NetBox validates sync_enabled at startup too
  ([`00ea72d`](https://github.com/marcinpsk/netbox-kea/commit/00ea72d5bb002c93fcd24cb5b1f749e7895dfab0))

- One phase compares its own reports with the owner hostname rule
  ([`f43ec13`](https://github.com/marcinpsk/netbox-kea/commit/f43ec13720bd6e6aff7ddccdf1f638e1274f11e1))

- Preserve shared prefix markers and claimed MAC results
  ([`3f7a7e1`](https://github.com/marcinpsk/netbox-kea/commit/3f7a7e1a6face4bd8e4324a4e40323e496c60ab2))

- Reject malformed lease subnet IDs before reconciliation
  ([`6816352`](https://github.com/marcinpsk/netbox-kea/commit/6816352d971e9adc4a2c2d04f57907938a74f581))

- Release deprecated IP ownership after operator edits
  ([`22a9b38`](https://github.com/marcinpsk/netbox-kea/commit/22a9b384597fe5cf67b222fffa869f81c796178c))

- Remove obsolete lease mask resolver import
  ([`5a9f1b1`](https://github.com/marcinpsk/netbox-kea/commit/5a9f1b157a875a42b9895fcf8490a650718c7c76))

- Resolve lease ownership facts from the Kea catalogue
  ([`163ee15`](https://github.com/marcinpsk/netbox-kea/commit/163ee153e6eec126c5b7f30eb4e664fca6978dc1))

- Retain every commit's release guidance in changelog
  ([`c12036d`](https://github.com/marcinpsk/netbox-kea/commit/c12036d240e4275e2dc725e89f22cd31139e8026))

- Sync manually added leases without explicit Subnet IDs
  ([`a0c5696`](https://github.com/marcinpsk/netbox-kea/commit/a0c5696f3db465e4f951cef367640bed8eb38b88))

- The MAC address sync does not write the MAC address to the log
  ([`b1fba1d`](https://github.com/marcinpsk/netbox-kea/commit/b1fba1d9134c54bdcf4a4072fe80fd348b620866))

- The MAC address sync logs only the exception type
  ([`c08f626`](https://github.com/marcinpsk/netbox-kea/commit/c08f6268cdc6cb01c9c3d85d04bcac2967fb73a9))

- The old stale cleanup decides each row under the identity lock
  ([`0902df4`](https://github.com/marcinpsk/netbox-kea/commit/0902df4d1b275328b286f6a5f8a36b22e0c871ff))

- The old sync paths leave an object unchanged when the marker does not fit
  ([`f5c26bd`](https://github.com/marcinpsk/netbox-kea/commit/f5c26bde2d37d5670157b13c096e72d70ea561ac))

### Chores

- Drop the upstream author from the pyproject authors
  ([`becd5d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/becd5d106b3947c5ffe55a0d5163565106e5a704))

- Put SPDX copyright headers in each file, with the holders from git blame
  ([`284ecb2`](https://github.com/marcinpsk/netbox-kea-ng/commit/284ecb2fc5b4770e134286242fc10b3d00a3d613))

- **deps**: Bump the github-actions group with 2 updates
  ([`6ed2548`](https://github.com/marcinpsk/netbox-kea-ng/commit/6ed25481a14dc5d75790587ed5d79fdefbfde55f))

- **deps**: Bump virtualenv
  ([`059edae`](https://github.com/marcinpsk/netbox-kea-ng/commit/059edae798e32ea71cfdb26fbdeb6d23a6248987))

- **deps-dev**: Bump ruff from 0.16.8 to 0.16.9
  ([`c048769`](https://github.com/marcinpsk/netbox-kea-ng/commit/c04876986102acec5c5a71ec3aa704702fc2daa3))

- **opengrep**: The IPAM sync job catches OSError, not RequestException
  ([`9f8890c`](https://github.com/marcinpsk/netbox-kea/commit/9f8890c63f4417e3144aada3e8414768625e9b86))

### Code Style

- Drop em-dashes from the truncation log and the job summary list
  ([`443d7af`](https://github.com/marcinpsk/netbox-kea/commit/443d7af9f6f328533cd4ab51b8dce75c0d2d3cf2))

### Continuous Integration

- Codecov waits for both coverage uploads before it reports
  ([`da527e2`](https://github.com/marcinpsk/netbox-kea-ng/commit/da527e2606c099d069366303c7ceb7f6d79f1fe6))

### Documentation

- A branch delete of an object that a Kea server owns is refused
  ([`db04f5d`](https://github.com/marcinpsk/netbox-kea/commit/db04f5dbee0b208bb1e16a8fef5eb84d1861698b))

- ADR 0006, README and AGENTS.md describe the Reservation phase
  ([`04ba7d0`](https://github.com/marcinpsk/netbox-kea/commit/04ba7d0507e9fcf6d8c24c18fe0dc64e898a38fd))

- ADR 0006, README and CONTEXT describe the marker and owner rules as built
  ([`6f70b16`](https://github.com/marcinpsk/netbox-kea/commit/6f70b16576d863b5cf015a6cad878560c91c921b))

- Generate IPAM ownership upgrade notes
  ([`6fbd846`](https://github.com/marcinpsk/netbox-kea/commit/6fbd8468bc736f51512fdc63c4a36982b8566a63))

- IPAM Ownership links stay in main, and a branch delete that reaches one is refused
  ([`95bce1c`](https://github.com/marcinpsk/netbox-kea/commit/95bce1cd366577cb31c4f27edab566385c16ca93))

- Lease IP addresses use the Sync VRF, and the summary counts owner disagreements
  ([`7c22d2c`](https://github.com/marcinpsk/netbox-kea/commit/7c22d2c2b0b9f903f7eb91288b267e4073ece533))

- Refresh generated upgrade notes after develop rebase
  ([`cd4cc88`](https://github.com/marcinpsk/netbox-kea/commit/cd4cc88ecb52e65d58dcb64b3c17901233d7cb5e))

### Features

- Add the IPAM ownership link model and the confirmation sequence
  ([`5785ee3`](https://github.com/marcinpsk/netbox-kea/commit/5785ee302bda449844d3df53f60d6686c6eafb13))

- Reconcile Prefixes and IP Ranges with optional deprecation
  ([`6212a9e`](https://github.com/marcinpsk/netbox-kea/commit/6212a9e5647871ba8d01a97de3c913d1cb6d6bfd))

- Refuse a branch delete that reaches an IPAM ownership link through NetBox's AbortRequest
  ([`3e481b2`](https://github.com/marcinpsk/netbox-kea/commit/3e481b208018f7d3d9cd90de96ae7acd8f5933bf))

- The job's lease phase runs through reconcile() and owns its rows through links
  ([`18a6629`](https://github.com/marcinpsk/netbox-kea/commit/18a6629fec359603448c1247bd80315aa918c1c1))

- The job's Reservation phase runs through reconcile()
  ([`5730d23`](https://github.com/marcinpsk/netbox-kea/commit/5730d2364be0f7ebc89545f8366c8030cddca68f))

- The old stale cleanup never touches an IP address with an ownership link
  ([`06075aa`](https://github.com/marcinpsk/netbox-kea/commit/06075aa37e78ffca7b7bdaafdd8e8e8bf978b964))

- The sync marker is a block that keeps the operator note after it
  ([`aafdc16`](https://github.com/marcinpsk/netbox-kea/commit/aafdc1614b0ac2a873bbe589bb4ddd348bda7967))

### Refactoring

- A failed lease snapshot goes through SyncReport.fail_snapshot
  ([`1f5fced`](https://github.com/marcinpsk/netbox-kea/commit/1f5fceda5d7cf74c2f91423f1635bfd31f5b0ad0))

- A stale link records the cutoff number of its mark
  ([`1f84f4d`](https://github.com/marcinpsk/netbox-kea/commit/1f84f4dc0c68bba67205489a4234728abe5ee7bf))

- Adopt IPAM rows and remove legacy sync paths
  ([`b3f82c7`](https://github.com/marcinpsk/netbox-kea/commit/b3f82c71b3f9689339013a5fbf1107090b7c5611))

- Claim DHCP import IPAM ownership
  ([`ce8826f`](https://github.com/marcinpsk/netbox-kea/commit/ce8826fd7c2252720361030034da119707be9b7e))

- Drop Marker.note, which only tests read
  ([`eec09fb`](https://github.com/marcinpsk/netbox-kea/commit/eec09fb6f66a9bcbc0708f76572ec714438ee84a))

- Remove obsolete claim guards and verify upgrade states
  ([`1c8c571`](https://github.com/marcinpsk/netbox-kea/commit/1c8c571500656d45b37b8cd71dcc3ed31af4d46a))

- Run bulk Reservation Sync through reconciliation
  ([`4a23238`](https://github.com/marcinpsk/netbox-kea/commit/4a23238be5804000b29dfd9ef994337f5681912d))

- The old sync paths drop the two-pass status mode
  ([`2cf29c2`](https://github.com/marcinpsk/netbox-kea/commit/2cf29c2125fd07802eb29775dca00f4116043d31))

### Testing

- An incomplete Reservation snapshot keeps a Reservation link that is not the last
  ([`a24889a`](https://github.com/marcinpsk/netbox-kea/commit/a24889a69b7a7667c9d5e2115b3adf7596c4ce18))

- Concurrent lease phases, row locks and operator edits on separate connections
  ([`67fd33f`](https://github.com/marcinpsk/netbox-kea/commit/67fd33fc8fa4c491e54047b6a8c4cb524509a20d))

- Guard 2 pins the relations that a delete in a branch reaches
  ([`0938dfb`](https://github.com/marcinpsk/netbox-kea/commit/0938dfb5b67bb256d7f2caf32a4a50a571865584))

- IPAM ownership links stay in main through branch sync, discard, merge and revert
  ([`0840a59`](https://github.com/marcinpsk/netbox-kea/commit/0840a597c3c8c5049d217cfea1643fcebc0bd16f))

- **ui**: The browser cleanup finds its NetBox IP by the sync marker
  ([`8229a76`](https://github.com/marcinpsk/netbox-kea/commit/8229a765f325292ee5c54a428418e673597f37c0))

### Additional Release Information

- `stale_ip_cleanup = "remove"` now removes expired leases, deleted Reservations and hostless leases
  after their last ownership link becomes stale. On upgrade, it removes only lease rows that expire
  after adoption. Rows already stale get no owner and stay unowned and counted.

- When every configured Server uses the same non-global sync_vrf, an unowned global marker address
  moves into it with its primary key and changelog intact. An existing owner or destination
  collision prevents the move. Mixed VRFs keep the global row. The read-only
  Server.ipam_first_complete_at field records initial completion across enabled job and DHCP import
  observations.


## v1.12.0 (2026-10-01)

### Bug Fixes

- A Reservation mutation requires exactly one reply from Kea
  ([`b76b07f`](https://github.com/marcinpsk/netbox-kea-ng/commit/b76b07ff020c642b1c8b8136ff8571f7422177ec))

- Every KeaClient must carry a write guard
  ([`4deb722`](https://github.com/marcinpsk/netbox-kea-ng/commit/4deb7225720bf7bf7a8bfb600c2db9cc6dbf503f))

- KeaIpamSyncJob.enqueue_once accepts a positional interval
  ([`6491095`](https://github.com/marcinpsk/netbox-kea-ng/commit/64910951733a83e11a346d1963e40337cef2f3bd))

- Keep every netbox_kea model in main with a constant resolver
  ([`09eb53b`](https://github.com/marcinpsk/netbox-kea-ng/commit/09eb53b041b0d7df46d43dbfedafabd1ab1d3211))

- Let an error in the SyncConfig save fail as a server error
  ([`66a0709`](https://github.com/marcinpsk/netbox-kea-ng/commit/66a070915fe79d02e243b89f8e19c5f25fd40718))

- Make the branch banner a navbar button, because NetBox renders the navbar twice
  ([`3a856c3`](https://github.com/marcinpsk/netbox-kea-ng/commit/3a856c33d05e872d48176d4c4cef847cf7d31d5a))

- Migration 0018 refuses an invalid sync_interval_minutes by name
  ([`818efc3`](https://github.com/marcinpsk/netbox-kea-ng/commit/818efc38a304310decd21c8b4706d4a1ba08c4e6))

- Read the sync interval from SyncConfig when the job is scheduled
  ([`dd4e44c`](https://github.com/marcinpsk/netbox-kea-ng/commit/dd4e44c8e3d5d51b8108d89f54a294c82000b5fa))

- Refuse a Kea configuration write before the cache invalidation
  ([`9780e03`](https://github.com/marcinpsk/netbox-kea-ng/commit/9780e0317cbf98014ce0faaf9dda21b7f980e304))

### Chores

- **deps**: Bump the uv group across 1 directory with 3 updates
  ([`37cd8d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/37cd8d102e284e6672e1030c2199627a644c2bf0))

### Continuous Integration

- Pin the NetBox release and netbox-branching once, and reuse the integration steps
  ([`f383043`](https://github.com/marcinpsk/netbox-kea-ng/commit/f383043f6514ae68f33a3776ee20af203848a03a))

- Read the coverage settings from pyproject in the branching-test job
  ([`4972f71`](https://github.com/marcinpsk/netbox-kea-ng/commit/4972f718766049e63a6ece02d925a97e84e63b91))

- Run the branching browser tests on the netbox-branching harness variant
  ([`40fbd87`](https://github.com/marcinpsk/netbox-kea-ng/commit/40fbd87abb3693f676043741e7ae576803320da9))

- Run the netbox-branching tests with NetBox 4.7.0 and netbox-branching 1.2.1
  ([`e94c957`](https://github.com/marcinpsk/netbox-kea-ng/commit/e94c95725cbc20af83234625b37a2cf2bbf43ac2))

- Upload the branching-test coverage to Codecov
  ([`9f3bfcd`](https://github.com/marcinpsk/netbox-kea-ng/commit/9f3bfcd3584a826e215e9dc34d6b7ca3920e089f))

### Documentation

- Delete, do not merge, a pre-upgrade branch that changed a Kea server password
  ([`3a5c1f0`](https://github.com/marcinpsk/netbox-kea-ng/commit/3a5c1f0e14abd827786009a95e47a28642a10f9b))

- Describe the increment 4 branching sinks
  ([`dbb6efd`](https://github.com/marcinpsk/netbox-kea-ng/commit/dbb6efdb33bf355dfaec6337cbb08a79294caa64))

- Drop an em-dash from the KeaClient paragraph in AGENTS.md
  ([`35af538`](https://github.com/marcinpsk/netbox-kea-ng/commit/35af5385dcd10d0a978146111daec3de6424ef12))

- Reflow the increment 3 note, add the GraphQL case and the issue numbers
  ([`20cd0f7`](https://github.com/marcinpsk/netbox-kea-ng/commit/20cd0f7eadc3449bfd69542b453c1690a86f52c1))

- Say in AGENTS.md that every KeaClient takes a write guard
  ([`a917e4b`](https://github.com/marcinpsk/netbox-kea-ng/commit/a917e4b2ce876e098c8d64d438510ba9af0cb008))

- Say in the README that a branch refuses plugin writes outside a web request too
  ([`5206294`](https://github.com/marcinpsk/netbox-kea-ng/commit/5206294e06e4d34b96162016bc7c68e3084fd3a9))

- Say that the plugin refuses changes in a branch, and record increment 3
  ([`c8b72b9`](https://github.com/marcinpsk/netbox-kea-ng/commit/c8b72b9f689d344cc87169e857f1b13e1657baf3))

- Say the migration reads PLUGINS_CONFIG once to create the SyncConfig row
  ([`fbb1659`](https://github.com/marcinpsk/netbox-kea-ng/commit/fbb165960b48a26efd1c486b77883a18c318755e))

- Say the Sync Jobs page sets the sync interval, not NetBox admin
  ([`eb0df49`](https://github.com/marcinpsk/netbox-kea-ng/commit/eb0df49439fc82afa52080a1c43ba86357bdbb91))

- Say where the branching browser tests run, and what the banner is
  ([`b92a535`](https://github.com/marcinpsk/netbox-kea-ng/commit/b92a5358c5ef81ed83416b6b9152d240966b57f1))

- Say which unusable branch selections get netbox-branching's HTTP 400
  ([`04d1542`](https://github.com/marcinpsk/netbox-kea-ng/commit/04d1542d11f2b1e88b4c64f6c499037b206556f2))

- State the sync VRF protection and the partial netbox-branching support
  ([`4772200`](https://github.com/marcinpsk/netbox-kea-ng/commit/477220053fd5f015f3b4453cd432ad74338bec4f))

### Features

- Create the SyncConfig row in a migration, so a GET of a sync page writes nothing
  ([`1f08395`](https://github.com/marcinpsk/netbox-kea-ng/commit/1f0839587615c6f7e4aa39a10ccaac10082264e3))

- Fake every netbox_kea migration on a branch, and check it
  ([`c3fb487`](https://github.com/marcinpsk/netbox-kea-ng/commit/c3fb4876a7e5e2007d72c62dff08771a09262fe4))

- KeaClient.command() takes a KeaCommand member and a target family
  ([`5ecbb7a`](https://github.com/marcinpsk/netbox-kea-ng/commit/5ecbb7a3409bf71bb166e2dd9da4effbf1bfcaf7))

- KeaIpamSyncJob fails in a branch before any read
  ([`ed0a3c3`](https://github.com/marcinpsk/netbox-kea-ng/commit/ed0a3c3d3cbbb7f715e371c241d93bb8804b9db4))

- Keep netbox_kea rows in main when netbox-branching is installed
  ([`ed93a49`](https://github.com/marcinpsk/netbox-kea-ng/commit/ed93a490b2d5fb729995179d893f0c9f462a73dc))

- Protect a VRF that a Server syncs into
  ([`cad0731`](https://github.com/marcinpsk/netbox-kea-ng/commit/cad0731c07632223e0b717fd6ee405e1377edda1))

- Refuse a save or a delete of a netbox_kea row in a branch
  ([`4e2f4d3`](https://github.com/marcinpsk/netbox-kea-ng/commit/4e2f4d33f4c72a4ae471ef0052d6542b31c95ba4))

- Refuse plugin changes in a branch, and name the sources of plugin responses
  ([`606f6c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/606f6c96fd67740f0bc4afdb13c06e726cb3f85e))

- Show a branch banner on plugin pages, and no reservation links on the IP panel
  ([`1d3355d`](https://github.com/marcinpsk/netbox-kea-ng/commit/1d3355df62c9b9f219b71884dd3fb994cdb83656))

- The Kea transport refuses a write command in a branch
  ([`4b5907a`](https://github.com/marcinpsk/netbox-kea-ng/commit/4b5907abda55963c5acc7504716e5a266097cd5f))

### Refactoring

- Drop the Reservation reply checks that command() already makes
  ([`d881e5f`](https://github.com/marcinpsk/netbox-kea-ng/commit/d881e5f3364d6b77a0c4c81b0f80e34671ce7c53))

- KeaCommand.is_write names the write kind once
  ([`4438948`](https://github.com/marcinpsk/netbox-kea-ng/commit/4438948ec2a14a15b57205ea9b18751b5305e00e))

- Keep the branch-refusal receivers in branching.py
  ([`450d158`](https://github.com/marcinpsk/netbox-kea-ng/commit/450d158e64cf077969ab4b3cfa47ec1268f61fe6))

- Take SAFE_METHODS from REST framework, and name each refusal code once
  ([`479b080`](https://github.com/marcinpsk/netbox-kea-ng/commit/479b080812890f389c870b9cc821b64ca1200190))

### Testing

- A failed cache invalidation is logged, and the change is still sent and persisted
  ([`096fa6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/096fa6bf4c21bf7ffdeb2512396126d9bcd7f415))

- A merge that deletes a VRF a Server now syncs into fails and changes nothing
  ([`bfe373a`](https://github.com/marcinpsk/netbox-kea-ng/commit/bfe373ade70c84a0c4329afcf64d05458a7c6d9f))

- A REST view outside the plugin gets netbox-branching's 400 for an unready branch header
  ([`cf1b639`](https://github.com/marcinpsk/netbox-kea-ng/commit/cf1b6390ab7cede9a67f8384a29e79d82239797a))

- Add a netbox-branching harness variant and browser tests for Sync all
  ([`b608b80`](https://github.com/marcinpsk/netbox-kea-ng/commit/b608b80bf2bea890930029a3373f266e03b730f3))

- Add archived, failed and empty-cookie rows to the selector table
  ([`7a19222`](https://github.com/marcinpsk/netbox-kea-ng/commit/7a1922259505a30c9eef717db82bf0e2333ac1c0))

- An empty reply to reservation-add raises before the persist step
  ([`7764ba3`](https://github.com/marcinpsk/netbox-kea-ng/commit/7764ba3253fabf83e1a1b40bc02d580cacb071f1))

- BranchActive from a view outside the plugin also gets the 409
  ([`c3916bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/c3916bc1d7bfcb8511847ebcfce8096ab9d880c6))

- Browser tests compare the state from before the page loads
  ([`7494e9b`](https://github.com/marcinpsk/netbox-kea-ng/commit/7494e9b871b631134512aef0dd21bbf430a60fa3))

- Guard 1 sends every method to every plugin URL in a provisioned branch
  ([`bb09994`](https://github.com/marcinpsk/netbox-kea-ng/commit/bb09994dd714a53670c51694263673d02ad3f2fe))

- Guard 1 sends POST, PUT, PATCH and DELETE to every plugin route
  ([`b475ec0`](https://github.com/marcinpsk/netbox-kea-ng/commit/b475ec06e2150555dd72bdb7368a0f2a81e6a1a3))

- Let the test settings and the CI configuration writer load netbox-branching
  ([`6f511fe`](https://github.com/marcinpsk/netbox-kea-ng/commit/6f511fe3e2a5f5efda96f493466381b7754e3c59))

- Name three KeaClient.command() tests after what they assert
  ([`28c2f84`](https://github.com/marcinpsk/netbox-kea-ng/commit/28c2f845bbae7d1a06f66f867aaef1c0d3ef54f1))

- Pass timeout= to the CI configuration writer run
  ([`5024170`](https://github.com/marcinpsk/netbox-kea-ng/commit/502417068223175286f33bc811b64655cda7badf))

- Prove the SyncConfig row on a fresh database comes from migration 0018
  ([`cb57cba`](https://github.com/marcinpsk/netbox-kea-ng/commit/cb57cbadd6bc600074f8fbc6296e8e5f3dc904eb))

- Put the KeaClient.command() tests in their own class
  ([`ec0a5c0`](https://github.com/marcinpsk/netbox-kea-ng/commit/ec0a5c09ba0049f9262f07207556b226971fe31f))

- Remove an unused Kea command helper that used the old command() signature
  ([`af0249a`](https://github.com/marcinpsk/netbox-kea-ng/commit/af0249a856ed97acbbf559324caad3f21ab3d94f))

- The boundary scanner reports a KeaCommand attribute that is not a member
  ([`93ac74a`](https://github.com/marcinpsk/netbox-kea-ng/commit/93ac74a80970ce98307aecdae285f47afca20859))

- The boundary scanner treats a mapping-pattern capture as a rebinding
  ([`fdd80de`](https://github.com/marcinpsk/netbox-kea-ng/commit/fdd80de29a265a5a3076841b5a7546a3dd61fb9f))

- The reservation boundary scanner resolves a name only through its kea import
  ([`7c600f3`](https://github.com/marcinpsk/netbox-kea-ng/commit/7c600f3a55722d99aa967193236f2cf7cd2d63ba))

- Type the cache-invalidation refusal test, so mypy checks its body
  ([`6c3b7bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/6c3b7bc0ec8f2b54c7e1d1e71b71fc9c9efaa89d))

- Type the guard 4 helpers with Sequence, as SeparateDatabaseAndState holds them
  ([`082adc7`](https://github.com/marcinpsk/netbox-kea-ng/commit/082adc7f82cf58b45351c5117c6fe430e44aa204))


## v1.11.0 (2026-10-01)

### Bug Fixes

- Build the Subnet update before the first step, so an edit that NetBox cannot build sends nothing
  ([`aab511e`](https://github.com/marcinpsk/netbox-kea-ng/commit/aab511e917189fa12fadac8fe0c8cd92a576ebbf))

- Compare a Subnet lifetime or timer only when the edit writes it
  ([`9aa05f9`](https://github.com/marcinpsk/netbox-kea-ng/commit/9aa05f9b023fe4ebd25c595f20d548db8fdd018b))

- Keep Shared Network facts out of the Catalogue, and fail closed on an unknown membership
  ([`3807b49`](https://github.com/marcinpsk/netbox-kea-ng/commit/3807b49858f9922f428cb450083a164cc154f825))

- Keep the option text that Kea holds when a save leaves the value
  ([`304e095`](https://github.com/marcinpsk/netbox-kea-ng/commit/304e095edd9885555f5a55ad7e0a1f7e4d1a6082))

- Name a live value that the edit form cannot show
  ([`c0e6c0e`](https://github.com/marcinpsk/netbox-kea-ng/commit/c0e6c0eaa89dec80e62495d11cc89baefdb207e9))

- Name config-set in the help of the shared network and server options edit pages
  ([`9d76e31`](https://github.com/marcinpsk/netbox-kea-ng/commit/9d76e31cc77b3f6b37ccf1ff5ec11394dc853746))

- Redirect the Pool add GET when NetBox cannot confirm the Subnet
  ([`bc30b73`](https://github.com/marcinpsk/netbox-kea-ng/commit/bc30b73491a2ae2e679899f9ddb761d5593d353d))

- Refuse a Shared Network or Subnet edit whose shown values changed in Kea
  ([`7cdd103`](https://github.com/marcinpsk/netbox-kea-ng/commit/7cdd103f8a45d7a390f2bf4a0b8ab3ec0b6c2f73))

- Refuse a Subnet edit when a live Pool entry is malformed, instead of dropping it
  ([`94454fa`](https://github.com/marcinpsk/netbox-kea-ng/commit/94454faae0d00dd7ef33d3e5c0ab1265c5439516))

- Refuse a Subnet form whose page could not load the Shared Networks
  ([`ec21d5f`](https://github.com/marcinpsk/netbox-kea-ng/commit/ec21d5f5bbcc5f5be66c65421dff0ae20a5b6ce0))

- Scan only comments and docstrings for source line numbers, and say an unknown membership sends no
  undo
  ([`4cc3c5f`](https://github.com/marcinpsk/netbox-kea-ng/commit/4cc3c5fdcf986c6dbe82bb0f51fb6e4492285ae8))

- Select the managed DHCP Option entry with one rule for display and save
  ([`fb00a3b`](https://github.com/marcinpsk/netbox-kea-ng/commit/fb00a3b2c335c409508a10be0d699414ffb48bd7))

- Show why Kea could not persist a Reservation change
  ([`aa24096`](https://github.com/marcinpsk/netbox-kea-ng/commit/aa240963dd4d51c963356b0ed1b23a416e8e9717))

- **config_write**: Catch only a malformed configuration, and require a Verified Subnet for Subnet
  options
  ([`9557842`](https://github.com/marcinpsk/netbox-kea-ng/commit/9557842464c0ccaa5468b071fcd011e5a83f12ee))

- **config_write**: Check the Pool before the send, and keep ID reuse from reading as a rejection
  ([`21a0d39`](https://github.com/marcinpsk/netbox-kea-ng/commit/21a0d390c6faf656c7de0c13b2ea039e93326372))

- **config_write**: Keep the outcome when the lock transaction fails to commit after the change
  ([`3452dc2`](https://github.com/marcinpsk/netbox-kea-ng/commit/3452dc21bcf9c90db4172c4d435d4c2e7a757d8a))

- **config_write**: Refuse a Subnet edit whose Shared Network changed after the page
  ([`ac350b5`](https://github.com/marcinpsk/netbox-kea-ng/commit/ac350b562c60ebddcf9e385e8cc58d5394d310bc))

- **config_write**: Send Subnet delete and Pool writes only to the Subnet the page showed
  ([`fe1b182`](https://github.com/marcinpsk/netbox-kea-ng/commit/fe1b1820a8c783b39ca6bf50df540d3bf6aa6996))

- **dhcp_options**: Refuse a save when a shown option value changed
  ([`1040349`](https://github.com/marcinpsk/netbox-kea-ng/commit/1040349379a40f4a1573dda69621b25136dc1833))

- **kea**: Keep the Pool-level fields of each Pool that a Subnet edit keeps
  ([`8eb8005`](https://github.com/marcinpsk/netbox-kea-ng/commit/8eb8005122f6fb5b2ab5355dbdb1b084ae46b4b9))

- **kea**: Send Pool changes only as subnet delta commands
  ([`f2e0ece`](https://github.com/marcinpsk/netbox-kea-ng/commit/f2e0ece50834daf9ecea0ed8d9543891cd5fc502))

- **opengrep**: Exempt only a lambda passed to _run_config_change
  ([`405ff45`](https://github.com/marcinpsk/netbox-kea-ng/commit/405ff451f21d4f82cf8fb71914275f625748a548))

- **opengrep**: Refuse a _run_config_change defined outside views/_base.py
  ([`6e75f4c`](https://github.com/marcinpsk/netbox-kea-ng/commit/6e75f4c84123339c6549aadaa8f3cfce07fe10aa))

- **scripts**: End a stalled download in the Kea recording script
  ([`9ef124b`](https://github.com/marcinpsk/netbox-kea-ng/commit/9ef124b30e5b92aca6fee3289bbcdf9256b45e1b))

### Chores

- **coverage**: Exclude raise NotImplementedError
  ([`a13bc03`](https://github.com/marcinpsk/netbox-kea-ng/commit/a13bc03368c76578ada14b0203b17b3b9312f2dd))

- **opengrep**: Require timeout= on every subprocess call
  ([`2576714`](https://github.com/marcinpsk/netbox-kea-ng/commit/257671457b88b80875d0e92d25cb3eed1a36c2a8))

### Continuous Integration

- Make the unit-test coverage run read pyproject's coverage config
  ([`c85e9d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/c85e9d12a92878dc244ee01bf5331408098acf9c))

### Documentation

- Escape the pipe in Family | None, so the R4-N1 row keeps four columns
  ([`5e4bfa9`](https://github.com/marcinpsk/netbox-kea-ng/commit/5e4bfa9ced54338359fce0c1885892fd11f2b7c3))

- Netbox-branching compatibility design (ratified r6) and ADR 0007
  ([`9d66dcf`](https://github.com/marcinpsk/netbox-kea-ng/commit/9d66dcf03b75fe6b8b3deb8447ea78dd44bcf0a7))

- Remove the review history from the netbox-branching design
  ([`88f0188`](https://github.com/marcinpsk/netbox-kea-ng/commit/88f0188299367c50dbf2ca50c0c42d78f4f88496))

- Say which read each check under the lock sends
  ([`d1ea9bd`](https://github.com/marcinpsk/netbox-kea-ng/commit/d1ea9bdd1373c38dbea84d39f8a1959bb16742a4))

- Scope two netbox-branching acceptance conditions to the contract table
  ([`c882ce2`](https://github.com/marcinpsk/netbox-kea-ng/commit/c882ce2e91ee518744e8f5046a812ad77a5a6e5d))

- Tell operators that a database idle timeout can end the change lock
  ([`4c5670b`](https://github.com/marcinpsk/netbox-kea-ng/commit/4c5670bfba9dc9dcbe8534a5ee88af3b50edf988))

- **adr**: ADR 0007 names the writes that its branch refusal does not cover
  ([`d9f9347`](https://github.com/marcinpsk/netbox-kea-ng/commit/d9f9347e8517b432406a9f9bbba80906cc20215c))

- **adr**: Say that the ADR 0007 refusals arrive in the tracked increments
  ([`77a2431`](https://github.com/marcinpsk/netbox-kea-ng/commit/77a24316ea8f2e33648e5ec85184c9b9e562cac8))

- **agents**: Name #207 as the removal ticket, and say that old write paths skip the lock
  ([`2fdc7c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/2fdc7c44e2e9cf8057a07b6a0120ccc0c0b80c2a))

### Features

- Log a Configuration Change that holds the Kea server lock longer than the lock wait
  ([`c428c04`](https://github.com/marcinpsk/netbox-kea-ng/commit/c428c04a235388a08086a4cf4e126ac77eeb2fa7))

- **config_write**: Add the Configuration Change outcome and use it for Shared Network add and
  delete
  ([`6d56f99`](https://github.com/marcinpsk/netbox-kea-ng/commit/6d56f99db295595d9482462c29fce085d9cc7cac))

- **opengrep**: Refuse a broad except around a config_write call in a view
  ([`b84c9d5`](https://github.com/marcinpsk/netbox-kea-ng/commit/b84c9d5ce27a1fc310134385ad0bba59d80746df))

### Performance Improvements

- Check a Subnet after a step with one Subnet list read
  ([`3fe210b`](https://github.com/marcinpsk/netbox-kea-ng/commit/3fe210bfe6adec2e334fd7f2876caae2077ff462))

- Send no config-get from the Subnet add and edit POST
  ([`a91524a`](https://github.com/marcinpsk/netbox-kea-ng/commit/a91524a5128bd09771472c0ac26046ce09acc5c6))

- Take the target Shared Network from the Subnet scope read
  ([`fe60730`](https://github.com/marcinpsk/netbox-kea-ng/commit/fe607303cd1afb8810c6842307e415711bf73536))

### Refactoring

- Delete the last old write exceptions, and refuse a view that catches the rejection
  ([`61ad2be`](https://github.com/marcinpsk/netbox-kea-ng/commit/61ad2bed063d2b3393f3ba122430b6707368ba40))

- Move the form option projection to dhcp_options
  ([`981fe1a`](https://github.com/marcinpsk/netbox-kea-ng/commit/981fe1a7e4545fd493dc1e71d566d7598efd571c))

- One typed Pool parser, with Pool form errors for out-of-Subnet and overlapping Pools
  ([#216](https://github.com/marcinpsk/netbox-kea/pull/216),
  [`c1ecf1a`](https://github.com/marcinpsk/netbox-kea-ng/commit/c1ecf1a6c25d2a0b6e1445ef3263bc79a2f36f8d))

- Rename the Subnet membership fields to original_network
  ([`e6cb2bd`](https://github.com/marcinpsk/netbox-kea-ng/commit/e6cb2bdd0bbb032e371ce509f9067f2757e75bb9))

- **config_write**: Add a Subnet and assign it to a Shared Network as one change
  ([#223](https://github.com/marcinpsk/netbox-kea/pull/223),
  [`390c151`](https://github.com/marcinpsk/netbox-kea-ng/commit/390c15122ce1ce8c42d00d47c2228b903bc79280))

- **config_write**: Edit a Subnet and move it between Shared Networks as one change
  ([`2dc2645`](https://github.com/marcinpsk/netbox-kea-ng/commit/2dc264582430a8ff12c6b9797f2cdf2637e9012f))

- **config_write**: Run the read-modify-write changes through config_write
  ([`04ed6bd`](https://github.com/marcinpsk/netbox-kea-ng/commit/04ed6bd396a210df335654fa460b051be152c4a3))

- **forms**: Derive the hidden shown copies from one declaration
  ([`5a2df92`](https://github.com/marcinpsk/netbox-kea-ng/commit/5a2df92a0437ebd2f1038dc68844224ebbf0ae1d))

- **pools**: Move the Pool type and its parser below kea.py
  ([`8c383a4`](https://github.com/marcinpsk/netbox-kea-ng/commit/8c383a45e9eed9f39e26939732bf4e876f710702))

- **reservations**: Use the shared config_write persist step
  ([#219](https://github.com/marcinpsk/netbox-kea/pull/219),
  [`2d5c4d0`](https://github.com/marcinpsk/netbox-kea-ng/commit/2d5c4d0deb16a36a55fea795d3693dbbf233dcbe))

### Testing

- Assert the commands of the refused GET in the null option-data edit test
  ([`3b440c4`](https://github.com/marcinpsk/netbox-kea-ng/commit/3b440c4e740fe23ec70934fddec77f256f3feea9))

- Cover a failed Pool sync in the IPAM job
  ([`dee9c38`](https://github.com/marcinpsk/netbox-kea-ng/commit/dee9c3868f07ec58f12b3323b9417e60bebd61ca))

- Fail loudly when a stub Subnet names a Shared Network that the stub does not hold
  ([`d0a9ab9`](https://github.com/marcinpsk/netbox-kea-ng/commit/d0a9ab9276ac7cfcd3b96c8bbe2110dbb30b525f))

- Fail on a source line number in a comment or docstring
  ([`bd79cef`](https://github.com/marcinpsk/netbox-kea-ng/commit/bd79cef5c1c0f397b0fae64e51837040d9f16a5b))

- Name the behaviour instead of source line numbers in test docstrings
  ([`90b61e6`](https://github.com/marcinpsk/netbox-kea-ng/commit/90b61e667497ae5bb5550ac6c5231d49d87bdd95))

- Name the code that the Subnet view tests exercise today
  ([`7cd4de7`](https://github.com/marcinpsk/netbox-kea-ng/commit/7cd4de70f41484ddf44ae803f9329e935624eb58))

- Name the inherited option tests after _inherited_subnet_options
  ([`e44f86f`](https://github.com/marcinpsk/netbox-kea-ng/commit/e44f86ff906061289acdddd667a3a19d7506307e))

- Refuse a dotted --cov source, which splits the psycopg error classes
  ([`f257e01`](https://github.com/marcinpsk/netbox-kea-ng/commit/f257e012f9cc8960f64c31bd29a329d35baacea2))

- **config_write**: A Pool failure whose read shows the change and another writer's Pool is unknown
  ([`fe4cdbb`](https://github.com/marcinpsk/netbox-kea-ng/commit/fe4cdbb344a1d6d843991f5ebd12dda6635f18b9))

- **config_write**: Cover a non-lock database error and a missing TLS file on the change
  ([`2c6debf`](https://github.com/marcinpsk/netbox-kea-ng/commit/2c6debfe0fdf6eeea0e5e5d1697f514151d1bfea))

- **config_write**: Cover the Subnet options target checks and a config-get without a configuration
  ([`b0be1d2`](https://github.com/marcinpsk/netbox-kea-ng/commit/b0be1d2d4bd10fa26e2216244a2364af522e3855))

- **config_write**: Tighten the Pool-keep test to an NTP-only save
  ([`741c9ea`](https://github.com/marcinpsk/netbox-kea-ng/commit/741c9ea5cda69bc8893d647909b170bd7996c5e1))

- **kea**: Take Kea command names from a recorded list-commands reply
  ([`d2990cf`](https://github.com/marcinpsk/netbox-kea-ng/commit/d2990cfb67c9d415be9aba3b12b83b6fe315cc74))

- **kea_stub**: Answer the Subnet edit commands in SubnetDaemon
  ([`c9e993c`](https://github.com/marcinpsk/netbox-kea-ng/commit/c9e993c783d994d73f8e3f234d6d5d8feb80a31f))

- **kea_stub**: Check the commands that a list-commands Response object advertises
  ([`be294b1`](https://github.com/marcinpsk/netbox-kea-ng/commit/be294b14db900de914c50ba3b7960d26d6f882a0))

- **subnets**: Remove subnet_cidr from the Kea Pool objects in two fixtures
  ([`8d4cf9d`](https://github.com/marcinpsk/netbox-kea-ng/commit/8d4cf9d2e67630f40f8ac63c6f63956f79d07e2e))

- **views**: A Subnet that Kea holds in another text form saves from its page
  ([`eaa8fe4`](https://github.com/marcinpsk/netbox-kea-ng/commit/eaa8fe4e0b06465978d46114704732d269fe3e4d))


## v1.10.2 (2026-09-28)

### Bug Fixes

- Run each DHCP-plugin import write in a savepoint, and pass sync a parsed Subnet network (#199)
  ([#215](https://github.com/marcinpsk/netbox-kea/pull/215),
  [`c449171`](https://github.com/marcinpsk/netbox-kea-ng/commit/c449171cb341bd5aab853459871e04138966819f))

### Chores

- **deps**: Bump the github-actions group with 4 updates
  ([#193](https://github.com/marcinpsk/netbox-kea/pull/193),
  [`c5abb6b`](https://github.com/marcinpsk/netbox-kea-ng/commit/c5abb6b9e1b5269e9f22acaac60e724cd0e2e44a))

- **deps-dev**: Bump djangorestframework-stubs from 3.17.1 to 3.18.0
  ([#163](https://github.com/marcinpsk/netbox-kea/pull/163),
  [`3f91cd8`](https://github.com/marcinpsk/netbox-kea-ng/commit/3f91cd8c3b7cf3f2db64bf61df1ed497039c9aa8))

- **deps-dev**: Bump python-semantic-release from 10.6.2 to 10.7.0
  ([#192](https://github.com/marcinpsk/netbox-kea/pull/192),
  [`242ed87`](https://github.com/marcinpsk/netbox-kea-ng/commit/242ed87fd5356d891b371e32e7716844a61539b3))

- **deps-dev**: Bump ruff from 0.16.7 to 0.16.8
  ([#191](https://github.com/marcinpsk/netbox-kea/pull/191),
  [`e059a51`](https://github.com/marcinpsk/netbox-kea-ng/commit/e059a51d46c8aafb624f39ebcfa116df814cdde9))

### Documentation

- Record the Config Write outcome and IPAM ownership decisions
  ([#195](https://github.com/marcinpsk/netbox-kea/pull/195),
  [`cb2d712`](https://github.com/marcinpsk/netbox-kea-ng/commit/cb2d712ea65d961552c698b1236708266f243a39))

### Testing

- **ui**: Assert the harness data exists instead of skipping (#160)
  ([#194](https://github.com/marcinpsk/netbox-kea/pull/194),
  [`046e625`](https://github.com/marcinpsk/netbox-kea-ng/commit/046e625e9bcda336972b7a5559672a5c9b8159db))


## v1.10.1 (2026-09-21)

### Bug Fixes

- **ui**: Hide the Help button this package ships no page for
  ([#181](https://github.com/marcinpsk/netbox-kea/pull/181),
  [`c197115`](https://github.com/marcinpsk/netbox-kea-ng/commit/c197115cb69d9d510aa2f24b033872bc1f892dca))


## v1.10.0 (2026-09-19)

### Bug Fixes

- Catalog ([#142](https://github.com/marcinpsk/netbox-kea/pull/142),
  [`4872b00`](https://github.com/marcinpsk/netbox-kea-ng/commit/4872b00a6cce0ef3120e785447c8dbe2a68ffdf1))

- Restore pytest-django database semantics and repair a squashed-away migration dependency (#153)
  ([#159](https://github.com/marcinpsk/netbox-kea/pull/159),
  [`b76318b`](https://github.com/marcinpsk/netbox-kea-ng/commit/b76318bb0dbd706b679dc579ff6740cebeb10c21))

- Send Kea's subnet lifetime parameter names on subnet update
  ([#177](https://github.com/marcinpsk/netbox-kea/pull/177),
  [`266679e`](https://github.com/marcinpsk/netbox-kea-ng/commit/266679e0bf2ab88b1e91975d3e5abbea084b758d))

### Chores

- **deps**: Bump codecov/codecov-action from 7.0.0 to 7.1.0 in the github-actions group
  ([#167](https://github.com/marcinpsk/netbox-kea/pull/167),
  [`96496ce`](https://github.com/marcinpsk/netbox-kea-ng/commit/96496ce6fc95f3236f615bb708f2a262bb6e8c13))

- **deps**: Bump sqlparse in the uv group across 1 directory
  ([#138](https://github.com/marcinpsk/netbox-kea/pull/138),
  [`09640c9`](https://github.com/marcinpsk/netbox-kea-ng/commit/09640c989174f89fce0bd5aa29ce84492a16324a))

- **deps**: Bump the github-actions group across 1 directory with 3 updates
  ([#158](https://github.com/marcinpsk/netbox-kea/pull/158),
  [`e1b2a95`](https://github.com/marcinpsk/netbox-kea-ng/commit/e1b2a9595afb3d79570127448e24fc097259d772))

- **deps**: Bump the github-actions group with 2 updates
  ([#149](https://github.com/marcinpsk/netbox-kea/pull/149),
  [`5df698e`](https://github.com/marcinpsk/netbox-kea-ng/commit/5df698e4f0d85e1e37d712fba072e46f3e0c9fc9))

- **deps**: Bump the github-actions group with 3 updates
  ([#145](https://github.com/marcinpsk/netbox-kea/pull/145),
  [`d7e870e`](https://github.com/marcinpsk/netbox-kea-ng/commit/d7e870ee6fa1ff8c0db5fe92d6193a4c6a2e7c19))

- **deps**: Bump the uv group across 1 directory with 2 updates
  ([#162](https://github.com/marcinpsk/netbox-kea/pull/162),
  [`45480dd`](https://github.com/marcinpsk/netbox-kea-ng/commit/45480dd4222ede9061fef3fc4c72a57b7eadc5ad))

- **deps-dev**: Bump mypy from 2.3.0 to 2.3.1
  ([#143](https://github.com/marcinpsk/netbox-kea/pull/143),
  [`f90aacd`](https://github.com/marcinpsk/netbox-kea-ng/commit/f90aacdd21bdab1f2e05943fb6c26df257beb397))

- **deps-dev**: Bump pre-commit from 4.6.1 to 4.6.2
  ([#134](https://github.com/marcinpsk/netbox-kea/pull/134),
  [`68a135d`](https://github.com/marcinpsk/netbox-kea-ng/commit/68a135dd0a0f8cad398c9e3f7a576d039165b2fd))

- **deps-dev**: Bump pytest-django from 4.12.0 to 4.14.0
  ([#133](https://github.com/marcinpsk/netbox-kea/pull/133),
  [`872a5d6`](https://github.com/marcinpsk/netbox-kea-ng/commit/872a5d6f4f0653eb8fc1cfcc1224a14590729f2b))

- **deps-dev**: Bump pytest-playwright from 0.8.0 to 0.9.0
  ([#164](https://github.com/marcinpsk/netbox-kea/pull/164),
  [`7f3bfba`](https://github.com/marcinpsk/netbox-kea-ng/commit/7f3bfbadbb104c878d45d171bb3adc7c4c8345be))

- **deps-dev**: Bump pytest-playwright from 0.8.0 to 0.9.0
  ([#136](https://github.com/marcinpsk/netbox-kea/pull/136),
  [`93be512`](https://github.com/marcinpsk/netbox-kea-ng/commit/93be51221a234d900b27543ceaf6949276addaed))

- **deps-dev**: Bump python-semantic-release from 10.6.1 to 10.6.2
  ([#151](https://github.com/marcinpsk/netbox-kea/pull/151),
  [`6f040f2`](https://github.com/marcinpsk/netbox-kea-ng/commit/6f040f2c17653d919a05d5039fae9974cf9754f3))

- **deps-dev**: Bump ruff from 0.16.1 to 0.16.2
  ([#135](https://github.com/marcinpsk/netbox-kea/pull/135),
  [`3291763`](https://github.com/marcinpsk/netbox-kea-ng/commit/32917634805b1d501061244bb2d6dccb466c7ed7))

- **deps-dev**: Bump ruff from 0.16.2 to 0.16.3
  ([#144](https://github.com/marcinpsk/netbox-kea/pull/144),
  [`67dc1c1`](https://github.com/marcinpsk/netbox-kea-ng/commit/67dc1c1391ef564d34c2f9a0e5bf3e8e9bbee910))

- **deps-dev**: Bump ruff from 0.16.3 to 0.16.4
  ([#148](https://github.com/marcinpsk/netbox-kea/pull/148),
  [`a5f5a95`](https://github.com/marcinpsk/netbox-kea-ng/commit/a5f5a950cefb68a4807c9698e7e834665c75a4eb))

- **deps-dev**: Bump ruff from 0.16.4 to 0.16.6
  ([#156](https://github.com/marcinpsk/netbox-kea/pull/156),
  [`4bb5fab`](https://github.com/marcinpsk/netbox-kea-ng/commit/4bb5fabff3872c48b11d9604284fe3d0111f19af))

- **deps-dev**: Bump ruff from 0.16.4 to 0.16.7
  ([#166](https://github.com/marcinpsk/netbox-kea/pull/166),
  [`32cefd7`](https://github.com/marcinpsk/netbox-kea-ng/commit/32cefd799d7dedfc7c16755b286f95633e28dae8))

- **deps-dev**: Bump types-pyyaml from 6.0.12.20250915 to 6.0.12.20260906
  ([#165](https://github.com/marcinpsk/netbox-kea/pull/165),
  [`108f76c`](https://github.com/marcinpsk/netbox-kea-ng/commit/108f76c7db1cbf43da8ee4bee0e80d4ddc074408))

- **deps-dev**: Bump types-requests ([#157](https://github.com/marcinpsk/netbox-kea/pull/157),
  [`a2ee20b`](https://github.com/marcinpsk/netbox-kea-ng/commit/a2ee20be812c382f10c74a9c3f79784e715a6c16))

### Documentation

- Record the Server Configuration split and track the ADRs
  ([#176](https://github.com/marcinpsk/netbox-kea/pull/176),
  [`8a6b0da`](https://github.com/marcinpsk/netbox-kea-ng/commit/8a6b0daaca78d4e09ed69336ddb463e7922d60f3))

### Features

- Reservation rework ([#147](https://github.com/marcinpsk/netbox-kea/pull/147),
  [`9dcd502`](https://github.com/marcinpsk/netbox-kea-ng/commit/9dcd502e31e0a6b0859c6b5709b72eb89e4f666d))


## v1.9.0 (2026-08-13)

### Features

- Read subnet suggestions from subnet_cmds on both datalists
  ([#119](https://github.com/marcinpsk/netbox-kea/pull/119),
  [`6727f4f`](https://github.com/marcinpsk/netbox-kea-ng/commit/6727f4fd9b495fb9d5ada3f45c7c689f4d20443e))


## v1.8.0 (2026-08-11)

### Chores

- **deps**: Bump django in the uv group across 1 directory
  ([#118](https://github.com/marcinpsk/netbox-kea/pull/118),
  [`ed0c684`](https://github.com/marcinpsk/netbox-kea-ng/commit/ed0c684280336f02c8624d6136414fcd641b13c9))

- **deps-dev**: Bump ruff from 0.16.0 to 0.16.1
  ([#115](https://github.com/marcinpsk/netbox-kea/pull/115),
  [`315e001`](https://github.com/marcinpsk/netbox-kea-ng/commit/315e0012da68ff8989e96ee86efbae373631db87))

### Features

- Replace subnet_id with subnet_cidr on reservation add/edit forms
  ([`0e03fb8`](https://github.com/marcinpsk/netbox-kea-ng/commit/0e03fb8f922f9d47afa7eab388d24da7de54268c))


## v1.7.2 (2026-08-07)

### Bug Fixes

- Handle invalid CA paths in status badge ([#117](https://github.com/marcinpsk/netbox-kea/pull/117),
  [`baae8c3`](https://github.com/marcinpsk/netbox-kea-ng/commit/baae8c3b5df2fb812819d07b919a1711dfa88f8d))

### Chores

- **deps**: Bump gitpython in the uv group across 1 directory
  ([#112](https://github.com/marcinpsk/netbox-kea/pull/112),
  [`44a4d59`](https://github.com/marcinpsk/netbox-kea-ng/commit/44a4d591c163f0a25888a514b8af78fe85d9f590))

- **deps**: Bump the github-actions group with 2 updates
  ([#116](https://github.com/marcinpsk/netbox-kea/pull/116),
  [`34eaad2`](https://github.com/marcinpsk/netbox-kea-ng/commit/34eaad2df7205b66df5b6fa0212ddffd1890911a))

- **deps-dev**: Bump types-requests ([#114](https://github.com/marcinpsk/netbox-kea/pull/114),
  [`939ac51`](https://github.com/marcinpsk/netbox-kea-ng/commit/939ac519ee685c061a1fbf45231faceb0d507591))


## v1.7.1 (2026-07-28)

### Bug Fixes

- Render and manage reservations that reserve no address
  ([#111](https://github.com/marcinpsk/netbox-kea/pull/111),
  [`49084ca`](https://github.com/marcinpsk/netbox-kea-ng/commit/49084cabae03bfd456baec6f3b15c65020a98da1))

### Chores

- **deps**: Bump the github-actions group with 2 updates
  ([#103](https://github.com/marcinpsk/netbox-kea/pull/103),
  [`e6d43b1`](https://github.com/marcinpsk/netbox-kea-ng/commit/e6d43b120e00a6420918c9b641f9213428ec8f2c))

- **deps-dev**: Bump mypy from 1.19.1 to 2.3.0
  ([#107](https://github.com/marcinpsk/netbox-kea/pull/107),
  [`adb49ef`](https://github.com/marcinpsk/netbox-kea-ng/commit/adb49ef8784eb4351cb3d1bafb3e77373c667d53))

- **deps-dev**: Bump pre-commit from 4.5.1 to 4.6.1
  ([#105](https://github.com/marcinpsk/netbox-kea/pull/105),
  [`80255e0`](https://github.com/marcinpsk/netbox-kea-ng/commit/80255e0c2ef8cd2190778a6b6c83e2f09af72dd9))

- **deps-dev**: Bump pynetbox from 7.6.1 to 7.8.0
  ([#108](https://github.com/marcinpsk/netbox-kea/pull/108),
  [`9c21e4e`](https://github.com/marcinpsk/netbox-kea-ng/commit/9c21e4e6c6fc334477da78db46664ae8cc722996))

- **deps-dev**: Bump python-semantic-release from 10.5.3 to 10.6.1
  ([#104](https://github.com/marcinpsk/netbox-kea/pull/104),
  [`812b31f`](https://github.com/marcinpsk/netbox-kea-ng/commit/812b31fbe46cd537fedb67cc3e644d34bc68b12a))

- **deps-dev**: Bump ruff from 0.15.2 to 0.16.0
  ([#106](https://github.com/marcinpsk/netbox-kea/pull/106),
  [`c8d8823`](https://github.com/marcinpsk/netbox-kea-ng/commit/c8d88236573265a7a1ce9b803c1984950f0d3c6b))

### Continuous Integration

- Bump the Kea test harness to 3.2.0 ([#100](https://github.com/marcinpsk/netbox-kea/pull/100),
  [`314858e`](https://github.com/marcinpsk/netbox-kea-ng/commit/314858e6538a288189f5deea248eabd58da05532))

### Testing

- **jobs**: Drive the sync-job tests through a real KeaClient
  ([#101](https://github.com/marcinpsk/netbox-kea/pull/101),
  [`1361808`](https://github.com/marcinpsk/netbox-kea-ng/commit/1361808281196d49dc27341ea042a0289abf0dc8))

- **server**: Add NetBox ViewTestCases/APIViewTestCases coverage for Server
  ([#102](https://github.com/marcinpsk/netbox-kea/pull/102),
  [`4d279d0`](https://github.com/marcinpsk/netbox-kea-ng/commit/4d279d0ea277c1fe5e9ca8bdaaf00b90d15d003a))

- **ui**: Make configure_table wait for column moves to land
  ([#109](https://github.com/marcinpsk/netbox-kea/pull/109),
  [`af1b0ec`](https://github.com/marcinpsk/netbox-kea-ng/commit/af1b0ec4128d2d7c4a328a543568e4dd5e7a5fc0))


## v1.7.0 (2026-07-23)

### Chores

- **deps**: Bump gitpython in the uv group across 1 directory
  ([#98](https://github.com/marcinpsk/netbox-kea/pull/98),
  [`13c2164`](https://github.com/marcinpsk/netbox-kea-ng/commit/13c2164bc0220c53f49e8552cfce6795a1b3821e))

### Features

- Omit the Kea 'service' arg on direct-daemon connections
  ([#99](https://github.com/marcinpsk/netbox-kea/pull/99),
  [`b4c15ec`](https://github.com/marcinpsk/netbox-kea-ng/commit/b4c15ec7655aeb62e30d7877c37eebb3437eeef7))

### Testing

- De-mock the view tests (PR A) — real KeaClient + HTTP-boundary stub
  ([#97](https://github.com/marcinpsk/netbox-kea/pull/97),
  [`368adad`](https://github.com/marcinpsk/netbox-kea-ng/commit/368adadbb4458a03ff441629f314ae94c62fd386))


## v1.6.0 (2026-07-22)

### Chores

- Cover .github/CODEOWNERS in REUSE.toml ([#85](https://github.com/marcinpsk/netbox-kea/pull/85),
  [`2413516`](https://github.com/marcinpsk/netbox-kea-ng/commit/2413516f791284005a7cdf527ba83fc251c5c0d1))

- **deps**: Bump requests from 2.33.0 to 2.34.2
  ([#86](https://github.com/marcinpsk/netbox-kea/pull/86),
  [`1958b0d`](https://github.com/marcinpsk/netbox-kea-ng/commit/1958b0da0a2a0354bcb47b52d7896986dbe1d2a2))

- **deps**: Bump the github-actions group with 7 updates
  ([#89](https://github.com/marcinpsk/netbox-kea/pull/89),
  [`cdfb522`](https://github.com/marcinpsk/netbox-kea-ng/commit/cdfb52213043b92ef08865fd900f1466292542db))

- **deps**: Bump the uv group across 1 directory with 2 updates
  ([#93](https://github.com/marcinpsk/netbox-kea/pull/93),
  [`edd89d4`](https://github.com/marcinpsk/netbox-kea-ng/commit/edd89d4f0598eccf83df05bd851dab63570edc1f))

- **deps**: Bump the uv group across 1 directory with 3 updates
  ([#92](https://github.com/marcinpsk/netbox-kea/pull/92),
  [`bfb2e7c`](https://github.com/marcinpsk/netbox-kea-ng/commit/bfb2e7c60d7c434ab584a45bcead208734e1050b))

- **deps-dev**: Bump pytest from 9.0.3 to 9.1.1
  ([#91](https://github.com/marcinpsk/netbox-kea/pull/91),
  [`cbf2c2e`](https://github.com/marcinpsk/netbox-kea-ng/commit/cbf2c2ef0de4a69968fa793633393f14bbda40e7))

- **deps-dev**: Bump pytest-cov from 7.0.0 to 7.1.0
  ([#90](https://github.com/marcinpsk/netbox-kea/pull/90),
  [`ec3e23c`](https://github.com/marcinpsk/netbox-kea-ng/commit/ec3e23c02dcd395bfc33a214e0b78066eb1f85ed))

- **deps-dev**: Bump pytest-playwright from 0.7.2 to 0.8.0
  ([#88](https://github.com/marcinpsk/netbox-kea/pull/88),
  [`f9d3bd4`](https://github.com/marcinpsk/netbox-kea-ng/commit/f9d3bd41118abaad8034e7ceeae1a6e5fed57efd))

- **deps-dev**: Update django-stubs[compatible-mypy] requirement
  ([#87](https://github.com/marcinpsk/netbox-kea/pull/87),
  [`4b11de3`](https://github.com/marcinpsk/netbox-kea-ng/commit/4b11de37a424ef7020f473999d551d63f60d0792))

### Continuous Integration

- Kea 3.0+ support — reframe Control Agent, test against Kea 3.0.3
  ([#95](https://github.com/marcinpsk/netbox-kea/pull/95),
  [`61b05bc`](https://github.com/marcinpsk/netbox-kea-ng/commit/61b05bc6b581dc95eabf6cc951f4664e6a97a6b6))

- Streamline NetBox matrix (floor/ceiling/dev) + pin driver Python
  ([#94](https://github.com/marcinpsk/netbox-kea/pull/94),
  [`575b32d`](https://github.com/marcinpsk/netbox-kea-ng/commit/575b32d1be6af20c5442c74b873b1b8d31a69b58))

### Features

- Add support for DDNS Qualifying Suffix on subnets
  ([#83](https://github.com/marcinpsk/netbox-kea/pull/83),
  [`36cf684`](https://github.com/marcinpsk/netbox-kea-ng/commit/36cf684eb00fe1fa55fa08715953936c048f1049))

### Testing

- Stabilize two flaky Playwright UI tests ([#96](https://github.com/marcinpsk/netbox-kea/pull/96),
  [`bca241c`](https://github.com/marcinpsk/netbox-kea-ng/commit/bca241c8ffe4842e441988731a9af4a3a02e38e9))


## v1.5.2 (2026-07-21)

### Bug Fixes

- Allow auto-id to work when there's empty subnets
  ([#84](https://github.com/marcinpsk/netbox-kea/pull/84),
  [`6884a53`](https://github.com/marcinpsk/netbox-kea-ng/commit/6884a53f1a5f2791938b780e39422ab161d15ad0))

### Chores

- Add CODEOWNERS to auto-request @marcinpsk on PRs
  ([`1f14e9f`](https://github.com/marcinpsk/netbox-kea-ng/commit/1f14e9fdb7dd1f5ecc5ecd683adcef37f4d5e3d4))

### Continuous Integration

- Ruff bandit (S) rules + custom opengrep ruleset (on top of CodeRabbit)
  ([#82](https://github.com/marcinpsk/netbox-kea/pull/82),
  [`1f9d986`](https://github.com/marcinpsk/netbox-kea-ng/commit/1f9d9863930ecc17dead44f04867632369f477e3))


## v1.5.1 (2026-06-22)

### Bug Fixes

- **combined**: Validate Kea response shape before indexing resp[0]
  ([#81](https://github.com/marcinpsk/netbox-kea/pull/81),
  [`ac12a2e`](https://github.com/marcinpsk/netbox-kea-ng/commit/ac12a2e3488c5131092f4aefc4389403effedc05))


## v1.5.0 (2026-06-20)

### Features

- Dhcp plugin import ([#80](https://github.com/marcinpsk/netbox-kea/pull/80),
  [`1e6a8d9`](https://github.com/marcinpsk/netbox-kea-ng/commit/1e6a8d9242e65b985d081242b1a88bc9d2a4782c))


## v1.4.5 (2026-06-18)

### Bug Fixes

- Ip mask / sync guards ([#79](https://github.com/marcinpsk/netbox-kea/pull/79),
  [`52637b0`](https://github.com/marcinpsk/netbox-kea-ng/commit/52637b055e1d0a6a89b9ecae14ad0172063b8df2))


## v1.4.4 (2026-05-30)

### Bug Fixes

- Move ghost-job self-heal out of ready(); migrate deprecated querystring tag
  ([#70](https://github.com/marcinpsk/netbox-kea/pull/70),
  [`9f651f6`](https://github.com/marcinpsk/netbox-kea-ng/commit/9f651f6ca04c3f20913ebe616c1963468be8ab70))

### Chores

- Update envrc example and test infrastructure configuration
  ([#69](https://github.com/marcinpsk/netbox-kea/pull/69),
  [`1a73b87`](https://github.com/marcinpsk/netbox-kea-ng/commit/1a73b87685d795e890cdeb91351e0173ea79c07b))

### Documentation

- Update copilot instructions, CLAUDE.md, README; add .envrc.example; freeze uv.lock
  ([#68](https://github.com/marcinpsk/netbox-kea/pull/68),
  [`f83d9d1`](https://github.com/marcinpsk/netbox-kea-ng/commit/f83d9d1e80b2d38dfefa992d612e3075a4bb8053))


## v1.4.3 (2026-05-14)

### Bug Fixes

- Self-heal ghost scheduled-job DB records on worker startup
  ([#67](https://github.com/marcinpsk/netbox-kea/pull/67),
  [`0457b3b`](https://github.com/marcinpsk/netbox-kea-ng/commit/0457b3b71e12f63a25d2cd6472e73c91fd715f38))


## v1.4.2 (2026-05-13)

### Bug Fixes

- Use condition= instead of deprecated check= in CheckConstraint migration
  ([#66](https://github.com/marcinpsk/netbox-kea/pull/66),
  [`56f74d5`](https://github.com/marcinpsk/netbox-kea-ng/commit/56f74d5ff101d8d89b23ad6fa9b94c47fa36e533))


## v1.4.1 (2026-05-08)

### Bug Fixes

- Sync prefixes ranges ([#63](https://github.com/marcinpsk/netbox-kea/pull/63),
  [`b44c78b`](https://github.com/marcinpsk/netbox-kea-ng/commit/b44c78b21adfebde83437cf44ce83b026e9c5e76))


## v1.4.0 (2026-05-01)

### Features

- Sync Kea subnets to NetBox Prefixes and pools to IPRanges
  ([#62](https://github.com/marcinpsk/netbox-kea/pull/62),
  [`473f15f`](https://github.com/marcinpsk/netbox-kea-ng/commit/473f15f66c5246ddf6ca1575d1612fa20a30adf3))


## v1.3.3 (2026-04-10)

### Bug Fixes

- Remove DB query from AppConfig.ready() ([#60](https://github.com/marcinpsk/netbox-kea/pull/60),
  [`2e3ed06`](https://github.com/marcinpsk/netbox-kea-ng/commit/2e3ed066d5d82183abf71ca83f924a156433af4b))


## v1.3.2 (2026-04-09)

### Bug Fixes

- Sync __version__ in __init__.py on semantic-release version bumps
  ([#58](https://github.com/marcinpsk/netbox-kea/pull/58),
  [`8cf7668`](https://github.com/marcinpsk/netbox-kea-ng/commit/8cf76689a02c318f43363586c776fe1a41ad54a6))


## v1.3.1 (2026-04-09)

### Bug Fixes

- Per protocol credentials ([#59](https://github.com/marcinpsk/netbox-kea/pull/59),
  [`1691321`](https://github.com/marcinpsk/netbox-kea-ng/commit/16913213e2edbefa8d55a35872d278c061090fc2))


## v1.3.0 (2026-04-07)

### Features

- Per protocol credentials ([#57](https://github.com/marcinpsk/netbox-kea/pull/57),
  [`5ba79ec`](https://github.com/marcinpsk/netbox-kea-ng/commit/5ba79ec62798dc33db5a0de6aab3e16107839ebe))


## v1.2.0 (2026-04-05)

### Features

- Rq jobs
  ([`ee51a78`](https://github.com/marcinpsk/netbox-kea-ng/commit/ee51a78ce2300c00398e3dfb26e7988b94a44c52))


## v1.1.1 (2026-03-24)

### Bug Fixes

- Hide server password in change log
  ([`0e0ce2e`](https://github.com/marcinpsk/netbox-kea-ng/commit/0e0ce2e601cecc79762c1dda1afa509fb860347c))


## v1.1.0 (2026-03-23)

### Features

- Add several enhancements ([#1](https://github.com/marcinpsk/netbox-kea/pull/1),
  [`8f7d6a1`](https://github.com/marcinpsk/netbox-kea-ng/commit/8f7d6a154842cb8843816cfb1448ccbe7c997050))


## v1.0.4 (2026-02-10)


## v1.0.3 (2025-09-14)


## v1.0.2 (2025-07-03)


## v1.0.1 (2024-09-10)


## v1.0.0 (2024-05-23)


## v0.2.0 (2023-08-22)


## v0.1.1 (2023-06-21)


## v0.1.0 (2023-05-17)

- Initial Release
