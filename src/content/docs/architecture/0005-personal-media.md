---
title: "ADR 0005: Personal library, ratings and reviews"
description: "Recorded RateFreak architecture decision: 0005-personal-media"
slug: "architecture/0005-personal-media"
editUrl: "https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/adr/0005-personal-media.md"
---

> Source snapshot: [docs/adr/0005-personal-media.md](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/adr/0005-personal-media.md) · `376ecca935dc` · imported 2026-12-08. Commands run from the **application checkout**, unless stated otherwise.

Status: Accepted for Phase 4. Date: 2026-10-29.

User explicitly chose ratings from 0–5 inclusive in 0.5 increments, replacing the
provisional 0–10 scale, and approved recommended private libraries and public
plain-text reviews (one editable review per user/media). Remaining choices were
delegated to the implementer. This decision does not change provider metadata.

Independent tables/services keep tracking, ratings and reviews independently
editable/removable. Tracking statuses planned/in_progress/completed/paused/dropped
are shared across movie/TV; dates explicit and optional, completion >= start.
Public review author omits email; owner-only mutation with session-derived IDs.
Public means readable without login; moderation/private-review workflow deferred.
SQL aggregates over current local ratings avoid counter drift. No persisted
community/provider score mixing. PostgreSQL atomic pair upserts handle concurrent
tracking/rating writes; unique review conflicts return 409.

See docs/specs/personal-media.md and README for input
bounds, pagination, independent lifecycle, deletion, spoiler and security semantics.
