---
title: "Web development"
description: "Run the Next.js frontend and understand its API boundary."
---

## Set up

First complete [local API setup](../api-and-setup/). Configure the server-only
proxy secrets and origins using [local accounts setup](../../reference/web/#local-accounts-setup).

```bash
pnpm --dir web install --frozen-lockfile
pnpm --dir web dev
```

Open `http://localhost:3000`. On a fresh database, complete `/setup` first.

## API boundary

The Next.js app proxies browser requests to the .NET API. The API owns
credentials, authorization and business rules. Keep proxy and provider secrets
on the server; never use public environment variables for them.

## Check changes

```bash
pnpm --dir web lint
pnpm --dir web typecheck
pnpm --dir web test
pnpm --dir web build
```

Check changed flows at phone and desktop sizes, in both themes and with a keyboard.

[Full frontend reference](../../reference/web/) · [PWA and mobile behavior](../pwa/).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/web/README.md).

<details>
<summary>Detailed reference sections</summary>

<span id="checks-and-production"></span>

- [Checks and production](../../reference/web/#checks-and-production)

<span id="local-accounts-setup"></span>

- [Local accounts setup](../../reference/web/#local-accounts-setup)

<span id="account-behavior"></span>

- [Account behavior](../../reference/web/#account-behavior)

<span id="catalog"></span>

- [Catalog](../../reference/web/#catalog)

<span id="provider-discovery-and-import"></span>

- [Provider discovery and import](../../reference/web/#provider-discovery-and-import)

<span id="enable-local-providers"></span>

- [Enable local providers](../../reference/web/#enable-local-providers)

<span id="personal-library-ratings-and-reviews"></span>

- [Personal library, ratings and reviews](../../reference/web/#personal-library-ratings-and-reviews)

<span id="completion-history"></span>

- [Completion history](../../reference/web/#completion-history)

<span id="custom-catalog-and-collections"></span>

- [Custom catalog and collections](../../reference/web/#custom-catalog-and-collections)

<span id="appearance"></span>

- [Appearance](../../reference/web/#appearance)

<span id="frontend-conventions"></span>

- [Frontend conventions](../../reference/web/#frontend-conventions)

<span id="public-profiles-and-editing"></span>

- [Public profiles and editing](../../reference/web/#public-profiles-and-editing)

<span id="follows-and-public-connections"></span>

- [Follows and public connections](../../reference/web/#follows-and-public-connections)

<span id="review-discussions-and-comments"></span>

- [Review discussions and comments](../../reference/web/#review-discussions-and-comments)

<span id="star-ratings"></span>

- [Star ratings](../../reference/web/#star-ratings)

<span id="reporting-and-moderation"></span>

- [Reporting and moderation](../../reference/web/#reporting-and-moderation)

<span id="recovery-codes"></span>

- [Recovery codes](../../reference/web/#recovery-codes)

<span id="first-run-setup"></span>

- [First-run setup](../../reference/web/#first-run-setup)

<span id="google-and-github-browser-sign-in"></span>

- [Google and GitHub browser sign-in](../../reference/web/#google-and-github-browser-sign-in)

<span id="account-data-controls"></span>

- [Account data controls](../../reference/web/#account-data-controls)

<span id="self-hosted-trusted-ingress"></span>

- [Self-hosted trusted ingress](../../reference/web/#self-hosted-trusted-ingress)

<span id="credits-and-dependency-notices"></span>

- [Credits and dependency notices](../../reference/web/#credits-and-dependency-notices)

<span id="installable-web-app"></span>

- [Installable web app](../../reference/web/#installable-web-app)

<span id="mobile-navigation-and-browsing-context"></span>

- [Mobile navigation and browsing context](../../reference/web/#mobile-navigation-and-browsing-context)

</details>
