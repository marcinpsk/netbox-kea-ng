<!--
SPDX-FileCopyrightText: 2026 Marcin Zieba <marcinpsk@gmail.com>
SPDX-FileCopyrightText: 2023 Devon Mar <devon-mar@users.noreply.github.com>
SPDX-License-Identifier: Apache-2.0
-->

# netbox-branching

In a [netbox-branching](https://github.com/netboxlabs/netbox-branching) branch, live Kea and import operations are read-only.
netbox-kea needs netbox-branching 1.2.2 or later: with an older release, NetBox does not start. netbox-branching 1.2.2
needs NetBox 4.7, so the branching integration needs NetBox 4.7 too. CI tests NetBox 4.7 with the netbox-branching
release in `.github/requirements-branching.txt`. List `netbox_branching` last in `PLUGINS`.

- Kea Servers, sync settings, IPAM ownership links and DHCP Import Mappings stay in main. A branch
  has no copy of them, so it shows main's values.
- A delete of an imported DHCP Server, Shared Network, Subnet, Pool, delegated-prefix Pool, Reservation,
  client class, custom Option Definition or DHCP Option in a branch leaves its DHCP Import Mapping in main.
  A merge deletes the object and its mapping in main. A revert of that merge restores the object without its
  mapping (see below).
- Kea data is live, in main and in every branch.
- In a branch, the plugin refuses every change that comes through its web pages or its REST API,
  before it sends anything to Kea or writes to the database. A page shows HTTP 409 with a link to
  main; the REST API answers 409 with the code `branch_write_refused`. Plugin pages show a banner,
  and plugin and GraphQL responses carry an `X-NetBox-Kea-Sources` header.
- A change request that still selects a branch that you can no longer use changes nothing. A
  `_branch` query that names a merged, archived, or not ready branch, and an `active_branch` cookie
  that names such a branch or a deleted one, get HTTP 409 with the code `branch_selection_unusable`.
  netbox-branching answers HTTP 400 first when a `_branch` query names a deleted branch, and when
  an API `X-NetBox-Branch` header names a deleted or unusable branch. In the web interface, select
  main (`?_branch=`) and try again. An API client sends the request again without the
  `X-NetBox-Branch` header.
- Code that runs outside a web request (a custom script, for example) is also refused in a branch.
  A save or a delete of a Kea Server, sync settings, an IPAM ownership link or a DHCP Import Mapping raises
  `BranchActive`, and so does a Kea command that changes Kea, from a client that
  `Server.get_client()` returns. The periodic IPAM sync job fails when it runs in a branch.
- A merge fails, and changes nothing, when the branch deletes a VRF that a Kea server in main now
  syncs into. Clear or change that server's Sync VRF, then merge again.
- In a branch, a delete of an IP address, Prefix or IP Range that a Kea server owns is refused, and
  so is a delete of a device or virtual machine that holds such an IP address, because the ownership
  data exists in main only. NetBox shows the refusal as an error message; the REST API answers 400.

**A revert of a merged delete.** The revert restores the DHCP object, but not its DHCP Import Mapping. The next
DHCP Import of that family then:

- DHCP Server: fails for the whole family. The new DHCP server needs the name that the restored one holds. A restored
  DHCP server of the primary family (DHCPv4, or DHCPv6 for a DHCPv6-only Kea Server) that has the name of the Kea
  Server is mapped again instead.
- Shared Network: netbox-plugin-dhcp 0.2.0 cannot hold a Kea Shared Network, so the import writes none, as before
  the revert. With a DHCP plugin that can hold one, the import does not write it while the restored row holds its name.
- client class: does not write it, because the restored row holds its name.
- Subnet: does not write it, nor its Pools, delegated-prefix Pools, Reservations and DHCP Options, because the
  restored row holds its Kea subnet ID.
- Pool, Reservation or custom Option Definition: maps the restored row again.
- delegated-prefix Pool: fails to write it, because the restored row holds its name.
- DHCP Option: maps the restored Option again while the mapping of its parent does not record its Options as
  mapped: when the import maps a restored parent again, or when an earlier run could not map all Options of the
  parent (a custom Option Definition that failed, or a client class that it did not import). Otherwise the import
  writes a second Option, and the restored one stays as your own row.

What to do with a restored object:

- The import maps a restored Pool (same Subnet and IP Range), Reservation (same identifier in the same Subnet or DHCP
  server) or custom Option Definition (same space and code) again. Keep it.
- A restored DHCP Server that blocks the family: delete it, and the restored objects in it go with it. Then import
  again.
- A restored Shared Network, client class or delegated-prefix Pool holds the name of the new row. Delete it, or rename
  it and keep it as your own object.
- A restored Subnet holds the Kea subnet ID and the generated name of the new row, and its restored children hold the
  names of the new children. Delete it, and its restored Pools, delegated-prefix Pools, Reservations and DHCP Options
  go with it. To keep it instead, give it another Subnet ID and rename it and each of its children.
- A second DHCP Option: delete the restored one, or keep it as your own.

The import does not change or remove an object that you keep without a mapping. The design and its limits are in [ADR 0017](https://github.com/marcinpsk/netbox-kea-ng/blob/main/docs/adr/0017-dhcp-import-mappings-stay-in-main-and-the-plugin-uses-only-public-hooks.md).

**Upgrade with open branches.** Earlier releases let netbox-branching copy the Kea servers table
into each new branch. Nothing removes that copy: branch sync no longer updates it, and branch
migrate does not drop it. NetBox still reads Kea servers from main, but a VRF delete in the branch
checks the old copy, not main. A merge also applies to main every Kea server change that the branch
recorded before the upgrade. Before you upgrade, merge or delete every branch that is not yet
merged, and create new branches after the upgrade. If a branch changed a Kea server password, delete
it and make the change again in main: the change log holds a placeholder, not the password, so a
merge can write the placeholder to main. A merged branch keeps its schema until you
archive it; archive it when you no longer need to revert it. Earlier releases also let netbox-branching copy the
DHCP Import Mappings table into each new branch. Nothing reads that copy. A branch that an earlier release merged, and
that deleted a mapped DHCP object, cannot be reverted after the upgrade: its change log holds the mapping delete
without the confirmation number that a mapping needs, so the revert fails and changes nothing.
