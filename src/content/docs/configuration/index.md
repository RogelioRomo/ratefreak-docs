---
title: Configuration and providers
description: Find the runtime settings, optional providers and authentication setup for your installation.
---

## Configure the instance first

The [self-hosting guide](../self-hosting/guide/#install) describes origin,
private storage and generated secrets. Use its operator workflow for release
installations. For local SDK development, see the
[API configuration](../development/api-and-setup/#3-configure-the-api) and
[web proxy configuration](../development/web/#local-accounts-setup).

Keep provider and proxy secrets on the server. Do not place them in public web
environment variables, source control, screenshots or issue reports.

## Optional metadata providers

| Provider | Catalog content |
| --- | --- |
| TMDB | Movies and television |
| IGDB | Games |
| MusicBrainz | Albums and songs |
| Open Library | Books, using work identity rather than individual editions |

Providers default off. The [provider configuration guide](../self-hosting/guide/#provider-configuration-and-image-cache)
contains exact settings, required registration/contact information and cache
behavior. Enable only the providers your instance is ready to operate.

Review [provider responsibilities](provider-responsibilities/) before activation.
Successful API requests do not establish permission to retain, cache or
redistribute metadata or artwork. RateFreak's chosen lifecycle intervals and
research limits remain explicit in the source guidance.

## External sign-in

Google and GitHub sign-in are optional additions to local password accounts.
See [external sign-in](../development/api-and-setup/#optional-github-and-google-sign-in)
and [browser configuration](../development/web/#google-and-github-browser-sign-in).
Use the callback URLs and server configuration for your installation's origin.

## Maintenance settings

- [Secret rotation](../self-hosting/guide/#secret-rotation)
- [Account deletion and retention](../operations/account-data/)
- [Backup and isolated restore](../self-hosting/guide/#backup-and-isolated-restore)
- [Artwork storage](../operations/catalog-and-artwork/#artwork-storage)
