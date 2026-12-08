---
title: "Install RateFreak"
description: "Download, verify and run the official RateFreak release."
---

Use the official **v0.1.3** online installer. Already running RateFreak? Follow
[Upgrade](../maintenance/#upgrade).

## Install

You need a **Linux amd64** host, Docker Engine with the Compose plugin,
Python 3, and a domain pointing to the host with ports **80 and 443** reachable.
Internet access is required to download the runtime images; no registry login
is needed. For local HTTPS testing, see the [self-hosting guide](../../reference/self-hosting/#install).

1. From the [latest release](https://github.com/RogelioRomo/ratefreak/releases/latest),
   download `ratefreak-0.1.3-linux-amd64-online.tar.gz` and `SHA256SUMS`
   into an empty directory.
2. Verify and extract the installer. Stop if either verification fails:

   ```bash
   sha256sum --check --ignore-missing SHA256SUMS
   tar -xzf ratefreak-0.1.3-linux-amd64-online.tar.gz
   cd ratefreak-0.1.3-linux-amd64-online
   python3 deploy/release/bundle.py verify-online .
   ```

3. Replace the example hostname below with your own, then initialize and start:

   ```bash
   export RATEFREAK_INSTANCE="$HOME/.local/share/ratefreak"
   python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" init --origin https://ratings.example.com
   python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" pull-release --bundle "$PWD"
   python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" prepare
   python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" migrate
   python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" start
   ```

4. Open your site at `/setup`. Read `$RATEFREAK_INSTANCE/secrets/setup`
   privately on the host and use it to create the first administrator.
   Save your recovery code, then follow the short
   [after setup checklist](#after-setup).

The installer is about **3.8 MB**; the five runtime images need additional
bandwidth and disk space. Metadata providers and Google/GitHub sign-in are
optional and default off. Local accounts and custom catalog entries work
without provider credentials.

Keep the instance directory and its secrets outside the installer.
See [configuration](../../configuration/) for providers and sign-in,
or [maintenance](../maintenance/) for backups and upgrades.

## After setup

1. Save your recovery code privately.
2. Sign in and try a custom catalog item, library entry and rating.
3. Disable the setup secret using the commands below.
4. Arrange [backups](../maintenance/#back-up) before relying on the instance.

Run from the extracted installer with the same `RATEFREAK_INSTANCE`:

```bash
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" stop
```

Create or edit `$RATEFREAK_INSTANCE/compose.override.yaml`. Merge this setting
into the existing API environment; preserve other settings:

```yaml
services:
  api:
    environment:
      RATEFREAK_SETUP_SECRET_DISABLED: 'true'
```

```bash
chmod 600 "$RATEFREAK_INSTANCE/compose.override.yaml"
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" migrate
python3 deploy/self-host/ratefreak.py --instance-dir "$RATEFREAK_INSTANCE" start
```

Optional next steps: [providers and sign-in](../../configuration/) ·
[maintenance](../maintenance/) · [full operator reference](../../reference/self-hosting/).

## Install with an AI assistant

Copy the [installation prompt from the README](../../reference/project-readme/#install-with-an-ai-assistant)
into an assistant that can read web pages.

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/README.md).

<details>
<summary>Detailed reference sections</summary>

<span id="1-save-your-recovery-code-and-disable-the-setup-secret"></span>

- [1. Save your recovery code and disable the setup secret](../../reference/self-hosting/#1-save-your-recovery-code-and-disable-the-setup-secret)

<span id="2-start-using-ratefreak"></span>

- [2. Start using RateFreak](../../reference/self-hosting/#2-start-using-ratefreak)

<span id="3-choose-what-to-configure-next"></span>

- [3. Choose what to configure next](../../reference/self-hosting/#3-choose-what-to-configure-next)

<span id="storage-and-account-deletion"></span>

- [Storage and account deletion](../../reference/self-hosting/#storage-and-account-deletion)

<span id="existing-reverse-proxy-and-other-infrastructure"></span>

- [Existing reverse proxy and other infrastructure](../../reference/self-hosting/#existing-reverse-proxy-and-other-infrastructure)

<span id="upgrade"></span>

- [Upgrade](../../reference/self-hosting/#upgrade)

<span id="bookworm-to-trixie-database-transition"></span>

- [Bookworm-to-Trixie database transition](../../reference/self-hosting/#bookworm-to-trixie-database-transition)

<span id="online-release-downloads"></span>

- [Online release downloads](../../reference/self-hosting/#online-release-downloads)

<span id="provider-configuration-and-image-cache"></span>

- [Provider configuration and image cache](../../reference/self-hosting/#provider-configuration-and-image-cache)

<span id="tmdb-refresh-expiry-and-removal"></span>

- [TMDB refresh, expiry and removal](../../reference/self-hosting/#tmdb-refresh-expiry-and-removal)

<span id="igdb-refresh-expiry-and-removal"></span>

- [IGDB refresh, expiry and removal](../../reference/self-hosting/#igdb-refresh-expiry-and-removal)

<span id="secret-rotation"></span>

- [Secret rotation](../../reference/self-hosting/#secret-rotation)

<span id="backup-and-isolated-restore"></span>

- [Backup and isolated restore](../../reference/self-hosting/#backup-and-isolated-restore)

<span id="operations-and-troubleshooting"></span>

- [Operations and troubleshooting](../../reference/self-hosting/#operations-and-troubleshooting)

<span id="profile-avatar-storage"></span>

- [Profile avatar storage](../../reference/self-hosting/#profile-avatar-storage)

<span id="operator-and-application-identities"></span>

- [Operator and application identities](../../reference/self-hosting/#operator-and-application-identities)

<span id="downloaded-release-bundles"></span>

- [Downloaded release bundles](../../reference/self-hosting/#downloaded-release-bundles)

</details>
