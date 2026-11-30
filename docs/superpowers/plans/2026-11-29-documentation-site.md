# RateFreak Documentation Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create an independent, useful local documentation site for RateFreak.

**Architecture:** Astro Starlight statically renders authored entry pages and
committed imports of current application guides. A Python refresh command rewrites
links to local imported pages or revision-pinned application source.

**Tech Stack:** Node 24, pnpm 10, Astro, Starlight, Python 3.

**Spec:** `docs/superpowers/specs/2026-11-29-documentation-site-design.md`

## Global Constraints

- Keep the application repository unchanged.
- Create a local independent repository; no remote or publication.
- Preserve guide content and caveats; disclose source revision and snapshot date.
- Builds must work without the application checkout.

## Review Focus

- Imported cross-links must resolve after moving into a separate repository.
- Links to unimported evidence must retain an exact source revision.
- Search must work in production output, including a configured base path.
- Mobile navigation, long code blocks and both themes must remain usable.
- Refreshes must preserve authored pages and never leave obsolete imported pages.

### Task 1: Deliver the standalone documentation site

**Files:** `package.json`, `astro.config.mjs`, `src/content.config.ts`,
`src/styles/custom.css`, `src/content/docs/**`, `public/favicon.svg`,
`scripts/sync-docs.py`, `scripts/check-links.py`, `docs-sources.json`,
`README.md`, `LICENSE`, `.gitignore`.

**Interfaces:** `pnpm dev`, `pnpm check`, `pnpm build`, `pnpm verify`,
`pnpm docs:sync --source ../ratefreak`.

- [x] Create config, authored entry pages and documentation import manifest.
- [x] Implement explicit imports with provenance and local/source link rewriting.
- [x] Install compatible pinned dependencies and produce pnpm lockfile.
- [x] Run `pnpm verify`; expect typecheck, build and local link validation to pass.
- [x] Preview representative pages and production search, desktop/mobile, light/dark.
- [x] Copy verified work to the authorized sibling destination and initialize Git.

## Execution decisions

Execute inline: the user authorized handling remaining decisions. The requested
new repository provides isolation. Documentation/configuration verification uses
the actual generated output; application backend/frontend tests are out of scope.

## Results

Completed all steps. Four import regression tests, Astro checks, root build
and 2,985 local references pass. Subdirectory build and desktop/mobile browser
checks pass in both themes. Fresh review: ship, including the importer fixes.
The initial commit belongs to the independent local repository; no remote set.
