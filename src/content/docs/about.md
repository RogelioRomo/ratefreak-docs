---
title: "About these docs"
description: "Short task guides and full upstream references."
---

Task guides are edited in this documentation repository. Installation follows
the [RateFreak README](../reference/project-readme/).

The [technical reference](../reference/) preserves full application guides with
source revisions. Dated test results apply to their recorded scope.

## Update the docs

From this repository, with a clean RateFreak checkout alongside it:

```bash
pnpm docs:sync --source ../ratefreak
pnpm verify
```

Sync refreshes only the routes in `docs-sources.json` and architecture decisions.
It preserves the short task guides. Review task instructions against the new
source when updating releases.

For local editing, use `pnpm dev`; use `pnpm preview` after building to check search.
