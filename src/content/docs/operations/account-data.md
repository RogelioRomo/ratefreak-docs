---
title: "Account data"
description: "Export, deletion, retention and recovery essentials."
---

## Export an account

Use the account data controls while signed in and complete fresh confirmation.
Exports are private ZIP files. Keep them out of public storage and support tickets.

## Enable account deletion

Deletion needs a durable erasure journal protected independently of database and
artwork backups. The reference installation keeps deletion unavailable until
independent journal protection is configured and acknowledged.

Follow [reference installation settings](../../reference/self-hosting/#storage-and-account-deletion).
For a custom deployment, use the [journal provisioning procedure](../../reference/account-data/#configure-deletion-before-enabling-it).
Never truncate or replace an existing journal.

## Retention

| Data | What happens |
| --- | --- |
| Account and private contributions | Removed when deletion commits |
| Public catalog contributions | Remain without account attribution |
| Moderation records | May remain under their separate retention policy |
| Database and artwork backups | Expire within 30 days |
| Erasure journal | Kept longer than all restorable backups |

See the [complete retention schedule](../../reference/account-data/#retention-users-are-shown)
for artwork cleanup, open reports and other exceptions.

## Backups and restore

Keep the **current independent journal**. Restore matching database, artwork and
keys into an isolated instance, then replay erasures and provider-removal policies
before reopening traffic. Follow [restore instructions](../../self-hosting/maintenance/#restore).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/account-data-operations.md).

<details>
<summary>Detailed reference sections</summary>

<span id="retention-users-are-shown"></span>

- [Retention users are shown](../../reference/account-data/#retention-users-are-shown)

<span id="notification-inbox-data"></span>

- [Notification inbox data](../../reference/account-data/#notification-inbox-data)

<span id="configure-deletion-before-enabling-it"></span>

- [Configure deletion before enabling it](../../reference/account-data/#configure-deletion-before-enabling-it)

<span id="export-and-runtime-acceptance"></span>

- [Export and runtime acceptance](../../reference/account-data/#export-and-runtime-acceptance)

<span id="profile-avatar-export-and-erasure"></span>

- [Profile avatar export and erasure](../../reference/account-data/#profile-avatar-export-and-erasure)

</details>
