---
title: "ADR 0002: Provisional product defaults"
description: "Recorded RateFreak architecture decision: 0002-provisional-product-defaults"
slug: "architecture/0002-provisional-product-defaults"
editUrl: "https://github.com/RogelioRomo/ratefreak/blob/36cf05a467981485d14736a764ac38379baf695c/docs/adr/0002-provisional-product-defaults.md"
---

> Source snapshot: [docs/adr/0002-provisional-product-defaults.md](https://github.com/RogelioRomo/ratefreak/blob/36cf05a467981485d14736a764ac38379baf695c/docs/adr/0002-provisional-product-defaults.md) · `36cf05a46798` · imported 2026-11-30. Commands run from the **application checkout**, unless stated otherwise.

Status: Proposed defaults, not individually confirmed product requirements.
Date: 2026-10-28. Revisit before the phase that implements each rule.

- Canonical types: movie, TV series, album, video game, book. Movie/TV first.
  Seasons, episodes and album editions are deferred until explicitly modeled.
- Ratings: superseded by approved Phase 4 decision in ADR 0005: 0–5 inclusive
  in 0.5 increments; no row means unrated.
- One editable review per user/media pair (approved in Phase 4; see ADR 0005).
- Authenticated users may import, subject to rate limits; moderators correct catalog data.
- Collections permit mixed media and custom entries; public/private, default private.
  Owner-only editing; approved Phase 5 rules prohibit duplicate canonical media per
  collection and require fresh impact preview/confirmation for permanent field deletion
  (see ADR 0006).
- Store external artwork references; copying/proxying requires licensing review.
- TMDB first, in Phase 3; no provider credentials or adapters in the foundation.

These rules do not block Phase 1 because it creates no business tables or routes.
