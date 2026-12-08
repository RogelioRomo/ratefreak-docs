---
title: "Manage staff"
description: "Appoint moderators and manage administrator access."
---

## Moderators

Open **Moderation → Staff management**. Find the account, confirm its handle,
choose the role change and enter a reason. Use a named account for each person.

## Administrators

The first administrator is created at `/setup` during installation.
Additional Admin appointments require the operator command under protected API
configuration. Follow the [appointment procedure](../../reference/staff-access/#offline-administrator-appointment).

An Admin can use **Staff management → Revoke Admin**. The last Admin cannot be
removed. Moderator access must be removed separately if needed.

## Check the change

Confirm the account's resulting roles and audit history. For removal, verify that
Admin-only requests are denied. Record operator actions without secrets.

[Full staff policy and recovery](../../reference/staff-access/).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/staff-access-operations.md).

<details>
<summary>Detailed reference sections</summary>

<span id="application-staff"></span>

- [Application staff](../../reference/staff-access/#application-staff)

<span id="offline-administrator-appointment"></span>

- [Offline administrator appointment](../../reference/staff-access/#offline-administrator-appointment)

<span id="administrator-removal"></span>

- [Administrator removal](../../reference/staff-access/#administrator-removal)

<span id="setup-and-maintenance"></span>

- [Setup and maintenance](../../reference/staff-access/#setup-and-maintenance)

<span id="record-storage-and-deployed-acceptance"></span>

- [Record storage and deployed acceptance](../../reference/staff-access/#record-storage-and-deployed-acceptance)

</details>
