# RateFreak Docs

Independent documentation site for [RateFreak](https://github.com/RogelioRomo/ratefreak),
built with Astro Starlight. Intended for self-hosters and contributors.

## Local development

Requires Node.js 24, pnpm 10 and Python 3 for content refresh/link checks.

```bash
pnpm install --frozen-lockfile
pnpm dev
```

Open the local URL printed by Astro (normally `http://localhost:4321`).

```bash
pnpm verify   # Import regression tests, Astro checks, build and link validation
pnpm preview  # Serve dist/ and try production search
```

Search uses Pagefind and is generated at build time. Use the production preview
to verify search; the development server does not provide its full search index.

## Content ownership

- `src/content/docs/`: short, authored task guides.
- `src/content/docs/reference/`: full upstream snapshots; architecture and release
  notes are also imported.
- `docs-sources.json`: curated source-to-route mappings and optional site-owned
  `siteNote` Markdown appended after imported prose; all ADRs are also imported.
- `docs-provenance.json`: exact application revision and import date.
- `scripts/sync-docs.py`: explicit refresh; never runs during build.
- `src/styles/custom.css`: RateFreak theme tokens and reading typography.
- `docs/superpowers/`: development design and implementation records, not served.

Refresh snapshots from a clean local RateFreak checkout:

```bash
pnpm docs:sync --source ../ratefreak
pnpm verify
```

The source checkout must have no modified or untracked files. The importer reads
committed content, protects authored pages and rejects duplicate routes.
Same-repository `main` evidence links are pinned to the selected revision. If an
upstream guide links to a retired file, the import links to the originating source
line and includes an explicit reference note.

Edit short task guides here; refresh does not overwrite them. Check their commands
against the application README and current operator reference after each release.
Fix full imported guidance in the application repository first. Review source and
provenance changes before committing. Links to unimported evidence are pinned to
the imported revision. Builds work without a sibling RateFreak checkout.

## Static hosting

The production output is `dist/`, suitable for a static host. No hosting account,
Git remote or deployment is configured. When choosing a public origin:

```bash
SITE_URL=https://docs.example.com pnpm build
```

For a host that serves a project subdirectory, configure the same base when
building and previewing:

```bash
SITE_URL=https://example.com BASE_PATH=/ratefreak-docs pnpm build
python3 scripts/check-links.py --base /ratefreak-docs
BASE_PATH=/ratefreak-docs pnpm preview
```

Use a clean rebuild with the deployment settings before uploading `dist/`.
Builds do not read external services or application secrets. Published pages are
current-source snapshots; use application instructions matching your release.

## License

MIT; see [LICENSE](LICENSE). Imported documentation retains the RateFreak
contributors' copyright. Provider metadata/artwork and dependencies retain their
own licenses and terms.
