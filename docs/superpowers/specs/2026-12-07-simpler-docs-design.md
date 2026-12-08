# Simpler RateFreak documentation

## Intent

Help self-hosters complete a task quickly. Match installation commands and order
to the application README. Keep essential prerequisites and data-preservation
steps close to the commands they affect.

## Approach

Chosen with the user: short task pages with linked references. Shortening the
existing combined pages would leave installation mixed with maintenance and
implementation history. Deleting reference material would lose useful details.

## Reader experience

- Install: requirements, download, checksum, extraction, verification, the five
  README operator commands, `/setup`, and a short after-setup checklist.
- Maintenance: separate backup, online upgrade, service status, and recovery tasks.
- Configuration and administration: short task instructions, with specialist
  details linked where needed.
- Home and getting started: a short introduction and direct task links.
- Technical reference: preserve full operational contracts, development details,
  architecture decisions, and release evidence behind clearly labeled links.
- Release notes: keep accurate version-specific changes and known limits.

## Content ownership

Curated task pages belong to this docs repository. Move relevant full imports to
reference routes and update the import manifest so refresh never overwrites the
curated pages. Keep revision-pinned source links for commands and substantive
claims. Preserve existing entry URLs and useful anchors, updating internal links.
Use the application's clean local revision if GitHub is unavailable, and say so.

## Boundaries

No application changes, deployment, theme redesign, or invented operator commands.
Keep installer and image versions matched, secrets private, backups coordinated,
and restore instructions isolated. Specialist operations can link to the full
procedure rather than compressing away a prerequisite.

## Verification

Compare install code blocks with the application README. Run import tests, Astro
checks, production build, and local link validation. Confirm a second import
preserves curated pages. Compare word counts for the main task pages.
