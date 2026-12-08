---
title: "Catalog and artwork"
description: "Keep catalog uploads private, persistent and backed up."
---

## Artwork storage

Keep artwork on persistent storage outside public/static directories. Downloads
must pass through the API's access checks. Do not expose uploads through a CDN
or static file server.

Custom artwork accepts JPEG, PNG or WebP, up to **5 MiB**. Images are processed
before storage. Monitor free space and upload failures.

For custom deployments, see [storage settings and permissions](../../reference/catalog-and-artwork/#artwork-storage).

## Backups

Back up the database and artwork together with recovery keys. A database-only
backup cannot recover uploaded images. Use [the maintenance procedure](../../self-hosting/maintenance/#back-up).

## Legacy collections

Older field-based collections need a separate migration review. Do not discard
valuable entries or use a test-data reset on production data.

[Legacy cutover procedure](../../reference/catalog-and-artwork/#upgrade-prerequisites).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/docs/custom-catalog-operations.md).

<details>
<summary>Detailed reference sections</summary>

<span id="upgrade-prerequisites"></span>

- [Upgrade prerequisites](../../reference/catalog-and-artwork/#upgrade-prerequisites)

<span id="approved-test-data-cutover-sequence"></span>

- [Approved test-data cutover sequence](../../reference/catalog-and-artwork/#approved-test-data-cutover-sequence)

</details>
