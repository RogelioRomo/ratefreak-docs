# Simpler Docs Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans to implement task by task.

**Goal:** Replace long entry guides with short tasks matching the application README.
**Architecture:** Authored task pages link to revision-pinned imports under reference/.
**Tech Stack:** Astro Starlight, Markdown, existing Python importer.
**Spec:** ../specs/2026-12-07-simpler-docs-design.md

## Global Constraints

- No application changes or deployment.
- Keep installer commands identical to the README and essential recovery prerequisites explicit.
- Preserve curated pages on sync and keep existing URLs useful.

## Review Focus

- Future imports must preserve curated pages: compare hashes before and after sync.
- Historical fragment links must resolve: production link checker.
- Install instructions must match source: compare fenced shell blocks against README.
- Online upgrades must acquire release images instead of building from source: review commands against online upgrade contract.
- Recovery requires exact images and independent policies: link full procedure rather than invent a shortened restore command.

### Task 1: Move long imports into reference routes

**Files:** docs-sources.json, docs-provenance.json, src/content/docs/reference/.
**Interfaces:** Manifest routes drive importer link rewriting; authored routes are removed from provenance ownership.

- [x] Move full self-hosting, provider, operation, web and PWA imports to reference/.
- [x] Sync and confirm the imported links use reference routes.
- [x] Preserve all retired self-hosting anchors on the authored installation page using links to the corresponding full reference section.

### Task 2: Write short task pages and navigation

**Files:** src/content/docs/{index,getting-started,about}.md, self-hosting/, operations/, configuration/, development/, astro.config.mjs, README.md.
**Interfaces:** Existing public entry routes stay authored; reference routes contain full imported guidance.

- [x] Write README-matching installation, after-setup steps and separate maintenance page.
- [x] Shorten configuration, administration, web/PWA and entry pages; link detailed contracts.
- [x] Replace duplicate quick start with a short pointer and AI-prompt link.
- [x] Group the sidebar around tasks and collapse technical references.
- [x] Document import ownership in README and About.

### Task 3: Verify

- [x] Compare installation code blocks with source README.
- [x] Hash curated pages, run sync again, and confirm hashes unchanged.
- [x] Run pnpm verify and git diff --check; expect success.
- [x] Compare main task-page word counts and report the reduction.

## Results

- Install reduced from 6,266 to about 380 visible words; README command blocks match.
- Repeated sync preserved all 18 curated pages.
- Fresh review found no material issues.
- Ruling: continued in the existing workspace to preserve the earlier authorized,
  uncommitted documentation refresh; no branch or application changes.
