---
title: "Contribute"
description: "Set up a checkout, make a focused change and run the relevant checks."
---

You need .NET 10, Node.js 24, pnpm 10, Python 3 and Docker with Compose.

## Get started

```bash
dotnet restore RateFreak.sln
dotnet tool restore
pnpm --dir web install --frozen-lockfile
```

Follow [local API setup](../api-and-setup/) and [web setup](../web/).
Use a disposable development database and your own secrets.

## Make a change

Branch from `develop` and target your pull request there. Keep changes focused.
Authentication and business rules belong in .NET; the web app provides the UI
and same-origin browser proxy.

## Check your work

Backend changes:

```bash
dotnet build RateFreak.sln
dotnet test RateFreak.sln
```

Frontend changes:

```bash
pnpm --dir web lint
pnpm --dir web typecheck
pnpm --dir web test
pnpm --dir web build
```

Docker must be available for PostgreSQL integration tests. Include verification
results and relevant documentation in the pull request.

[Full contribution guide](../../reference/contributing/) covers schema changes,
operator tooling, dependency review and release promotion.

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/CONTRIBUTING.md).

<details>
<summary>Detailed reference sections</summary>

<span id="set-up-a-development-checkout"></span>

- [Set up a development checkout](../../reference/contributing/#set-up-a-development-checkout)

<span id="make-a-focused-change"></span>

- [Make a focused change](../../reference/contributing/#make-a-focused-change)

<span id="run-the-checks-relevant-to-your-change"></span>

- [Run the checks relevant to your change](../../reference/contributing/#run-the-checks-relevant-to-your-change)

<span id="dependencies-providers-and-licensing"></span>

- [Dependencies, providers and licensing](../../reference/contributing/#dependencies-providers-and-licensing)

<span id="submit-a-report-or-pull-request"></span>

- [Submit a report or pull request](../../reference/contributing/#submit-a-report-or-pull-request)

<span id="integration-and-releases"></span>

- [Integration and releases](../../reference/contributing/#integration-and-releases)

</details>
