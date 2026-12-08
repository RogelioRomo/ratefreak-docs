---
title: "PWA and mobile"
description: "Installation, offline retry, updates and draft recovery."
---

## Install the app

On your HTTPS instance, use the browser's install option or the app's installation
help. Installed mode uses a standalone window with mobile safe-area spacing.

## Offline behavior

A failed page navigation shows an offline retry screen. Full offline browsing
and queued writes are not supported. Pages, API responses and private artwork
are not cached for offline use.

## Updates and drafts

Service-worker updates wait for an explicit refresh. Save work before refreshing;
other tabs are not reloaded automatically.

Review drafts can be recovered after navigation or reload. They stay in local
browser storage, are scoped to the account and title, and do not sync across devices.

## Mobile navigation

Phones use Home, Catalog, Library, Collections and More. Browsing journeys preserve
submitted filters and restore position within the tab. Ratings support touch
selection of half stars.

Physical iPhone/iPad and Android acceptance remains outstanding.

[Implementation and verification reference](../../reference/pwa/) ·
[v0.1.3 release notes](../../releases/0.1.3/).

[Source instructions](https://github.com/RogelioRomo/ratefreak/blob/376ecca935dc09196ed1690d8c405ee5a662048a/web/README.md).

<details>
<summary>Detailed reference sections</summary>

<span id="approach"></span>

- [Approach](../../reference/pwa/#approach)

<span id="implementation-plan"></span>

- [Implementation plan](../../reference/pwa/#implementation-plan)

<span id="remaining-frontendmobile-plan"></span>

- [Remaining frontend/mobile plan](../../reference/pwa/#remaining-frontendmobile-plan)

<span id="1-mobile-navigation-and-return-journeys"></span>

- [1. Mobile navigation and return journeys](../../reference/pwa/#1-mobile-navigation-and-return-journeys)

<span id="2-not-found-pages-loading-states-and-skeletons"></span>

- [2. Not-found pages, loading states and skeletons](../../reference/pwa/#2-not-found-pages-loading-states-and-skeletons)

<span id="3-draft-recovery-and-installed-device-acceptance"></span>

- [3. Draft recovery and installed-device acceptance](../../reference/pwa/#3-draft-recovery-and-installed-device-acceptance)

<span id="verification--2026-12-03"></span>

- [Verification — 2026-12-03](../../reference/pwa/#verification--2026-12-03)

<span id="loading404-implementation-verification--2026-12-03"></span>

- [Loading/404 implementation verification — 2026-12-03](../../reference/pwa/#loading404-implementation-verification--2026-12-03)

<span id="mobile-navigation-implementation--2026-12-03"></span>

- [Mobile navigation implementation — 2026-12-03](../../reference/pwa/#mobile-navigation-implementation--2026-12-03)

<span id="verification"></span>

- [Verification](../../reference/pwa/#verification)

<span id="review-draft-recovery--2026-12-03"></span>

- [Review draft recovery — 2026-12-03](../../reference/pwa/#review-draft-recovery--2026-12-03)

<span id="half-star-touch-accuracy--2026-12-03"></span>

- [Half-star touch accuracy — 2026-12-03](../../reference/pwa/#half-star-touch-accuracy--2026-12-03)

</details>
