"""Checks the generated site: internal links, headings, titles and image alt text."""
import pathlib, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path, self.h1, self.title, self.lang = path, 0, False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.h1 += tag == 'h1'
        self.title |= tag == 'title'
        self.lang |= tag == 'html' and bool(a.get('lang'))
        if tag == 'img' and 'alt' not in a:
            errors.append(f'{self.path}: image without alt')
        link = a.get('href') or a.get('src') or ''
        if link.startswith('/') and not link.startswith('//'):
            target = ROOT / urlsplit(link).path.lstrip('/')
            if link.split('?')[0].split('#')[0].endswith('/'):
                target /= 'index.html'
            if not target.is_file():
                errors.append(f'{self.path}: broken link {link}')


pages = sorted((ROOT / 'demos').rglob('*.html'))
for f in pages:
    page = Page(f.relative_to(ROOT))
    page.feed(f.read_text(encoding='utf-8'))
    if page.h1 != 1:
        errors.append(f'{page.path}: {page.h1} h1 elements')
    if not page.title or not page.lang:
        errors.append(f'{page.path}: missing title or lang')

print('\n'.join(errors) or f'OK: {len(pages)} pages checked')
sys.exit(bool(errors))
