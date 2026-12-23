---
status: accepted
date: 2026-12-22
---

<!--
SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
SPDX-License-Identifier: Apache-2.0
-->

# DHCP Import Mappings stay in main, and the plugin uses only public hooks

## Context

netbox-branching 1.2.5 removed the private function `_restore_changelog_timestamps`. The
[ADR 0008](0008-dhcp-import-mappings-follow-target-branch-history.md) recovery wrapped that function at startup, so
NetBox did not start with netbox-kea, netbox-plugin-dhcp and netbox-branching 1.2.5. The ADR 0008 recovery also
replaced methods of netbox-branching classes, read their private names, replaced the queryset and related manager
classes of DHCP plugin and NetBox models, and replaced their model methods. Each of these can break on any release of
the other package.

The rule: netbox-kea reads and writes no private name of another package (a name that starts with one `_`), and it
changes no class, module or instance of another package. Django documents `_meta`, `_base_manager`,
`_default_manager` and `_state`, and Python documents `_replace` and `_value_`, so these are public. The plugin uses
the documented netbox-branching plugin API (`register_branching_resolver`, `exempt_models`,
`Branch.register_preaction_check`, the signals in `netbox_branching.signals`, `update_dependent_objects()` and
`fake_on_branch`), its public functions and constants (`activate_branch`, the `active_branch` context variable,
`supports_branching`, `QUERY_PARAM`, `COOKIE_NAME`), the fields and properties of `Branch`, and Django model signals.

## Decision

This ADR supersedes ADR 0008. Every netbox_kea model is main-only, DHCP Import Mappings (`KeaDhcpLink`) included: the
branching resolver answers `False` for each of them, and ADR 0007 applies to mappings as to the other plugin rows.

- A delete of a DHCP Import target in main deletes its mappings (the `post_delete` receiver of the Mapping store).
- A delete of a target in a branch leaves main's mapping: the receiver does nothing for a database alias other than
  `default`. Without that, the ADR 0007 refusal receiver on `KeaDhcpLink` refuses the whole branch delete.
- A merge replays the delete in main, and the receiver deletes the mapping there.
- The receiver deletes the mapping and does not keep it without a target. A merge inserts rows with explicit primary
  keys, so a later row can get the primary key of the deleted target. The import would then write that unrelated row
  through the old mapping.
- `event_scope.in_transaction()` reads the configured database aliases and the connection alias of the active
  branch (`Branch.connection_name`).
- `dhcp_plugin.apply_plan()` refuses a branch and opens one transaction for each family. It maps a foreign key
  violation at its COMMIT to the `ImportRefused` retry refusal, and an event dispatch failure after its COMMIT to
  `ImportEventsNotDispatched`. The import lock of each Server keeps two runs of one Server apart.
- The apply of each family holds a PostgreSQL advisory transaction lock (`APPLY_LOCK`, the key of ADR 0008), so the
  applies of two imports never interleave, also for two Servers. It waits when it opens its transaction, and it
  refuses with the retry message in a transaction of its caller.
- `observe_mapping()` locks the row of the target (`select_for_update()`) and refuses with the retry message when
  another transaction deleted it. So a delete of the target in another transaction waits for the commit, and a new
  mapping does not name a row that is gone. The import takes this lock before it saves an existing row, because Django
  inserts a row again when its UPDATE finds no row. The Subnet ID moves and the Option move of an upgrade also lock
  each row before its save.
- The stale removal locks each stale row before it reads the rows that the delete reaches. Django creates PostgreSQL
  foreign keys as `DEFERRABLE INITIALLY DEFERRED`, so the foreign key check of a new child of a stale row runs at the
  COMMIT of its transaction. That check takes a key share lock on the stale row, so the COMMIT waits for the import,
  and it fails when the import removed the row.
- The OpenGrep rules `kea-foreign-private-import` and `kea-foreign-private-attribute` refuse an import of a private
  name of another package, and a read or a write of a private attribute of an imported module or class.

## Accepted limits

Each check of ADR 0008 that this change removes, and each loss that it accepts:

- A revert of a merged target delete restores the target without its mapping. The next import of the family maps the
  restored row again, refuses it, fails the whole family, or writes a second row next to it. Which one depends on the
  kind, and on whether the name or the Subnet ID of the row collides with a row that the import writes.
  `RevertedTargetImportTest` pins the current outcome of each kind that netbox-plugin-dhcp 0.2.0 holds (it holds no
  Kea Shared Network). Before the next import, the operator deletes each restored row, or frees the names and the
  Subnet ID that collide.
- Merge and revert no longer refuse when main changed a mapped target or its mapping after the branch did, or when a
  primary key of a target or a mapping was used again. netbox-branching's own checks apply.
- A merge and a revert no longer require the squash strategy for a branch that changes a mapped target.
- A merge and a revert no longer refuse Tag changes together with mapped target changes, and no longer check the
  Tag identities that a target refers to.
- A revert no longer restores a mapping or its `options_mapped` value, and no longer checks that the source Server
  of the mapping exists.
- The import does not serialize against concurrent operator edits of DHCP plugin rows, or against a branch merge or
  revert. The row locks cover only the target in `observe_mapping()`, the moved Subnets and Options, and the stale
  rows: a field that an operator edits during the import, and a DHCP Option that an operator assigns to a stale row,
  are not covered.
- A deleted reference still fails the COMMIT of the import, which refuses the family with the retry message.
- A branch that an earlier release merged, and that deleted a mapped DHCP object, cannot be reverted after the
  upgrade. Its change log holds the mapping delete without `confirmation`, which ADR 0008 left out of mapping history.
  `full_clean()` skips the empty value because the field has `blank=True`, and PostgreSQL then refuses the INSERT of
  the NULL into the NOT NULL column. The revert fails and changes nothing.
- A deadlock or lock timeout in a request is no longer a retry refusal. NetBox shows its error.
- A branch no longer checks its copy of the mapping table or the branching exemptions of the target models: it
  reads main's mappings. The DHCP Plugin page no longer shows that mappings are unavailable, and the
  `X-NetBox-Kea-Sources` header no longer has the `dhcp-import-mappings` key.
- `event_scope.in_transaction()` does not see an open connection of a branch that is not active.

## Consequences

- NetBox starts with netbox-branching 1.2.5. A change to private code of netbox-branching, NetBox or Django does not
  stop NetBox at startup.
- Every branch reads main's mappings, and the DHCP Plugin page works in every branch. Its drift card refuses in a
  branch, because the DHCP plugin rows come from the branch and the mappings from main.
- After a revert of a merged delete, the operator reviews each restored DHCP row before the next import.
- An open branch from an earlier release keeps its copy of the mapping table, and nothing reads it.
