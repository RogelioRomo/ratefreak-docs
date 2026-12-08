---
title: "Configuration"
description: "Enable optional providers and external sign-in."
---

Local accounts and custom catalog entries work without provider credentials.

## Metadata providers

| Provider | Content |
| --- | --- |
| TMDB | Movies and TV |
| IGDB | Games |
| MusicBrainz | Albums and songs |
| Open Library | Books |

1. Review [provider requirements](provider-responsibilities/).
2. Put server-only settings in the instance's protected `compose.override.yaml`.
3. Follow the [provider configuration procedure](../reference/self-hosting/#provider-configuration-and-image-cache).

Preserve existing secrets and file permissions. Configuration changes require
explicit stopped-writer acceptance before restart.

## Google and GitHub sign-in

Both are optional. Configure your own credentials and callback URLs for the exact
HTTPS origin. Follow [instance configuration](../reference/self-hosting/#existing-reverse-proxy-and-other-infrastructure)
and [sign-in settings](../reference/web/#google-and-github-browser-sign-in).

## Other settings

- [Use an existing reverse proxy](../reference/self-hosting/#existing-reverse-proxy-and-other-infrastructure)
- [Rotate secrets](../reference/self-hosting/#secret-rotation)
- [Enable account deletion](../operations/account-data/#enable-account-deletion)
- [Maintain backups](../self-hosting/maintenance/#back-up)
