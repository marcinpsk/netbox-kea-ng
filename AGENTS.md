<!--
SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
SPDX-License-Identifier: Apache-2.0
-->

# AGENTS.md — netbox-kea-ng

Guidance for AI coding agents (and humans) working in this repository. This is the
single source of truth for repo conventions; `CLAUDE.md` points here.

A NetBox plugin that integrates [Kea DHCP](https://www.isc.org/kea/) server
management. Published to PyPI as **`netbox-kea-ng`** — a fork of
[netbox-kea](https://github.com/devon-mar/netbox-kea) by Devon Mar. The Django
app/module name remains `netbox_kea` (unchanged from upstream). It exposes a
`Server` model representing a Kea endpoint, with views for live daemon status,
lease search/add/edit/delete, host-reservation CRUD, subnet/pool/shared-network
management, DHCP option editing, and automatic Kea→NetBox IPAM sync via a
background job.

**Kea connection model.** Kea 3.0 deprecated the Control Agent and Kea 3.1.8 removed it: each DHCP daemon
exposes its own HTTP control socket, so the plugin connects **directly** to each
daemon (`has_control_agent=False`, the modern default for Kea 3.0+). A legacy
Control Agent (before Kea 3.1.8, or a per-protocol CA) is still supported via
`has_control_agent=True`. This flag is the single source of truth for request
routing — see "Protocol-aware / direct-daemon client" below.

## Build, Test & Lint

```bash
uv sync                                    # install dev dependencies (activates .venv via .envrc)
uv build                                   # build wheel (required before integration tests)
uv run ruff check .                        # lint
uv run ruff format --check .               # check formatting
uv run ruff format .                       # auto-format
uv run reuse lint                          # SPDX/REUSE compliance
uv run python scripts/docs_media_placeholders.py docs/guide  # empty files for media that is not captured
uv run --group docs zensical build --strict  # documentation site: mkdocs.yml, pages in docs/guide/
uv run --system-certs pre-commit install --install-hooks  # install configured hook types
./scripts/opengrep-scan.sh                 # custom opengrep ruleset gate (pre-commit only)
./scripts/opengrep-test.sh                 # opengrep rule tests
uv run python scripts/opengrep_readme.py   # write the .opengrep/README.md rules table from the ruleset
uv run mypy                                # type check, any error fails (pre-push + CI)
```

### Unit tests (`netbox_kea/tests/`)

`testpaths` in `pyproject.toml` defaults to `netbox_kea/tests`. Unit tests run
against a **real NetBox install and a PostgreSQL test database** — NetBox requires
PostgreSQL (array/JSON fields, etc.); SQLite is not used. They do **not** need the
Kea/integration Docker stack: every Kea HTTP call is stubbed at the transport
boundary (see "Testing philosophy" below).

Use a task-specific PostgreSQL database and a dedicated Redis host. Each xdist
worker gets a private PostgreSQL database and private Redis task and cache
databases. Eight workers is the supported maximum. `-n auto` is capped there by
`pytest_xdist_auto_num_workers` in `netbox_kea/tests/conftest.py`, so it is safe on
any machine. Always use xdist, including for focused tests. A serial run can clear
Redis database 1, which the shared manual verification environment uses as its
default cache.

`TEST_DB_NAME` must start with `test_`; `TEST_REDIS_HOST` names a Redis reachable
from the run. Both are required. The values below are recommended local defaults. CI
sets its own database name for each job. Change them to something only this task holds
when another project shares the host: a shared database is rebuilt by whichever suite
runs `--create-db` next, and a shared Redis is written to by every worker.

```bash
TEST_DB_NAME=test_netbox_kea_local TEST_REDIS_HOST=localhost \
  uv run --system-certs pytest --reuse-db -n auto --maxschedchunk=1
TEST_DB_NAME=test_netbox_kea_local TEST_REDIS_HOST=localhost \
  uv run --system-certs pytest --reuse-db -n auto --maxschedchunk=1 netbox_kea/tests/test_views_leases.py -v
```

`pythonpath` is set to `/opt/netbox/netbox` and
`DJANGO_SETTINGS_MODULE=netbox_kea.tests.isolated_settings`
— unit tests require a NetBox installation at that path (present in the devcontainer).

### Integration tests (`tests/`, Docker required)

```bash
./tests/test_setup.sh   # generates TLS certs, builds a wheel, starts the compose stack
uv run --system-certs pytest -p no:django tests/ --tracing=retain-on-failure -v --cov=netbox_kea --cov-report=xml
```

`test_setup.sh` copies the CA bundle to `tests/docker/host_ca.crt` for the `host_ca` build
secret, because buildx refuses a secret file outside the project. The source defaults to
`/etc/ssl/certs/ca-certificates.crt`. Set `SSL_CERT_FILE` to the local CA bundle on any host
that keeps it elsewhere (for example `/etc/pki/tls/certs/ca-bundle.crt`).

The compose stack runs: NetBox, netbox-worker, postgres, redis, nginx (basic-auth
+ TLS), and **kea-dhcp4 / kea-dhcp6 as direct daemons** (no Control Agent). The
daemons run with `-X` because Kea 3.2.0 refuses to start with an unsecured HTTP
control socket; the sockets are loopback-bound with nginx terminating auth in front.
The suites wipe the leases of these daemons. The `kea_harness_daemons` fixture in `tests/conftest.py` reads each
daemon's configuration first and refuses one whose global `user-context` lacks `"netbox-kea-test-harness": true`
(set in `tests/docker/kea_configs/`). Every fixture that writes to Kea takes its URLs from that fixture.

### Browser tests (`tests/ui/`, Docker required)

Playwright tests are part of the integration suite: one run over `tests/` covers both,
against the same compose stack. `tests/ui/conftest.py` holds the one browser harness
both modules share: login, the Server object, a real `KeaClient` on each daemon's
loopback socket, and HTTP-error tracking. `test_ui.py` covers tables,
search, and permissions; `test_workflows.py` covers navigation, badge enrichment, and
CRUD lifecycles.

They used to live in a top-level `e2e/` directory that no workflow named, so they never
ran anywhere. `test_pytest_configuration.py` now asserts the suite stays inside the path
the integration job executes.

`test_branching_refusal.py` needs the netbox-branching variant of the harness: set
`COMPOSE_FILE=docker-compose.yml:docker-compose.override.yml:docker-compose.branching.yml` before
`test_setup.sh`, with a NetBox 4.7 image. The image installs the pin in `.github/requirements-branching.txt`.
Elsewhere it skips; `NETBOX_KEA_REQUIRE_BRANCHING=1` makes it fail instead.

### Documentation media (`tests/docs_media/`, Docker required)

The site pages show screenshots and short recordings that CI makes from the commit it builds. Git never holds them:
`docs/guide/assets/screenshots/` and `docs/guide/assets/recordings/` are in `.gitignore`, and the pre-commit hook
`no-committed-media` refuses any image or video. The suite runs only when
`--docs-media-dir` names the media root, so the integration run over `tests/` leaves it out. It drives the `tests/ui`
harness and loads one demo data set. `test_screenshots.py` writes each view as `screenshots/<name>-light.png` and
`<name>-dark.png`. `test_recordings.py` records each workflow in the light color mode as `recordings/<name>.mp4`
(H.264) with the poster `<name>.png`, and the Sync clip also as the README GIF. `tests/docs_media/recording.py` draws
the pointer, paces the steps and encodes with the ffmpeg of `imageio-ffmpeg` (dev group). Each recording changes one
lease of subnet 2, which no screenshot shows, and its fixture removes the change. `zensical build --strict` checks
only Markdown images, and the lint job of `ci.yml` gives it empty files from `scripts/docs_media_placeholders.py`.
So `scripts/check_docs_media.py` reads the `<img src>`, `<video src>`, `<video poster>` and `<source src>`
of each built page. It fails on a page that shows a file that the site does not hold, on a captured screenshot or
recording that no page shows or that is empty, and on a README image under the `site_url` that the site does not
hold. Each page builds
to `<page>/index.html`. Zensical rewrites a `<source src>` like a Markdown link, but not a `<video poster>`, so a page
names `<source src="assets/recordings/<name>.mp4">` and `poster="../assets/recordings/<name>.png"`.
`docs/guide/assets/js/autoplay-videos.js` plays each `muted` video while half of it is on the screen, and pauses it
when it goes away. It does nothing when the reader prefers reduced motion.

Start the harness with `docker-compose.docs.yml` on top of the two base files. It runs each Kea daemon on a writable
copy of its configuration, so `config-write` succeeds and the clips show no persistence failure. The suite refuses a
daemon that cannot write its configuration. Set `COMPOSE_FILE` for the setup command only: the other suites keep
the read-only configuration.

```bash
COMPOSE_FILE=docker-compose.yml:docker-compose.override.yml:docker-compose.docs.yml ./tests/test_setup.sh
uv run --system-certs pytest -p no:django tests/docs_media --docs-media-dir docs/guide/assets
uv run --group docs zensical build --strict
uv run python scripts/check_docs_media.py site docs/guide/assets
```

### CI

- **Unit-test job**: pinned to the exact NetBox patch release named by
  `QUERY_COUNT_NETBOX_VERSION` in `netbox_kea/tests/conftest.py`, because
  `netbox_kea/tests/query_counts.json` describes that release only (see "Query-count
  baselines"). Bump the constant, `NETBOX_RELEASE` in the workflow `env`, and the baselines in one
  change.
- **Event-rollback job (NetBox 4.3)**: runs `test_event_scope.py` on the supported floor, where
  `event_scope.atomic()` is always a plain transaction. Keep that module free of netbox-branching fixtures.
- **DHCP plugin job**: runs with the netbox-plugin-dhcp release in `.github/requirements-dhcp.txt`. A test module
  that skips without `netbox_dhcp` must be in its file list (or the branching job's).
  `test_pytest_configuration.py` fails when one is missing.
- **Branching job**: the unit-test NetBox release with the netbox-branching and netbox-plugin-dhcp releases
  in `.github/requirements-branching.txt` and `.github/requirements-dhcp.txt`. Dependabot updates both pins.
  It runs `test_branching.py` with `NETBOX_KEA_REQUIRE_BRANCHING=1`, so the module fails
  instead of skipping when netbox-branching is absent. `netbox_kea/branching.py` is the only
  module that imports `netbox_branching` (ADR 0007; design record #175). It uses only the documented plugin API of
  netbox-branching, and no module, the tests included, reads a private name of another package or patches its code
  (ADR 0017; OpenGrep `kea-foreign-private-import` and `kea-foreign-private-attribute`).
  `test_foreign_private_overrides.py` refuses a netbox_kea class, also a test case, that overrides a private method
  of a base class of another package, such as `_post_clean()` or `_get_base_url()`.
  Every migration sets `fake_on_branch`; guard 4 in `test_branching.py` checks the value.
  `BranchRefusalMiddleware` in `branching.py` refuses every unsafe request to a netbox_kea URL
  callback in a branch, or with an unusable branch selection. Below the middleware, `KeaClient.command()`
  refuses a `write` member of `KeaCommand` with `BranchActive` (`Server.get_client()` binds the client
  to the active branch, also in a worker thread), `pre_save` and `pre_delete` receivers in
  `branching.py` refuse a save or a delete of every netbox_kea row, and `KeaIpamSyncJob` fails before
  any read. Guard 1 in `test_branching.py`
  sends GET, HEAD, OPTIONS, POST, PUT, PATCH and DELETE to every netbox_kea URL in a provisioned
  branch, API action routes included; a new route with a parameter the guard cannot build fails
  by name, so teach `_route_arguments` the object. A route with a `family` parameter is checked
  once for each family.
  DHCP Import Mappings stay in main like every plugin row (ADR 0017). A delete of an imported target (one
  netbox_dhcp model for each kind in `MAPPING_KINDS`, `models.py`) in main deletes its mappings; in a branch it
  leaves them, and the merge deletes them in main. A revert of that merge restores the target without its mapping.
  `RevertedTargetImportTest` in `test_branching.py` pins what the next import does for each kind that
  netbox-plugin-dhcp 0.2.0 holds (it holds no Kea Shared Network). Three locks keep the import apart from other
  writers: the apply lock (`dhcp_plugin.APPLY_LOCK`, one apply at a time), the row lock of each target in
  `observe_mapping`, and the row lock of each stale row before the removal plan (`dhcp_import_stale._locked`). They
  do not cover an operator edit of another field or of a generic relation, such as an Option assignment (ADR 0017).
- **Compatibility matrix**: runs the integration suite (`test_setup.sh`) against
  NetBox v4.3 (floor), v4.7 (ceiling), and the dev snapshot (allowed to fail).
- **Branching browser job**: the integration steps on the netbox-branching variant of the
  harness (a NetBox 4.7 image), running only `tests/ui/test_branching_refusal.py`.
- **Documentation job**: the reusable workflow `docs-build.yml` starts the docs variant of the harness with NetBox 4.7, runs the
  media suite and the media check, and builds the site with `--strict`. `ci.yml` calls it on pull requests to
  `main` and in the scheduled run, and uploads the site as an artifact. `docs.yml` calls it for one release tag and
  deploys the site to GitHub Pages, so the site shows the latest release only. `release.yml` calls `docs.yml` after
  a release, in a separate job, so a failed deployment leaves the PyPI release in place. The deploy job refuses a tag
  that is not the latest GitHub release. To deploy the latest release again, dispatch `docs.yml` from `main` with its tag. The lint job has no screenshots or recordings, so its link check
  excludes them.
- Playwright traces on failure are uploaded as artifacts.

Ruff is configured in `pyproject.toml`: line length 120, max complexity 15,
migrations excluded, E501 ignored (handled by the formatter). Docstrings required
except in tests, migrations, and `__init__.py`.

## Architecture

```text
URL request
  → urls.py             (routes to view classes)
  → views/              (view modules; each Kea client lives in a `with` block or a holder that closes it)
      _base.py          (ConditionalLoginRequiredMixin, the change runners, shared helpers)
      notices.py        (the one notice rule of a read: notice(), load_snapshot(), load_target() and the channels; ADR 0003)
      read_age.py       (the read age line and Refresh control of a cached table; ADR 0009)
      server.py         (Server CRUD, status tab)
      leases.py         (DHCPv4/v6 lease search, add, edit, delete, badge enrichment)
      reservations.py   (DHCPv4/v6 reservation CRUD)
      subnets.py        (subnet/pool management)
      subnet_lists.py   (the Subnet and Shared Network lists of both scopes: fetch in a worker, present in the request)
      shared_networks.py (shared network CRUD)
      options.py        (global and per-subnet DHCP option editing)
      dhcp_control.py   (enable/disable DHCP daemons)
      combined.py       (cross-server dashboard, reservations, subnets; the lease Server chooser)
      server_scope.py   (the Server access gate, Server selection, view permissions, and family availability)
      fan_out.py        (the per-Server read pool of combined Subnets, Shared Networks, Reservations)
      sync_views.py     (per-server IPAM sync UI)
      manual_sync_presenter.py (the one presentation of a Manual Sync outcome: messages, row replies, notes)
      sync_jobs.py      (jobs tab, periodic sync management)
      settings_page.py  (Settings page: one tab per settings singleton; ADR 0010)
  → reservation_edit.py (Reservation add/edit/import, signed form state, Published Name rules and after-apply facts)
  → config_write.py     (Configuration Changes, Reservation writes included: typed outcome, advisory lock, persist step)
  → managed_fields.py   (the fields of the Subnet and Shared Network forms: edit types, shown values, entry writers)
  → change_outcome.py   (ChangeRejected and the Application classifier that every change shares; ADR 0011)
  → read_failure.py     (attempt() and ReadFailure: the one classifier of a failed Kea read; ADR 0015)
  → runtime_change.py   (Runtime Changes: Lease add/edit/delete/wipe, DHCP enable/disable; ADR 0011)
  → after_apply.py      (the journal and signal steps after an applied change, and the Lease after-apply facts)
  → kea.py              (HTTP POST to each daemon's / control socket)
  → display_cache.py    (the display cache: keys, generations, TTLs, admission; ADR 0009)
  → lease_reads.py      (the cached Lease Snapshot reads of the Leases tab and of the Lease badges; ADR 0009)
  → reservation_reads.py (the Reservation reads: the cached page and search batch of the tabs, the export Snapshot,
                        the REST API reads, and the live Edit, Delete and row Sync targets; a failed read raises,
                        and the views run it through load_snapshot() or load_target(); a row Sync target records a
                        failed config-get in its Catalogue and does not raise)
  → lease_reservation_reads.py (Current Lease Presence of Reservation rows and Reservation Match of Lease rows:
                        the cached Kea adapters of the two reservations.py ports, in one worker pool)
  → sync.py             (the aggregate Reservation Synchronization State and DCIM MAC synchronization)
  → ipam_reconciliation.py (IPAM Ownership links, stale cleanup, per-row savepoints; ADR 0006)
  → ipam_ownership.py   (the IPAM Ownership reads of the Lease and Reservation views)
  → ipam_sources.py     (the IPAM Ownership sources and owned object kinds, one row of facts for each, and the canonical object text; ADR 0006)
  → ipam_upgrade_barrier.py (the completion receipts and the upgrade barrier: effective sources, adoption waits,
                        upgrade counts; ADR 0006)
  → manual_sync.py      (Manual Sync of one Lease or Reservation: permission verdict, claim, typed outcome; ADR 0011)
  → ipam_marker.py     (the `[kea-sync: <kind>]` description marker: parse, rewrite, legacy text; ADR 0006)
  → sync_plan.py        (the Sync Plan: the switches and type flags that decide which sources a sync run reads)
  → sync_run_result.py  (the Sync Run Result of each Server in `job.data["summary"]`: writer, reader, jobs of a Server)
  → jobs.py             (KeaIpamSyncJob — periodic background sync)
  → tables.py           (non-model GenericTable renders enriched dicts)
  → template            (django-tables2 + HTMX for pagination)
```

### Core components

- **`Server` model** (`models.py`): stores connection
  config: `ca_url` (default/fallback endpoint), optional per-protocol `dhcp4_url` /
  `dhcp6_url` (dual-URL mode), CA and per-protocol credentials, TLS fields
  (`ssl_verify`, `ca_file_path`, `client_cert_path`, `client_key_path`),
  `has_control_agent`, per-server IPAM sync toggles, `sync_vrf` (`PROTECT` FK to `ipam.VRF`;
  blank = global table), and `persist_config`. `clean()` validates local settings only.
  `server_connection.py` checks each enabled service on UI, REST, CSV and bulk submissions that create a Server,
  and each enabled service whose effective connection changed (`service_connections()`, from `kea_connection()`).
  A change with no effect on an enabled service sends no HTTP.
  `get_client(version=4|6|None)` returns a protocol-aware `KeaClient`.
- **Settings singletons** (`models.py`, ADR 0010): every runtime setting is a field of a `SettingsSingleton`
  row (pk=1). `SyncConfig` holds the sync settings (`interval_minutes`, `sync_enabled`, the type toggles,
  `sync_max_leases_per_server`, `stale_ip_cleanup`); `KeaClientConfig` holds `kea_timeout` and
  `lease_query_max_unpaged_leases`, and `Server.get_client()` reads it on each call. `DhcpIntegrationConfig` holds
  `enabled`, the global switch of the DHCP plugin integration, and `scheduled_import_enabled`.
  `DisplayCacheConfig` holds the TTL of each read kind of the display cache. `dhcp_plugin.integration_refusal(server)` is the one
  rule that combines `is_available()`, `Server.sync_dhcp_plugin_enabled`, an enabled DHCP family and that switch; no other code combines
  them. Guards that keep DHCP plugin references safe from cleanup check `is_available()` only. Defaults live on the
  model fields. Migrations 0018, 0025, 0026 and 0027 create the rows, and 0018 and 0025 copy the values of
  `PLUGINS_CONFIG` once, so `get()` only reads. After that the plugin reads no `PLUGINS_CONFIG` key:
  `NetBoxKeaConfig.ready()` logs a warning for each key of `REMOVED_SETTINGS` that is still set. A TransactionTestCase flush deletes the rows, and a
  `post_migrate` receiver in `netbox_kea/tests/conftest.py` creates each of them again: SyncConfig and
  KeaClientConfig with the migrations' values, every other row with its model defaults. They
  inherit `ChangeLoggingMixin` (not a `NetBoxModel`), so a save in a request writes an ObjectChange;
  `api/serializers.py` has a brief serializer for each because NetBox's change log API serializes each changed
  object. The Settings page (`views/settings_page.py`) has one tab for each row (`SECTIONS`), at
  `settings/<slug>/`: a tab shows with the view permission of its model, a save needs the change permission too, and
  the view calls `snapshot()` before the form changes the row. `settings/` redirects to the first visible tab. A
  section whose `available()` is false (the DHCP Plugin section without `netbox_dhcp`) has no tab, and its URL gives
  404, as does a hidden one; a user who can view no section gets 403. `navigation.py` has one Settings item that needs
  `view_server`, like the other items: NetBox needs every listed permission, so the item cannot follow the tabs. The adoption cleanup locks the `Server`, `SyncConfig` and `DhcpIntegrationConfig` tables to freeze policy.
  A new settings row needs a model, a migration that creates the row, a brief serializer and a `SECTIONS` line. The
  page builds the form from the model fields (`modelform_factory`) and renders them with `inc/settings_fields.html`
  unless the section names its own include; a test fails while a singleton has no section. A section can give a
  one-sentence `description` that the page shows under its heading, for a fact about the whole section. A worker
  thread opens no database connection: `PinnedSettings.read(*models)` reads rows on the request thread, and in each
  `PinnedSettings.context()` (one for each worker task) `SettingsSingleton.get()` returns the pinned row and raises
  `RuntimeError` for a model that is not pinned. `fan_out` pins `KeaClientConfig` and `DisplayCacheConfig`.
- **`KeaClient`** (`kea.py`): wraps a `requests.Session`. All API calls go through
  `.command(command, target, arguments, check)`, the only HTTP send of the plugin, which POSTs
  JSON to the **configured endpoint URL** (`self.url`: the daemon's `/` control socket, or a
  Control Agent URL). `command` is a `KeaCommand` member, never a string (a string is a
  `TypeError`); each member has a `read` or `write` kind. `target` is the `Family` (4 or 6), or
  `None` for the Control Agent itself. A family-specific command comes from a per-family mapping
  in `kea.py`, such as `SUBNET_LIST[family]`; never format a command name. A new member needs an
  entry in the pinned read or write set of `test_kea_command.py`. `write_guard` and `on_write` are
  required keyword arguments: `Server.get_client()` passes the branch binding and the generation rotation
  of the display cache, and unit tests build clients through `kea_stub.kea_client()`, which passes both (its
  `on_write` does nothing). Responses are `list[KeaResponse]`; `check_response()` raises `KeaException`
  if any result code is not in `check`. `command()` passes the TLS settings (`verify`, `cert`) on each request, so the
  `REQUESTS_CA_BUNDLE` environment variable cannot replace a CA file or `ssl_verify=False`. A TLS file
  that requests cannot find raises `KeaTLSFileError`, a `requests.RequestException`, so each
  handler of request errors also handles it. Basic Auth credentials that are not Latin-1 text raise
  `KeaRequestEncodingError`, also a `requests.RequestException`, when `command()` prepares the request before the
  send. In both cases nothing was sent, and `change_outcome` rejects a change as `invalid-client-configuration`.
  requests can also fail to encode credentials after the send: it prepares the next request of a redirect reply
  (from `.netrc`) also when it does not follow it. That failure is a plain `RequestException`, so a change is
  `unknown`. A client is not thread-safe, so each worker
  thread builds its own.
  **`send_service`**: `command()` sends the target as the `service`
  argument only when the server is fronted by a Control Agent
  (`send_service = has_control_agent`); a direct daemon drops it, because Kea 3.2.0+
  rejects a `service` that does not match the daemon the request lands on.
- **Display cache** (`display_cache.py`, ADR 0009): the only module that touches the Django cache. The OpenGrep
  rule `kea-cache-outside-display-cache` refuses `django.core.cache` and the private names of the module in other
  modules. `cached(server, family, kind, read, query=, refresh=)` serves the `display()` reads of
  `server_configuration` (kind `configuration`) and `subnet_catalogue` (kind `catalogue`), each Reservation page
  of the Server tab and the combined page (kind `reservations`, in `reservation_reads.cached_page()`), each Lease
  Snapshot of the Leases tab and of the Lease badges of Reservation rows (kind `leases`, in
  `lease_reads.cached_read()`), each Reservation lookup of a Lease row (kind `reservation_lookups`, in
  `lease_reservation_reads._KeaReservationLookup`), Subnet utilization (kind `utilization`, in
  `views/subnet_lists.fetch_subnets()`) and the `status-get` and `version-get` reads of the Overview and the combined
  status badge (kind `status`, in `views/_base.daemon_status()` and `daemon_version()`). It stores only a value whose
  `settled` property is true (the `Cacheable` protocol). A failed read raises, so it is never stored. A Reservation
  entry (`reservation_reads.ReservationPage`) holds the page Snapshot and the Subnet Catalogue it was parsed against,
  so a hit sends no Catalogue read; it is settled only when both are. A Reservation walk that an error stopped
  (`page-fetch-failed`, `pagination-stalled`) is not settled; a walk stopped at its limit is. A Lease entry
  (`LeaseRead`) holds the Snapshot, or the Catalogue that could not resolve a Subnet search; the view shows its
  Notice. A Subnet search resolves its CIDR inside the cached read through a live Catalogue read, keyed by the
  unresolved search, so a hit sends no Kea command; a result of a Catalogue that did not settle is not stored. A Lease
  search key holds the Attribute, the value and the state; a read of every Lease also holds the cursor and the page
  size. `LeaseSnapshot.settled` is always true: a failed Lease read raises, and each diagnostic excludes one record.
  A Lease badge of a Reservation row is an ordinary Lease search, so it shares the entry of the same Leases tab
  search. A lookup that finds no Reservation is stored. `_KINDS` names the TTL field of `DisplayCacheConfig` and the
  generations of each kind; a TTL of 0 sends every read to Kea. A key holds the Server, the family, the kind,
  `netbox_kea.__version__` (an upgrade makes entries of the old class shapes unreachable), its generations, a keyed
  digest of `Server.kea_connection()`, `last_updated` of the settings row (a settings save makes every entry
  unreachable), and a digest of the query parts. The configuration kinds hold the configuration generation;
  `reservations`, `leases`, `reservation_lookups` and `utilization` also hold the records generation, because a write
  changes them. `status` holds no generation, because a daemon changes its status without a plugin write; it alone
  takes the family `None` of the Control Agent. `refresh=True` removes the entry and reads live, so a refresh that
  fails or is not settled leaves no entry; a Reservation Refresh also reads the Catalogue live
  (`subnet_catalogue.display(refresh=True)`), and so does a Leases Refresh, before its search form. The Refresh control
  (`views/read_age.py`, `inc/read_age.html`) sends an htmx GET of the same URL with the `X-Kea-Refresh` header and
  swaps the Reservation section (`#kea-reservations`), which holds the warnings, the search card and the table, or the
  Lease section (`#lease-search`). An error of a Refresh shows inside the section: the Leases view passes the section
  id to `exception_htmx.html`. The page shows "Read N s ago" from `read_started` of the Snapshot (the oldest one on a
  combined page). A badge entry holds its read time, and the badge passes the read time of its table to the `fresh`
  predicate of `cached()`: an entry read before the table is read again. So a badge is never older than its table, and
  a Refresh, which reads the table live, also reads the badges of the shown rows live. No refresh flag reaches a badge. Utilization and status have no read age and no Refresh. The
  badge lookups run in worker threads that pin `DisplayCacheConfig` and `KeaClientConfig`, and a failed badge lookup
  is a typed Unknown, keyed by the kind of its `ReadFailure` (`lease_reservation_reads`).
  Each cached Lease, utilization and status read builds its client on a miss only and closes it
  (`views/_base.LazyClient`; the badge pool of Reservation and Lease rows builds one per worker thread, in
  `lease_reservation_reads.WorkerClients`); a close that fails is logged. Exports
  (`ReservationQuery(full=True)`, the Lease `get_export` through `read_leases()` and `get_export_all`, the utilization
  of a Subnet export), the API, `ipam_reconciliation`, the edit and delete target loads, `_checked_lease`, the read
  back of a created Lease and the `version-get` connectivity check of `server_connection` read live. `KeaClient.command()` calls
  `on_write(family, configuration=False)` before and after each write command, also when the send fails, and
  `_config_mutation_command` calls `on_write(family, configuration=True)` around a live configuration mutation,
  a Reservation write included.
  `Server.get_client()` binds it to `rotate_after_write`, which rotates the records generation (both families for
  `None`) and, for a configuration change, the configuration generation. `MutationScope` calls
  `rotate_configuration`. A rotation failure is logged, and the write continues. The callers validate the family;
  the module takes a `Family`, or `None` for the Control Agent in `cached()`. Authority reads (`for_verification`, `for_synchronization`, `for_import`,
  `read_identity`, `read_verified`, mutation scopes) never read or fill the cache. Of these, only a mutation scope rotates a
  generation, so a read-only path never enters one (OpenGrep `kea-catalogue-mutation-outside-config-write`). `fan_out` pins the settings row for its workers
  (see "Settings singletons"). The test fixture `_plugin_cache_hygiene` clears `display_cache.KEY_PREFIX`
  around each test.
- **`sync.py`**: builds the aggregate Reservation Synchronization State and synchronizes DCIM MAC addresses.
  IPAM ownership reads belong to `ipam_ownership.py`; creation, status changes and cleanup to `ipam_reconciliation.py`.
- **`ipam_reconciliation.py`**: `reconcile(server, family, phases) -> SyncReport` (ADR 0006). The job's
  lease, Reservation, Subnet and Pool phases run through it: it links each reported IPAM object in `Server.sync_vrf` under
  an advisory lock on the identity and a row lock, the status comes from the live links, and a complete
  phase removes its own stale links. The last link of a Server to an IP address needs a complete lease phase and a complete
  Reservation phase, unless that Server disables Reservation sync. The last link of an IP address follows `stale_ip_cleanup`. A complete Subnet or Pool phase
  drops its own stale links; `Server.sync_deprecate_prefixes_and_ranges` opts in to deprecation, never deletion.
  One claim procedure (`_claim`) and one stale-link procedure (`_remove_stale_link`) serve every kind; a small adapter
  per kind (`_AddressKind`, `_PrefixKind`, `_RangeKind`) holds only its own steps. Add a rule to the shared procedure,
  not to an adapter, unless it belongs to one kind.
  `read_catalogue` pairs the shared snapshot with a cutoff taken before its request. Per-row actions use
  `claim`, which never cleans up. A Lease whose Subnet ID the complete Subnet Catalogue does not hold raises
  `LeaseSubnetAbsent` (not a `ValueError`; a `ValueError` from `claim` is a caller bug), and the job counts it as a
  failed row. Adoption preserves legacy object identities and marks their links.
  Complete whole-workflow job and DHCP import receipts (`ipam_upgrade_barrier.py`) protect each adopted object's last
  link until all relevant enabled owners have observed their sources. `Server.ipam_first_complete_at` records the
  initial completion time. Internal scoped receipts protect newly enabled sources after that time.
  Read design record #172 when changing adoption, completion receipts or upgrade cleanup.
  The job reads one `LeaseObservation` per family for its address `LeasePhase` and its DHCPv6 `LeasePrefixPhase`
  (source `lease-prefix`, enabled by the lease and the Prefix flags together). Both own objects only through Current Leases.
  A lease link records its `allocation_kind`; an unclassified DHCPv6 lease link is never cleaned up (ADR 0006).
- **`jobs.py`**: `KeaIpamSyncJob` (`@system_job`). First, with `DhcpIntegrationConfig.scheduled_import_enabled` on,
  a separate pass calls `run_dhcp_plugin_import(server, DhcpImportTrigger.SCHEDULED)` for each Server that
  `integration_refusal` accepts. Then it iterates all `Server` objects, runs subnet/lease/reservation/prefix/range
  sync phases, and writes a per-server summary to the job log. The import goes first because the IPAM stale cleanup
  keeps an object that a DHCP plugin row references; a removed row lets the cleanup deprecate or remove it (#153).
  The cost: the import attaches the IP that the lease phase creates for a Global Reservation one run later.
  A Run Now of one Server (`server_pk`) skips the import pass. A Server fails when a family has a `READ_FAILED` or
  `WRITE_FAILED` entry of any kind or IPAM ownership errors (`_failed_facts`; `ImportSummary.errors` counts less),
  or when the import raises. A failed Server fails the job and the pass continues. Only `ImportRunning` (another run
  holds the import lock) skips a Server. An `EventDispatchError` of either pass stops the job.
- **DHCP Import** (`integrations/`): `dhcp_import.run_dhcp_plugin_import(server, trigger)` reads Kea for every
  enabled family, plans each family (`dhcp_import_plan.py`) and applies each plan (`dhcp_plugin.apply_plan`). Each
  DHCP Server, Shared Network, Subnet, Pool, delegated-prefix Pool, Reservation, client class, custom Option
  Definition and DHCP Option that the apply writes has a DHCP Import Mapping (`KeaDhcpLink`: a kind of `MAPPING_KINDS` and the source columns of `dhcp_import_plan.MappingSource`). Each planned object carries one key (`ServerKey`, `SubnetKey`, `NamedKey`, `PoolKey`, `PDPoolKey`, the two Reservation keys, `OptionDefinitionKey`, `OptionKey`), which gives its `source` and its `path(family)`; its `from_source(source, family)` decodes a stored source, and `MappingSource.path` decodes through `KEY_KINDS`. Only these key classes parse an identity. A Pool whose range is not valid has an `InvalidPoolKey`: a path and no source. The source of a DHCP Option is an `OptionKey`: the source of its parent plus its ADR 0014 identity. `planned_options` keys the options of a planned object for both the plan and the apply. `PlannedOptions.paths` names each of them, by its key when it has one, also in a removal (OpenGrep `kea-option-path-outside-planned-options`). `KindObservation.gap` judges a stale Option by the gaps of its parent's kind: the observation of that kind, and the `option-data` entries of that kind that the parse dropped (`DroppedEntry.parent`). `KeaDhcpLink.options_mapped` records on the mapping of a parent that its Options are mapped; until then, its Options adopt unmapped rows. It only goes from False to True while the mapping keeps its target (`observe_mapping` resets it on a relink), and a new mapping starts with False, also the new mapping of an object that a branch revert restored. `mapped_target` and `observe_mapping` in `dhcp_import_mappings.py` read and
  write it through that source; an unmapped row that matches by structure is adopted once. Every imported row but the
  DHCPServer is written by `dhcp_import_write.write_row` with a `RowAdapter` of its kind (in the module of its kind):
  one atomic block finds or adopts the row, writes it and observes its mapping, a `ValidationError` gives the plugin's
  messages, and an object that is not written skips its planned subtree. `adopt_options` maps the adopted Options of
  one parent before any Option write. The OpenGrep rule `kea-dhcp-row-write-outside-protocol` refuses
  `observe_mapping()` and the `EventDispatchError` / `ManagedFieldsMismatch` re-raise pair elsewhere in
  `integrations/`, except `upsert_dhcp_server` and `apply_global_settings`. Each Kea
  fact of a run is an `ImportEntry` (`dhcp_import_report.py`): a kind, a Kea path from `kea_paths.py`, an outcome and,
  for a fact that was not written, a reason from a closed set. The reason gives the outcome (`REASON_OUTCOME`).
  `ImportSummary` counts only its entries, and an unchanged row has no entry. `store_run` stores a `DhcpImportRun`
  with its `DhcpImportEntry` rows, keeps the `RETAINED_RUNS` latest runs of the Server, and logs a database failure
  instead of raising it. The rows are main-only (ADR 0007) and not change-logged.
  The apply step has one module for each concept in `integrations/`; a concept module never imports `dhcp_plugin.py`:
  - **`dhcp_plugin.py`**: the integration rule, the permissions, `import_server_config`, `apply_plan` and
    `is_referenced` (whether a DHCP plugin row references one owned object; the stale cleanup reads it under the row lock).
  - **`dhcp_import_mappings.py`**: the Mapping store, the only `KeaDhcpLink` query of the import (OpenGrep
    `kea-dhcp-mapping-query-outside-store`); `mapping_identity` is in `models.py`.
  - **`dhcp_import_summary.py`**: `ImportSummary`, the entries, ownership outcomes and warnings of one run.
  - **`dhcp_import_values.py`**: the declared, gated, user-context and server-id values of a row (`Source`).
  - **`dhcp_import_options.py`**: custom Option Definitions and DHCP Options (`upsert_options`, `option_values`).
  - **`dhcp_import_server.py`**: the DHCPServer of a family, its global settings and interfaces (`upsert_dhcp_server`).
  - **`dhcp_import_networks.py`**: client classes, Shared Networks, Subnets (`settle_subnet_ids`), Pools and PD Pools.
  - **`dhcp_import_reservations.py`**: Reservations and their delegated Prefixes (`import_reservation_snapshot`).
  - **`dhcp_import_stale.py`**: the Stale judgment and removal (`stale_judgment`, `remove_stale_objects`).
- **Before you change the DHCP Import**, read ADR 0013, the capability probe reference (`CHECKS` in
  `integrations/dhcp_plugin_capabilities.py`, one check for each #88 gap, and #88 itself) and the parity ledger below.
  The user guide page `docs/guide/dhcp-import.md` lists each capability and reason code, and
  `test_dhcp_import_fields.py` compares both tables with `CAPABILITY_LABELS`, `REASON_LABELS` and `REASON_OUTCOME`.
- **Parity ledger** (`integrations/dhcp_import_ledger.py`, ADR 0013): every key that Kea accepts on an object the
  DHCP Import can meet is listed once, as mapped (with the DHCP Plugin Capability its write needs), not imported
  (with a reason) or deprecated (with the key Kea returns instead). The parse gives each not-imported key of every
  Kea object an entry of the run (`_ParseLog.leave_out` in `mappers/kea_to_dhcp.py`).
  `MERGED_KEYS` lists the keys Kea merges into `config-get` from the parent object, and `KEA_DEFAULTS` the values
  Kea returns when no level declares a key. `test_dhcp_import_ledger.py` compares them with the recordings, and in
  the DHCP plugin job with the import's field maps and the plugin models. `CoverageImportTest` in
  `test_dhcp_import.py` runs the coverage configuration through `run_dhcp_plugin_import` and compares the stored
  unsupported and not-imported entries with the ledger and the probe.
  When a change maps a key, change its entry in the same change.
  - **After a Kea upgrade:** set the new `KEA_VERSION`, run `scripts/record_kea_config_get.py`, and list each key the
    ledger test reports as missing. Remove each key that Kea no longer has. When Kea deprecates a key, set it on its
    object in `kea-dhcp{4,6}.conf`, record again, and list it as deprecated. When a merged-key or Kea-default
    assertion fails, update `MERGED_KEYS` or `KEA_DEFAULTS` (the Declared Value inference reads both).
  - **After a netbox-plugin-dhcp upgrade:** run the DHCP plugin job. A "no plugin home" key whose name is now a plugin
    field fails; map it. A mapped target that the plugin removed fails. When the upgrade ships
    a #88 change, check that the capability check matches the shipped shape, as #88 says. The entries that name the
    capability stay: the capability probe (#106) finds it present at run time.
- **Sync interval**: `SyncConfig.interval_minutes` is the only runtime source.
  `KeaIpamSyncJob.enqueue_once()` (rqworker startup) and each periodic `run()` read it.
  Ghost-job healing also runs inside `enqueue_once()`, not `ready()`.
- **REST API** (`api/`): `NetBoxModelViewSet` + `NetBoxModelSerializer` — only the
  `Server` model is exposed. All password fields are write-only.
- **GraphQL** (`graphql.py`): a strawberry-django `ServerType` + `Query`
  (`server` / `server_list` fields), auto-discovered by NetBox. Note the **legacy
  single-module layout** (`graphql.py`, not a `graphql/` package with `types.py`),
  so NetBox's standard `APIViewTestCases.GraphQLTestCase` cannot resolve
  `netbox_kea.graphql.types.ServerType`; the Server API tests compose the REST CRUD
  mixins and leave GraphQL out until the schema moves to the package layout.

### Exception hierarchy

```text
Exception
 ├── KeaException                  # base: any non-ok result from Kea
 ├── MalformedKeaReply             # malformed.py: Kea answered, but NetBox cannot use the reply
 │    ├── MalformedReply           # kea.py: the reply envelope, or a plain malformed fact of a reply
 │    ├── MalformedConfiguration   # kea.py: a config-get shape that NetBox cannot edit safely
 │    ├── MalformedLeaseResponse   # leases.py: a Lease reply envelope or page cursor
 │    └── MalformedReservation     # reservations.py: a raw Reservation record
 ├── KeaClientSettingsError        # kea.py: KeaClient() and Server.get_client() refuse the client settings
 └── ChangeRejected                # change_outcome: the change is not live, with a reason
```

**`read_failure.attempt()` classifies every failed Kea read** (ADR 0015). `attempt(label, read)` returns the value of
the read, or a `ReadFailure` with a kind: `unsupported` (result 2), `refused` (another failure result), `unreachable`
(a `requests.RequestException`, `KeaTLSFileError` and `KeaRequestEncodingError` included), `malformed`
(`MalformedKeaReply`) or `misconfigured` (`KeaClientSettingsError`). `ReadFailure.reply` holds
`kea_error_message()` for `unsupported` and `refused`. `attempt()` writes the one log line: INFO for `unsupported`,
WARNING without a traceback for `misconfigured`, WARNING with a traceback for the others. A caller maps the kind to its
presentation and catches and logs nothing for these failures. A refused Lease query (`LeaseQueryGuardError`), a
`ValueError` and every other exception raise: a bare `ValueError` is a caller bug. The OpenGrep rule
`kea-view-read-ladder` refuses a handler of `KeaException`, `requests.RequestException`, `MalformedKeaReply` or
`KeaClientSettingsError` anywhere in `netbox_kea/` except `read_failure.py`, `kea.py` and the tests. Only the write
classification is exempt by name: `change_outcome.mutate` and `config_write._test_before`.

**`views/notices.py` owns every Snapshot notice and every notice of a failed Kea read** (ADR 0003, Presentation).
- A view passes a Catalogue or Server Configuration Snapshot to `notice()`. It runs a Reservation or Lease read
  through `load_snapshot()`.
- An exact load of one Lease or one Reservation (an edit, a delete, a row Sync) goes through `load_target()`, with
  the kind `lease_target` or `reservation_target`.
- When a load needs facts that a Catalogue or Server Configuration Snapshot cannot give, the view shows
  `failed_load(snapshot)`: the error Notice of that Snapshot. For example, a Reservation load whose `subnet{v}-list`
  read failed shows the Catalogue Notice, not a Reservation headline.
- Both loaders run the read through `read_failure.attempt()`, and `_failure_notice()` maps each `ReadFailure` to an
  unavailable Notice. A `LeaseLookupFailed` result of `load_target()` is a malformed reply too.
- A Kea refusal adds `ReadFailure.reply` (`kea_error_message()`) as a line under the headline (`Notice.reply`). So
  every channel shows Kea's answer.
- The channels are `show_notices()`, a template (`inc/notice_alert.html`), `ServerNotices` on a combined page, and
  `Notice.text` in a row badge or a plain-text reply. A view never chooses the level. It never writes its own
  read-failure text. All headlines live in `HEADLINES`.
- When the `host_cmds` hook is missing, the Reservations tab shows its hook panel. It shows no Notice and no
  mutation warning for the same cause, so the guidance shows once.
- A refused Lease query (`LeaseQueryGuardError`) and a `ValueError` still raise. A site catches only a `ValueError`
  that it can raise (a bad selection) and shows an accurate message for it. A view that builds a client itself uses
  `client_or_refusal()` in `views/_base.py`, and `client_settings_refusal()` checks the client settings before a
  change. Both give the message that names the client settings. A combined page adds these errors to the
  `ServerNotices` lists itself.
- Three OpenGrep rules (`kea-snapshot-notice-outside-notice-module`, `kea-snapshot-read-without-notice`,
  `kea-view-read-ladder`) and `test_snapshot_notice_sweep.py` guard the rule. The reads that degrade silently
  (utilization, status, the read back of a created Lease, a later page of a Reservation search) run through
  `attempt()` too.
- A new Server page that reads no Snapshot needs an entry with a reason in the sweep's exempt list.

**`config_write` owns every Configuration Change** (ADR 0005). An
operation returns a `ConfigChangeOutcome` (`applied`/`unknown` and
`persisted`/`failed`/`not-requested`) or raises `ChangeRejected` with a reason.
A view runs it through `run_change` in `views/_base.py`, which owns the
messages, and catches nothing itself. Shared Network add, edit and delete, Subnet add, edit and
delete, Pool add and delete, Subnet and server DHCP Options, and Option Definition add and
delete use it. An OpenGrep rule refuses an `except` of `ChangeRejected` in `views/`
outside `run_change`, `run_change_loop` and `run_prepare`. A second rule keeps those functions in `views/_base.py`, and a third
refuses a broad `except` around a direct `config_write` or `runtime_change` call in a view. Only `config_write` operations take the per-daemon advisory
lock. A Subnet, Pool
or Subnet DHCP Options operation takes the Subnet ID and the CIDR that the page showed, and
sends nothing unless its `MutationScope` returns a Verified Subnet with both.
Each of these operations has a prepare read next to it (`prepare_edit_subnet`, `prepare_delete_subnet`,
`prepare_add_pool`, `prepare_delete_pool`, `prepare_subnet_options`). It reads Kea live through `read_verified()`,
rotates nothing, and runs the guard of the write (`_subnet_as_seen`). The options read also runs the candidate checks
of `set_subnet_options` (`CandidateConfiguration.subnet_options`) and sends no `config-test` or `config-set`. The GET of the page runs it through
`run_prepare`, and a refusal sends the operator back to the Subnets list with the reason that the write gives. The
form hints (the Shared Network choices, the inherited options, the displayed Pools of the overlap check) stay display
data. `test_subnet_change_pages.py` keeps each page and its write together.

Reservation add, edit and delete are Configuration Changes too (ADR 0012): `add_reservation`, `edit_reservation`
and `delete_reservation` hold the lock from the `MutationScope` read to the end of the persist step and return a
`ReservationChangeOutcome` (the previous and intended Reservation, the verification state and the Catalogue of the
scope read, which `claim()` takes). The add and edit views call `reservation_edit`, which owns the form state,
token checks, Published Name rules and typed builders. It checks the token before any Kea read; `config_write`
checks the non-option managed-fact fingerprint under the lock. The signed token carries the complete shown option
snapshot. Reservation option edits use the shared identity and merge in `dhcp_options`, with the Option Definitions
from the same live Catalogue read (ADR 0014). The builders use the live facts and Catalogue that `config_write`
supplies. A Reservation conflict becomes a form error. An unknown suffix becomes a hostname error.
A `ValueError` becomes a page error. The view presents the pool-overlap warning facts.
After an applied outcome, `reservation_edit.after_apply` returns the journal, signal and Manual Sync facts, through
the shared steps of `after_apply.py`.
The views present those facts separately from the Kea change result.
A Subnet or a Reservation that is gone, a changed fingerprint and result 3 on `reservation-del` are
`target-changed`; result 2 is a rejection; any other failure result, result 5, a forward failure or a lost reply is
`unknown`, with no read after it. The persist step runs after `applied` and `unknown`, and the verification read only
after `applied`. `KeaClient` keeps the single commands (`reservation_add`, `reservation_update`, `reservation_del`,
sent through `_config_mutation_command`, so a display read during the write is not kept), the reads and the raw
record handling (`FreshReservation.updated` keeps each Kea field that NetBox does not manage: since #102 only
`user-context`). The typed Reservation carries client classes, the DHCPv4 boot fields, the DHCPv6 excluded prefixes
(`ExcludedPrefix` pairs each with its delegated prefix; the serializer builds Kea's positional list) and the read-only
`user_context`. The managed-fact fingerprint covers every field except the options and `user_context`.
`reservation_edit.excluded_prefix_pairs` pairs the excluded prefixes of the form under the lock: a live pair stays
while its delegated prefix stays, and another excluded prefix pairs with the one delegated prefix that holds it. A
Transfer Document import does not send `user_context`. The OpenGrep rule
`kea-reservation-write-outside-config-write` refuses a call to these write primitives outside `config_write`. The
bulk Reservation import calls `reservation_edit.save_import` for each entry through
`run_change_loop(..., stop_on_rejection=True)`, so an unknown or a rejected entry stops it. The import checks the
optional IPAM claim permission once before its first write. It calls `after_apply` after each change returns,
outside the change callback. The shared import report (`_import_report` in `views/sync_views.py`,
`inc/import_report.html`) keeps claim failures with their entry, and later entries continue. Pool overlap facts
produce one capped warning by Reservation Identity. Transfer document hostnames are stored values and stay unchanged.

**`runtime_change` owns every Runtime Change** (ADR 0011): Lease add, edit, delete and wipe, and DHCP enable and
disable. An operation returns a `RuntimeChangeOutcome` (`applied`/`unknown` and diagnostics) or raises
`ChangeRejected`. Both modules classify through `change_outcome` (`before_change`, `mutate`, `never_sent`): a failed
read before the write, a connect-phase failure, an invalid URL or an HTTP 401 answer is `not-sent`; a lost or
malformed reply, any other HTTP error, every TLS failure (its diagnostic names the TLS connection), a redirect, a
Control Agent forward failure or result 5 is `unknown`. Result 2 in a well-formed reply is a rejection for every command. Any other failure result on a Lease
write or a wipe is `unknown`, and on `dhcp-enable` or `dhcp-disable` a rejection; no operation reads Kea after the
send. A fresh read that does not match the shown Lease,
a Lease that is gone before the send, result 3 on `lease{v}-del` and result 4 on `lease{v}-update` are
`target-changed`. A view runs one change through `run_change` and a loop of changes (multi-Lease delete, Lease CSV
import) through `run_change_loop`, which stops at the first `unknown` row. The journal entry, the signals and the
IPAM synchronization run only after `applied`, outside the call that classifies the change; a failure there shows a
separate error. `after_apply.py` holds the shared steps: `write_journal` writes the journal entry in an
`event_scope.atomic()` unit, `send_signal` sends a robust signal and reads the receiver errors, and each returns a
`SideEffectStatus` (`events-failed` when the entry or a receiver committed but its events did not dispatch).
`lease_after_apply()` returns `LeaseAfterApplyFacts` for a Lease add (with its Manual Sync outcome) and a multi-Lease
delete, and `show_lease_side_effects` in `views/leases.py` presents them. The bulk Lease import sends `lease_added`
from the `after_applied` hook of `run_change_loop` (`LeaseImportAfterApply`) and writes one journal entry for the
batch. The OpenGrep rule
`kea-runtime-write-outside-runtime-change` refuses a call to a `KeaClient` runtime write primitive outside
`runtime_change`.

Subnet add is the first multi-step change: `add_subnet` adds the Subnet and then assigns it to
a Shared Network. When the assignment does not apply, it deletes the Subnet again, but only
while a fresh `subnet{v}-list` read shows the Subnet with the sent ID and CIDR and no Shared Network. The
persist step runs once, at the end. In tests, `SubnetDaemon` in `kea_stub.py` holds Subnets
and Shared Networks, so a test can script a Kea failure or a change by another writer.

Subnet edit (`edit_subnet`) removes the Subnet from its Shared Network, adds it to the new one,
and then updates the fields, because Kea refuses to add a Subnet that is already in a Shared
Network. It also takes the Shared Network that the page showed, and sends nothing while the
scope shows another one; the page does not open when it cannot confirm the membership, or when its display
configuration cannot list the Shared Networks (`forms.NETWORKS_NOT_LOADED`, also the refusal of a save without the
list). Without the list the selector is not disabled: it offers only the choice that the form holds, so a save posts
it. When a step
does not apply, the operation undoes the applied membership steps, newest first, each only while
a fresh `subnet{v}-list` read shows the membership that the step set. The field update is the last step, so a
rollback never undoes it. Both operations run their steps through `_run_steps` in `config_write`.

A check after a step reads only what it compares, while the operation holds the lock: identity and
membership come from one `subnet{v}-list` read (`subnet_catalogue.read_identity`), not from a full scope with
`config-get`. A Pool check still reads a fresh scope. The target Shared Network of a move or an assignment comes
from the `ServerConfigurationSnapshot` that the operation's own scope read (`MutationScope.has_shared_network`).
When that read cannot show the Shared Network, the operation sends `network{v}-get` as before.

Subnet edit and Shared Network edit also take the values that the page showed (`shown`, the type of the edit),
and send nothing while a live value differs. `managed_fields.py` holds the edit types and both directions of these
fields. Its reader maps the parsed facts of `server_configuration` to the shown values, for the GET and for the check
under the lock (`shown_subnet`, `shown_shared_network`). Its writers (`write_subnet`, `write_shared_network`) change
on the raw Kea entry only the fields whose edited value differs from the shown value. The check proves that the shown
values are live, so a field that the operator did not change keeps its exact live text. A kept Pool of a changed Pool
list keeps its live entry. The Subnet add writes a new entry through `write_subnet`, with nothing shown
(`new_subnet`).
`_ShownValuesForm` builds each hidden `shown_` field as a copy of its visible field, so a value that Kea writes in
another text form is not a change.

A read-modify-write operation holds the lock from its `config-get` to the end of the
persist step. `KeaClient` sends each command (`config_candidate`, `config_test`,
`config_set`); `CandidateConfiguration` in `kea.py` edits the raw configuration in place,
because the wire-discipline gate keeps wire literals out of `config_write`. An edit
raises `MalformedConfiguration` for a configuration that it cannot edit safely, and
`config_write` catches only that type, so a bug still fails loudly. Any failure result on
`config-set` is `unknown`, because Kea commits the configuration before the hook
initialization can fail.
A stale or renamed DHCP Option row (`DHCPOptionConflict`, `DHCPOptionNameChange`) is not
a Configuration Change result: it leaves the operation before any command that changes
the configuration, and the options views show it as a form error.

## Security & Code Quality Rules

Several of these are machine-enforced by the custom opengrep ruleset in
`.opengrep/kea-rules.yaml` (see `.opengrep/README.md`). The pre-commit hook runs
these rules locally. Keep OpenGrep out of CI so CodeRabbit can run its own analysis.
When a rule below has a matching opengrep rule, a violation fails the local hook.

- **Never leak exception details to HTTP responses.** Use `logger.exception()`
  server-side and return a generic message like `"An internal error occurred"`.
  Raw `str(exc)` can expose internal URLs, TLS details, or Kea config.
- **Always pass `version=` to `server.get_client()`** when the DHCP version is known
  (`server.get_client(version=self.dhcp_version)`). Omitting it falls back to
  `ca_url` even when a protocol-specific URL is configured.
- **Build a client where a failure is handled** — client creation raises `KeaClientSettingsError` on bad
  settings and sends no request. Build it inside the read that `attempt()` runs (kind `misconfigured`), or in a view
  through `client_or_refusal()` in `views/_base.py`, which names the client settings and never reports a
  connection failure. Never build it at module/class level.
- **A Kea client lives for one operation.** Build it as the item of a `with`, or through a holder that closes it
  (`build_client()` in a `with`, `LazyClient`, `WorkerClients`, `client_or_refusal()`, `_catalogue_client()`).
  A failed close is logged (`KeaClient.__exit__`). OpenGrep `kea-client-outside-with` refuses any other call.
- **Validate Kea response shape before indexing.** After `client.command()`, check
  `resp` is a non-empty list and `resp[0]` is a dict before reading
  `resp[0]["arguments"]`; check nested keys (`"leases"`, `"subnet4"`, …) are lists
  before indexing. A malformed payload raises `MalformedReply` (or another `MalformedKeaReply`), never a plain
  `RuntimeError` or `ValueError`, so `attempt()` classifies it as `malformed`.
- **Run every Kea read through `read_failure.attempt()`**, and a user-facing read in a view through
  `load_snapshot()` or `load_target()` in `views/notices.py`. No code catches `KeaException`,
  `requests.RequestException`, `MalformedKeaReply` or `KeaClientSettingsError` itself (OpenGrep
  `kea-view-read-ladder`). A Configuration Change or a Runtime Change goes through `run_change` instead (see
  "Exception hierarchy").
- **Use `kea.kea_error_message(exc)` for user-facing Kea error messages**, also in change diagnostics: fixed guidance for result 2 (hook
  library not loaded) and result 128 (daemon not reachable), followed by `Kea replied: <text>` for every result. Show Kea's text, never
  the text of a Python exception.
- **Guard action URLs/buttons by permission AND lookup state.** Don't offer
  Sync/Reserve for a Lease whose Reservation Match is Unknown; don't offer add/edit to
  users without `change` permission.
- **Django form querysets must be evaluated at instantiation, not at class-definition
  time.** Set `self.fields["field"].queryset` in `__init__` — class-level querysets
  go stale in long-running processes.
- **django-tables2 Column instances must not be shared across table classes.** Use a
  factory function, not a module-level instance.
- **Catch `DatabaseError` (not just `ProgrammingError`/`OperationalError`)** around
  non-critical DB writes (e.g. `JournalEntry.objects.create`) so a successful Kea
  operation never turns into a 500.
- **DHCPv6 reservations use `ip-addresses` (list), not `ip-address` (string).** Check
  both fields when inspecting reservation data.
- **Parse IP address and network text with `ip_parse.py`.** `ipaddress` accepts an IPv6 scope zone
  (`fe80::1%eth0`) and keeps it in the value, and Kea and NetBox IPAM cannot use it. `ip_parse` parses with
  `ipaddress` and refuses the zone with netaddr. pydantic parses JSON text with `ipaddress`, so an IP field of a
  model uses an `ip_parse` field type (`IPAddressField`, `IPv6NetworkField`); `test_ip_parse.py` checks every
  model. OpenGrep `kea-ip-parse-outside-module` refuses a text parse in another module.
- **Pass `timeout=` to every `subprocess` call**, in the package, `scripts/`, and the tests.
  A child process that stops responding must fail the caller, not hang it.

## Testing philosophy

Value tests by how much real behaviour they exercise: **end-to-end → integration
against real deps (real DB/ORM/serializers/forms) → narrow unit**. Mocks are a last
resort, reserved for true external boundaries you cannot run locally.

- **Stub the HTTP boundary, drive the real `KeaClient`.** Unit tests do **not** mock
  `KeaClient` or patch `netbox_kea.models.KeaClient`. They construct a real client and
  stub only the transport by patching `netbox_kea.kea.requests.Session.post` — the
  `stub_kea()` context manager in `netbox_kea/tests/kea_stub.py`. This exercises the
  real `command()` payload building, response parsing, and error handling, so a broken
  parser can't hide behind a `MagicMock`. Register responses by command name (dict /
  list / `queued(...)` / a `(body) -> payload` callable / an exception instance raised
  at the boundary). Patching is at the class level so it also covers the client of each worker thread.
- **Recorded Kea replies check the parser.** A hand-written stub shows what we expect
  Kea to return. `netbox_kea/tests/kea_recordings/` holds `config-get` and
  `subnet{4,6}-list` replies recorded from a real Kea (the harness `KEA_VERSION`), with
  coverage configurations that use every field `server_configuration` reads. The `leases`
  section of each recording holds lease replies for every state, an infinite lifetime and
  DHCPv6 delegated prefixes, and the lease changes that Kea refuses.
  `test_kea_recordings.py` requires zero diagnostics. The script also writes
  `accepted-keys.json` from the key lists that Kea's `config-test` and `config-set` check in the
  same release: the keyword tables of `simple_parser{4,6}.cc`, and the host reservation and client
  class key sets. The wire-discipline gate and the parity ledger read it. `stub_kea()`
  fails a `config-test` or `config-set` whose Shared Network or Subnet carries a key
  outside that file, because Kea rejects unknown keys. When you bump `KEA_VERSION` or
  make the parser read a new field, add the field to `kea-dhcp{4,6}.conf` and run
  `scripts/record_kea_config_get.py` (Docker and curl required).
- **Kea command names come from a real Kea.** The script also records the
  `list-commands` reply of each daemon. The coverage configurations load the same hook
  libraries as `tests/docker/kea_configs/`. `WIRE_COMMANDS` in `kea_wire_discipline.py`
  is that recorded set, and `stub_kea()` fails a command outside it, registered or sent.
  Never add a command name by hand. The black-box test `tests/test_kea_commands.py` compares the live harness daemons with the
  recording in CI. When you change `KEA_VERSION` or the harness hook libraries, run the
  script again.
- **Type-check gate.** `uv run mypy` (+ `test_mypy_gate.py`, a pre-push hook,
  the CI `lint` job) type-checks `netbox_kea/` and fails on any error. It exists to catch
  annotation drift between a producer and its consumer: a `list[dict | Reservation]` passed
  to a `list[Reservation]` parameter is an error because `list` is invariant, and that
  reached review once already. NetBox is deliberately **not** installed for this gate, so
  NetBox objects are `Any`, and no upstream NetBox release can break the gate. mypy checks
  every first-party signature and each call site in a typed function; it skips untyped
  function bodies, because `check_untyped_defs` is off. There is no baseline: fix a new error,
  or add a `# type: ignore[<code>]` with a one-line reason only where the error comes from
  an untyped upstream class.
  **Always run the gate through `uv run`**, so the locked dev group is active. `django-stubs`
  is a dev dependency, and mypy resolves Django imports through its stubs only when it is
  installed; a run without it misses about 95 findings that CI then reports.

- **Mock-discipline gate.** `netbox_kea/tests/mock_discipline.py` (+
  `test_mock_discipline.py`, a pre-commit hook) flags new spec-less
  `MagicMock`/`Mock`, and new `patch("netbox_kea…")` / `patch.object(<our class>, …)`
  without `autospec=` — `patch` returns the same fabricating `MagicMock`, and an
  unspecced one also survives a signature change in the function it replaces.
  Patching a real boundary (`requests.Session.post`, `django_rq`) is not flagged.
  Use `spec=`/`autospec=True` or a `# mock-ok` justification for the rare legitimate
  boundary (job-runner stand-in, error injection the real transport can't produce, an
  unreachable defensive guard). `mock_discipline_baseline.txt` is **empty** and must stay
  that way: it grandfathers accepted violations per (file, function), so regenerating it
  to silence a failure defeats the gate. Fix the call site instead.
- **Kea wire-discipline gate.** `netbox_kea/tests/kea_wire_discipline.py` checks
  production code for Kea command names, hyphenated payload keys, and family-suffixed
  configuration keys or service names. String templates (f-strings, `.format`, `%`, `+`)
  count when they can build a wire literal. Wire owners are `kea.py`, `kea_paths.py`,
  `integrations/dhcp_import_ledger.py`, `integrations/dhcp_import_fields.py`, `server_configuration.py`, `subnet_catalogue.py`, `reservations.py`,
  `dhcp_options.py`, `leases.py`, `identifiers.py`, `subnet_settings.py`, and `managed_fields.py`, relative to `netbox_kea/`. The vocabulary of hyphenated
  keys includes every key in `accepted-keys.json`.
  The checker excludes these exact modules, tests, and migrations. The transport stub
  `tests/kea_stub.py` may also use wire literals to model Kea responses.
  It also checks `arguments` when code uses it as a raw payload key. Prefer typed domain
  interfaces when the gate fails. The baseline is the follow-up brief and only shrinks.
  Use `--update-baseline` to record decreases. It refuses new sites and higher counts
  without changing the baseline. A test prevents the baseline from adding files.
  A real-tree test fails while a budget is above the count in the tree. Record a decrease in
  the change that makes it.
  The pre-commit hook and the real-tree suite test enforce the budgets.
- **subTest-discipline gate.** `netbox_kea/tests/subtest_discipline.py` (+
  `test_subtest_discipline.py`, a pre-commit hook) refuses a `with self.subTest(...)` block
  in a loop when a later statement of the same body reads a name that the block binds. When
  the block fails, `subTest` continues, the read raises `NameError`, and the loop stops before
  its other iterations. Keep the assertions inside the block; close a stub such as `stub_kea`
  in an inner `with` when the assertions must run after it. There is no baseline.
- **Standard NetBox model coverage via mixins.** For the `Server` model (a
  `NetBoxModel` with standard generic views + `NetBoxModelViewSet`), use NetBox's
  `ViewTestCases` / `APIViewTestCases` (see `test_server_generic.py`). Wire plugin
  namespaces: the UI test case sets `ROOT_URLCONF` to `tests/server_generic_urls.py`, which also names the
  plugin paths `netbox_kea:server_{}` (never override the private `_get_base_url()`); API
  `view_namespace = "plugins-api:netbox_kea"`. Submission connectivity checks are
  answered by `stub_kea({"version-get": ...})` in `setUp`. Model validation is local;
  build fixtures with `bulk_create`. These mixins
  don't fit the Kea-proxy views (leases/subnets/reservations over live daemon data) —
  those stay `stub_kea`-driven.
- **Query-count baselines.** The list-view mixins assert an exact SQL query count
  against `netbox_kea/tests/query_counts.json` to catch N+1 drift. Record/update with
  `TEST_DB_NAME=test_netbox_kea_local TEST_REDIS_HOST=localhost \
  UPDATE_QUERY_COUNTS=1 uv run --system-certs pytest -n 1 ...`, then commit the file. One xdist
  worker prevents concurrent writes and keeps Redis isolated. A count is a fact about
  one NetBox release, not about the plugin alone: NetBox re-records its own baselines on
  patch releases. `QUERY_COUNT_NETBOX_VERSION` in `netbox_kea/tests/conftest.py` names
  the release the file describes, the unit-test CI job pins that same release, and the
  assertions are skipped with a warning on any other release. To move to a new NetBox,
  bump the constant, bump `NETBOX_RELEASE` in the workflow `env`, and re-record in one change.
- **When fixing a bug, write the failing (red) test first**, confirm it fails against
  the unfixed code, then fix until green.
- **No source line numbers in comments or docstrings**: name the function or the
  behaviour. `test_no_source_line_references.py` fails on each "Lines 731-736" or "(line 910)".

### Unit test seams & patterns

- **User model**: use `get_user_model()`, never `from django.contrib.auth.models import User`.
- **API auth in tests**: `api_client.force_authenticate(user=self.user)` (NetBox v4
  tokens use the `nbt_` format).
- **BulkImportView POST**: requires `data=`, `format='csv'`, `csv_delimiter=','`.
- **Settings in tests**: `get_client()` reads the `KeaClientConfig` row, so a test that calls it needs the
  database (`TestCase`, not `SimpleTestCase`). Set a row value with `with_kea_client_config(...)`,
  `with_sync_config(...)`, `with_dhcp_integration_config(...)` or `with_display_cache_config(...)` from
  `tests/utils.py`: a class, method or `with`
  decorator that restores the value.
  `_ViewTestBase` turns the lease-query guard off (`lease_query_max_unpaged_leases=0`).

## Key Patterns

- **Non-model tables**: lease/subnet/reservation/shared-network tables use
  `GenericTable(BaseTable)` (no Django model). They accept `list[dict]` and define
  `objects_count` = `len(self.data)` for NetBox pagination.
- **HTMX pagination**: lease views serve a full page or an HTMX partial from the same
  `get()` via `htmx_partial(request, ...)`. The hidden `page` field uses
  `VeryHiddenInput` (renders empty) to avoid form conflicts.
- **Server access gate** (`views/server_scope.py`, ADR 0016): every view on a Server `pk` route inherits
  `ServerAccessMixin` and names the action of its handlers in `server_action` (`"view"` or `"change"`). Each action
  but view needs view too, and `permitted_servers()` applies the same rule. The gate loads the Server once and
  applies one refusal rule: an anonymous user gets the login redirect, a Server that the user may not view is 404,
  and a viewable Server that the user may not change is 403 for a change view. Then it refuses a disabled family.
  Handlers read `self.server`, and `self.access.can_change` (read once, on first use) when they offer a change; a
  combined page uses `writable_servers`. The hooks `server_scope_access` (before the lookup, unsafe methods) and
  `disabled_family_access` keep an action's own refusal. Run Now and the Sync toggle call `server_access()` in their
  handlers, because `branching.mutation_form` treats each gated change view as a change form. The Server switch
  calls it too, because the disabled family of the Server that it leaves does not apply. NetBox's Server edit and
  delete views call it with `"change"` and `"delete"` on a `pk`; their add form and the bulk views keep NetBox's
  checks. The header Edit and Delete buttons come from `ServerAccess.permitted_actions`. Only `server_scope` reads a
  Server permission (OpenGrep `kea-server-permission-outside-server-scope`): other code gets permitted Servers from
  `permitted_servers()`. The custom `bulk_delete_lease_from_server` check with `obj=` is the exception.
  `test_server_access.py` checks the rule on every Server route and fails for a view that does not declare
  `server_action`.
- **Private names**: a name that starts with `_` is private to its module. Make it public when another module
  imports it (OpenGrep `kea-private-name-import`, production code only).
- **View registration**: standard CRUD uses `@register_model_view(Server)` /
  `@register_model_view(Server, "edit")`; `get_model_urls("netbox_kea", "server")`
  auto-generates detail/edit/delete/changelog/journal. Custom routes (leases,
  reservations, subnets, shared-networks, options, DHCP control) are declared
  explicitly before the `include()`. Custom tabs use `OptionalViewTab` (a `ViewTab`
  accepting `is_enabled: Callable[[Server], bool]`).
- **Address family routing**: a page of one address family has one class and one route. The route
  takes the family as the `family` path parameter (`leases<family:family>/`, converter in `urls.py`),
  its name has no family digit (`server_leases`), and `FamilyRouteMixin` gives the class the validated
  family as `dhcp_version`. Never add a v4/v6 class pair or a name with a family digit; `test_urls.py`
  refuses both. The REST actions `leases4/6` and `reservations4/6` are the exception. NetBox reverses
  a Server tab with `pk` only, so each of the Leases, Subnets, Reservations and Config tabs keeps a
  `<x>_tab` registration with the v4 path and `kwargs={"family": 4}`, which only gives NetBox the
  tab link; the family route in `urls.py` comes first and serves the page.
- **Lease search view**: `ServerLeasesView` is a `generic.ObjectView`; its `table` and `form`
  properties pick the v4 or v6 class from the route family. It handles pagination, HTMX, search,
  export and delete routing.
- **FakeLeaseModel**: leases aren't a real model, so `FakeLeaseModel` /
  `FakeLeaseModelMeta` provide `app_label`/`model_name` so `GetReturnURLMixin`
  resolves in delete views.
- **Lease badge enrichment**: `_enrich_leases_with_badges()` gets one typed Reservation
  Match per row from `lease_reservation_reads.reservation_matches()`. `reservations.reservation_match()`
  holds the lookup walk and the rule, and reads each Reservation through the `ReservationLookup` port
  (`find(scope, key)`). The walk tries the Reservation Scopes that the reservation flags of the Lease's
  Subnet enable first, then the disabled ones. The In-Subnet scope looks up the address or delegated
  prefix of the Lease, then each carried identity; the Global scope looks up each identity. When Kea can
  go on past an In-Subnet Reservation that gives no allocation of the Lease kind (for example under
  `reservations-out-of-pool`), the walk looks up the Global Reservation too. The Kea adapter of the port
  reads each lookup once per call. The view maps each outcome to its badge, links and Sync with `match` and
  `assert_never`. The NetBox IP column shows the Lease Synchronization State of each Current Lease from one
  ownership read per page: `ipam_ownership.address_ownership()` (source `lease`) and `prefix_ownership()`
  (source `lease-prefix`), limited to the objects that the user may view.
- **Sync lifecycle**: IP status is `dhcp` (dynamic lease only), `reserved`
  (reservation only), or `active` (both). `reconcile()` claims all phase reports
  before it removes stale ownership links for complete phases. An incomplete phase
  keeps its links. `claim()` handles selected records without stale cleanup.
- **Transactions**: open every transaction with `event_scope.atomic()`, never `transaction.atomic`
  (opengrep `kea-raw-atomic`). At the top level of a tracked request, on a NetBox release whose `event_tracking` nests (`event_scope._nested_tracking`), it is a unit, whose events
  dispatch after its COMMIT or not at all. Put `except event_scope.EventDispatchError: raise` before a broad
  `except`. There are two exceptions. The side effects after a change that Kea applied return the failed dispatch
  as a fact (`after_apply.py`). A Manual Sync also returns it: `claim()` raises `ClaimEventsFailed`
  with the claim result, and `manual_sync` returns both. Each caller then reports the saved claim and a separate
  error. Read design record #176 (sections 22 and 24) before you change it.
- **Kea option names per family**: DNS is `domain-name-servers` (v4) or `dns-servers` (v6), and NTP is
  `ntp-servers` (v4) or `sntp-servers` (v6). `dhcp_options._FORM_MANAGED_OPTIONS` maps each form field to them.
- **Forms**: lease search forms inherit `BaseLeasesSarchForm` (the typo is
  intentional/existing); inner `Meta.ip_version` drives validation. The Subnet and
  Shared Network forms clean in the field class (`_AddressListField` for `dns_servers`,
  `ntp_servers` and relay addresses gives canonical addresses), so a copy of a field
  cleans the same way. A change form that refuses stale values inherits
  `_ShownValuesForm` and names its managed fields once, in `shown_names`.
  `dhcp_options.form_managed_entry` picks the one DHCP Option entry that a form field
  manages, for the display and for the save. Two fitting entries refuse the form.
  The Subnet table column uses the same rule (`dhcp_options.shown_options`) and shows a badge for two fitting
  entries. Option codes come from the Kea standard option table in `dhcp_options`, and the Subnet Settings keys
  from `subnet_settings.SETTING_KEYS`.
- **API URL naming**: the serializer's `HyperlinkedIdentityField` uses
  `view_name="plugins-api:netbox_kea-api:server-detail"` — `plugins-api:` prefix and
  `-api:` namespace suffix are NetBox conventions.

## Kea API Reference

- **Primary**: `kea.readthedocs.io/en/latest/api.html` — full JSON command schemas.
- **Hook discovery**: the Server Configuration Snapshot holds the `hooks-libraries` paths.
  `server_configuration.reservation_capabilities()` reads `host_cmds` and `flex_id` from them; the plugin sends no
  `list-commands`. A page render uses `display()`, and a write uses `for_verification()`. A read of another hook's
  command treats result code 2 as "hook not loaded" (`KeaException.unsupported_command`).
- **Key hooks** and the commands they gate:
  - `host_cmds` — all `reservation-*` commands (open source since Kea 2.7.7 / MPL 2.0)
  - `lease_cmds` — `lease4/6-get-by-hostname/hw-address/state`, `lease4/6-update/add`
  - `subnet_cmds` — `subnet4/6-list/get/add/update` (alternative to `config-get`)
  - `stat_cmds` — `stat-lease4/6-get` for per-subnet utilization
- **Pool operations** use `subnet4/6-delta-add` and `subnet4/6-delta-del` (Kea 2.2+). `subnet_cmds` has no `subnet4/6-pool-add` or `-pool-del` command.

## Conventions

- **Commit messages**: Conventional Commits (feat, fix, docs, style, refactor, perf,
  test, build, ci, chore, revert) — enforced by a pre-commit hook.
- **REUSE/SPDX**: every file needs licensing; `uv run reuse lint` must pass. Each file
  carries an inline SPDX header, and a new file without one fails the lint. Templates use
  `{# ... #}` (an HTML comment renders into the page). `REUSE.toml` lists only files that
  cannot take a comment or are generated (license text, binary, JSON, lock file, changelog).
  Name one `SPDX-FileCopyrightText` line per author whose lines are in the file. Never
  remove a holder whose code is still in the file (Apache-2.0 section 4(c)).
- **User documentation**: the site pages in `docs/guide/` hold it, and `mkdocs.yml` lists them in `nav`.
  Keep `README.md` short. PyPI renders it too, so each of its links must be absolute.
- **Ruff**: line length 120, max complexity 15, migrations excluded, E501 ignored,
  docstrings required except in tests/migrations/`__init__.py`.
