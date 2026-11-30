#!/usr/bin/env python3
"""Validate local href/src destinations and fragment IDs in production HTML."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids, self.links = set(), []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.add(values['id'])
        for key in ('href', 'src'):
            if values.get(key):
                self.links.append(values[key])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', default='/')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / 'dist'
    pages = {path: Page(path.read_text()) for path in root.rglob('*.html')}
    if not pages:
        parser.error('No built HTML found. Run pnpm build first.')
    errors, count = [], 0
    base = '/' + args.base.strip('/') if args.base.strip('/') else ''
    for source, page in pages.items():
        for link in page.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            path = unquote(parts.path)
            if not path:
                target = source
            elif path.startswith('/'):
                if base and not (path == base or path.startswith(base + '/')):
                    errors.append(f'{source.relative_to(root)}: outside base: {link}')
                    continue
                target = root / path[len(base):].lstrip('/')
            else:
                target = source.parent / path
            target = target.resolve()
            if target.is_dir():
                target /= 'index.html'
            if not target.is_relative_to(root.resolve()) or not target.is_file():
                errors.append(f'{source.relative_to(root)}: missing target: {link}')
            elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
                errors.append(f'{source.relative_to(root)}: missing anchor: {link}')
            count += 1
    if errors:
        print('\n'.join(errors))
        raise SystemExit(1)
    print(f'Checked {count} local links/assets across {len(pages)} HTML pages: all targets and anchors exist.')


if __name__ == '__main__':
    main()
