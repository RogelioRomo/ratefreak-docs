---
title: About these docs
description: Content provenance, source-of-truth rules and maintaining this documentation repository.
---

## Two repositories, one project

The application lives in [RogelioRomo/ratefreak](https://github.com/RogelioRomo/ratefreak).
This separate documentation repository publishes a curated view of its guides.
Builds use committed Markdown and need no application checkout or credentials.

Imported pages show the exact source revision and import date. Links between
imported guides stay within this site; links to code, specifications and release
evidence point to that revision in the application repository. The “Edit page”
link on an imported guide opens its original source.

## Guidance and evidence

The application repository remains the source of truth for imported operational
guides. These pages are snapshots of a source revision, not a separately qualified
release manual. Use instructions matching the application version you run.
Source-level documentation can include work newer than a published release.

Dated acceptance reports and test totals establish only their recorded revision,
artifacts and environment. They do not verify every later edit or arbitrary
production installations.

## Refresh the imported guides

From the documentation repository, with a clean application checkout alongside it:

```bash
pnpm docs:sync --source ../ratefreak
pnpm verify
```

Review the content changes and `docs-provenance.json` together before committing.
The refresh command updates only the pages listed in `docs-sources.json` plus
architecture decision records. It preserves this page and the other authored
entry pages. Make corrections to imported guides in the application repository,
then refresh; direct edits to those snapshots are replaced on the next import.

## Maintain the site

Use `pnpm dev` for local editing and `pnpm preview` after a production build to
check search. The repository README contains build and deployment configuration.
The application is MIT licensed; provider data and artwork have separate terms.
