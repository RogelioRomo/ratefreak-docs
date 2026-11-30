---
name: RateFreak Docs
description: A reading interface for installation, operations, and contributor guides.
colors:
  paper: "#f3efe6"
  ink: "#27251f"
  light-body: "#514e47"
  light-divider: "#d8d2c7"
  light-nav: "#efeadf"
  oxblood: "#812d35"
  charcoal: "#1c1b19"
  cream: "#f0e9dc"
  dark-body: "#c0bbb2"
  dark-divider: "#34322e"
  dark-nav: "#252420"
  blue-link: "#c5dafa"
  blue-ink: "#24394e"
typography:
  page-title:
    fontFamily: 'Charter, "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif'
    fontWeight: 650
    fontSize: 2.625rem
    lineHeight: 1.2
    letterSpacing: "-0.025em"
  section-heading:
    fontFamily: 'Charter, "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif'
    fontSize: 2.1875rem
    fontWeight: 650
    lineHeight: 1.3
  body:
    fontFamily: 'ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
    fontSize: 1rem
    lineHeight: 1.75
  inline-code:
    fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace'
    fontSize: 0.8125rem
rounded:
  navigation: 0.25rem
  control: 0.5rem
spacing:
  content-gap: 1rem
  wide-gutter: 1.5rem
components:
  active-chapter-light:
    backgroundColor: "{colors.oxblood}"
    textColor: "{colors.paper}"
    rounded: "{rounded.navigation}"
    padding: "0.3em 0.5rem"
  active-chapter-dark:
    backgroundColor: "{colors.blue-link}"
    textColor: "{colors.blue-ink}"
    rounded: "{rounded.navigation}"
    padding: "0.3em 0.5rem"
  content-link:
    typography: "{typography.body}"
  source-note:
    padding: "0 0 0 1rem"
  search-trigger:
    rounded: "{rounded.control}"
    height: 2.5rem
  next-page:
    rounded: "{rounded.control}"
    padding: "{spacing.content-gap}"
---

# RateFreak Docs

## Overview

A technical field guide for self-hosters and contributors. Serif titles mark changes of subject. Sans-serif instructions, underlined links and a compact chapter tree carry the reader through each task. The same page structure accommodates a three-paragraph introduction and a long operational reference.

## Colors

Paper and charcoal are the reading backgrounds. Ink and cream identify headings, while the body neutrals carry paragraphs. In light mode the header uses a slightly deeper paper tone. In dark mode the header and chapter navigation share a charcoal surface lighter than the article.

Oxblood identifies links and the current chapter in light mode. Their dark-mode equivalents use pale blue. On the filled current-chapter row, the text switches to paper or blue ink. Neutral rules separate table rows, navigation panels and source notes.

## Typography

The title and section-heading sizes above apply on wide screens. At up to 50rem, the page title uses `clamp(2rem, 7vw, 2.75rem)` and balanced wrapping. The wordmark uses the same serif stack and tighter tracking. Third-level headings also use the serif face. Navigation labels, tables and body text use the local system sans. Tables use 90% of the surrounding text size. Paths, commands and revision IDs use the system monospace.

## Layout

The widest layout places an article up to 49rem wide between an 18.75rem chapter sidebar and a page contents rail. The page contents move into an “On this page” disclosure below 72rem. Below 50rem, the chapter tree opens from the header menu and search uses an icon. Narrow pages retain 1rem side gutters. Body paragraphs and list items wrap long tokens, while code and wide tables can scroll within their containers.

## Elevation & Depth

Thin rules separate the header, article and sidebars. Content sits directly on the reading background. Starlight’s pagination shadow gives the next or previous page link a visible edge, and its search dialog uses a backdrop to distinguish the results from the underlying guide.

## Shapes

Small corner radii distinguish chapter selection, search and pagination controls. The favicon uses a paper-colored R on a rounded oxblood square. Article tables and source notes use straight borders.

## Components

- **Chapter tree.** Native disclosures group related guides. A filled, semibold row identifies the current page. Section-level anchors live in the separate page contents.
- **Search.** The header button opens Pagefind. Its wide layout includes a text label and keyboard shortcut. The mobile header uses a magnifier.
- **Article link.** Maintain the underline, its 0.2em offset and the theme accent. Hover uses the heading color. Keyboard focus receives an offset outline.
- **Source note.** Begin imported guides with a block quotation containing the source link, short revision, import date and command context. A thin vertical rule and inline code distinguish it from the first paragraph.
- **Task table.** Use a descriptive task in the first column and a direct guide link in the second. Keep header cells left-aligned unless the data calls for another alignment.
- **Pagination.** The linked destination is larger than the direction label. Preserve the native previous and next semantics and their directional arrows.

## Do's and Don'ts

- Keep the current page identifiable in both themes.
- Keep source provenance visible before the instructions it qualifies.
- Avoid decorative hero imagery on the reading pages.
- Avoid styling prose links like unmarked body text.
