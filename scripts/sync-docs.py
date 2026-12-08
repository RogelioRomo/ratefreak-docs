#!/usr/bin/env python3
"""Refresh only manifested Markdown snapshots from a clean RateFreak checkout."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'src/content/docs'


def git(source, *args):
    return subprocess.check_output(['git', '-C', str(source), *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=ROOT.parent / 'ratefreak')
    args = parser.parse_args()
    source = args.source.resolve()
    manifest = json.loads((ROOT / 'docs-sources.json').read_text())
    revision = git(source, 'rev-parse', 'HEAD')
    if git(source, 'status', '--porcelain', '--untracked-files=all'):
        parser.error('Source has changes or untracked files. Commit or stash them before importing a revision-pinned snapshot.')
    tracked = set(git(source, 'ls-tree', '-r', '--name-only', revision).splitlines())

    def read_source(path):
        return subprocess.check_output(['git', '-C', str(source), 'show', f'{revision}:{path}'], text=True)

    pages = list(manifest['pages'])
    adr_prefix = manifest['architectureDirectory'].rstrip('/') + '/'
    for name in sorted(p for p in tracked if p.startswith(adr_prefix) and p.endswith('.md')):
        path = Path(name)
        heading = re.search(r'^# (.+)$', read_source(name), re.M)
        pages.append({
            'source': name,
            'route': 'architecture/' + path.stem,
            'title': heading.group(1) if heading else path.stem,
            'description': 'Recorded RateFreak architecture decision: ' + path.stem,
        })
    provenance_path = ROOT / 'docs-provenance.json'
    previous = json.loads(provenance_path.read_text()) if provenance_path.exists() else {'pages': []}
    old_routes = {p['route'] for p in previous['pages']}
    seen_sources, seen_routes = set(), set()
    for page in pages:
        route = page['route']
        if page['source'] in seen_sources or route in seen_routes:
            raise ValueError('Duplicate source or route: ' + route)
        target = (DOCS / (route + '.md')).resolve()
        if not target.is_relative_to(DOCS.resolve()):
            raise ValueError('Invalid route: ' + route)
        if target.exists() and route not in old_routes:
            raise ValueError('Refusing to overwrite authored page: ' + route)
        seen_sources.add(page['source'])
        seen_routes.add(route)
    routes = {page['source']: page['route'] for page in pages}
    today = datetime.now(timezone.utc).date().isoformat()
    repo = manifest['repository']

    def rewrite(url, source_path):
        parts = urlsplit(url)
        for mutable_ref in ('main', 'HEAD'):
            for kind in ('blob', 'tree'):
                mutable_prefix = f'{repo}/{kind}/{mutable_ref}/'
                if url.startswith(mutable_prefix):
                    return f'{repo}/{kind}/{revision}/' + url[len(mutable_prefix):]
        if parts.scheme or parts.netloc or not parts.path or parts.path.startswith('/'):
            return url
        target = posixpath.normpath(posixpath.join(posixpath.dirname(source_path), unquote(parts.path)))
        suffix = ('?' + parts.query if parts.query else '') + ('#' + parts.fragment if parts.fragment else '')
        if target in routes:
            # Relative URLs work both at / and under any deployment base path.
            from_route = routes[source_path]
            relative = posixpath.relpath(routes[target], from_route)
            return relative + '/' + suffix
        is_directory = any(p.startswith(target.rstrip('/') + '/') for p in tracked)
        if target not in tracked and not is_directory:
            raw = read_source(source_path)
            position = raw.find(url)
            line = raw[:position].count('\n') + 1 if position >= 0 else 1
            missing.add(target)
            return f'{repo}/blob/{revision}/{quote(source_path, safe="/")}#L{line}'
        kind = 'tree' if is_directory else 'blob'
        return f'{repo}/{kind}/{revision}/{quote(target, safe="/")}{suffix}'

    rendered = {}
    for page in pages:
        missing = set()
        text = read_source(page['source'])
        text = re.sub(r'^# .+\n', '', text, count=1).lstrip()
        # Preserve fenced examples literally; rewrite prose Markdown links only.
        chunks = re.split(r'(^```[^\n]*\n[\s\S]*?^```[^\n]*$)', text, flags=re.M)
        for index in range(0, len(chunks), 2):
            chunks[index] = re.sub(
                r'(!?\[[^\]\n]*\]\()([^\s)]+)([^)\n]*\))',
                lambda m: m[1] + rewrite(m[2], page['source']) + m[3], chunks[index])
            chunks[index] = re.sub(
                r'(^\[[^\]\n]+\]:\s*)(\S+)',
                lambda m: m[1] + rewrite(m[2], page['source']), chunks[index], flags=re.M)
        body = ''.join(chunks)
        # Site-owned compatibility notes survive refresh without editing upstream prose.
        if page.get('siteNote'):
            body += '\n\n' + page['siteNote'] + '\n'
        if missing:
            names = ', '.join(f'`{name}`' for name in sorted(missing))
            body += ('\n\n> Source reference note: ' + names + ' is not present at this '
                     'source revision. The affected link opens the originating guide line '
                     'so the historical reference remains visible. Consult current guidance '
                     'before following a retired checklist.\n')
        original = f'{repo}/blob/{revision}/{page["source"]}'
        metadata = '\n'.join(f'{key}: {json.dumps(page[key])}' for key in ('title', 'description'))
        rendered[page['route'] + '.md'] = (
            f'---\n{metadata}\nslug: {json.dumps(page["route"])}\neditUrl: {json.dumps(original)}\n---\n\n'
            f'> Source snapshot: [{page["source"]}]({original}) · '
            f'`{revision[:12]}` · imported {today}. '
            'Commands run from the **application checkout**, unless stated otherwise.\n\n' + body)

    # Refuse to delete anything outside the generated Markdown content directory.
    for old in previous['pages']:
        name = old['route'] + '.md'
        candidate = (DOCS / name).resolve()
        if not candidate.is_relative_to(DOCS.resolve()):
            raise ValueError('Invalid prior import path: ' + name)
        if name not in rendered:
            candidate.unlink(missing_ok=True)
    for name, text in rendered.items():
        path = DOCS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    provenance_path.write_text(json.dumps({
        'repository': repo, 'revision': revision, 'importedOn': today,
        'pages': [{'source': p['source'], 'route': p['route']} for p in pages],
    }, indent=2) + '\n')
    print(f'Imported {len(pages)} pages from {revision[:12]}. Authored entry pages preserved.')


if __name__ == '__main__':
    main()
