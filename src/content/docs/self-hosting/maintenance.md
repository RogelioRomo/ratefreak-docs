---
title: "Maintain RateFreak"
description: "Back up, upgrade and check an existing instance."
---

Run commands from your extracted installer. Set `RATEFREAK_INSTANCE` to the
existing private instance directory. Keep its configuration and secrets.

## Check services

```bash
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" status
```

## Back up

Stop writers and choose a new, protected backup directory:

```bash
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" stop
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" backup --output /protected/backups/ratefreak-before-upgrade
```

The backup includes the database, artwork and recovery keys. Protect a copy off
host and expire backups within **30 days**. Keep the erasure journal and current
provider-removal policies independently protected; they are excluded from this backup.
Backups are manual unless you schedule them.

If you are only taking a backup, restart with the same installer:

```bash
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" start
```

## Upgrade

The qualified online upgrade is **v0.1.2 → v0.1.3**.

1. Read the [v0.1.3 notes](../../releases/0.1.3/). Retain the previous exact images and installer.
2. Stop and back up the existing instance using its current installer, as above.
3. [Download, verify and extract v0.1.3](../guide/#install). Skip `init` and fresh `/setup`.
4. From the **new** extracted installer, with the same `RATEFREAK_INSTANCE`, run:

```bash
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" pull-release --bundle "$PWD"
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" prepare
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" migrate
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" start
```

5. Check HTTPS, login, existing library entries and artwork.

If migration fails, keep the app stopped. Do not run old images against newer data.
Older Bookworm installations need the separate
[database transition procedure](../../reference/self-hosting/#bookworm-to-trixie-database-transition).
Upgrades and migrations are explicit; there is no automatic upgrade.

## Restore

Restore into a **new isolated instance** using the exact compatible images and
tooling. Supply the current independent erasure journal and TMDB/IGDB policies,
then complete replay before exposing traffic.

Follow the [full restore procedure](../../reference/self-hosting/#backup-and-isolated-restore).
Never restore over the running instance or replace the journal with an old or empty copy.

## Troubleshoot

Check service status, disk space, secrets and permissions. Keep credentials out
of shared logs. For startup or migration failures, use the
[operator troubleshooting reference](../../reference/self-hosting/#operations-and-troubleshooting).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/self-hosting.md).
