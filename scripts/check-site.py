#!/usr/bin/env python3
"""Validate built DE/EN pages, internal targets, metadata and local assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse
import xml.etree.ElementTree as ET

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.tags = []; self.ids = set(); self.headings = []; self.in_h1 = False
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs); self.tags.append((tag, attrs))
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, 'Duplicate ID'
            self.ids.add(attrs['id'])
        if tag == 'h1': self.in_h1 = True; self.headings.append('')
    def handle_endtag(self, tag):
        if tag == 'h1': self.in_h1 = False
    def handle_data(self, text):
        if self.in_h1: self.headings[-1] += text

parser = argparse.ArgumentParser()
parser.add_argument('directory', nargs='?', default='_site')
parser.add_argument('--baseurl', default='')
parser.add_argument('--preview', action='store_true')
args = parser.parse_args()
root = Path(args.directory).resolve()
pages = {p: Page(p) for p in root.rglob('*.html')}
assert pages, 'No HTML pages built'

def target(url, current):
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc: return None
    path = unquote(parsed.path)
    if path.startswith('/'):
        assert path.startswith(args.baseurl + '/'), (current, 'missing baseurl', path)
        result = root / path[len(args.baseurl):].lstrip('/')
    elif path: result = current.parent / path
    else: result = current
    if result.is_dir(): result /= 'index.html'
    assert result.exists(), (current, 'broken link', url)
    if parsed.fragment and result in pages:
        assert unquote(parsed.fragment) in pages[result].ids, (current, 'missing anchor', url)
    return result

for path, page in pages.items():
    relative = path.relative_to(root).as_posix()
    lang = 'en' if relative.startswith('en/') else 'de'
    assert ('html', {'lang': lang}) in page.tags, (relative, 'wrong lang')
    assert len(page.headings) == 1 and page.headings[0].strip(), (relative, 'missing h1')
    assert sum(t == 'main' for t, _ in page.tags) == 1
    canon = [a['href'] for t,a in page.tags if t == 'link' and a.get('rel') == 'canonical']
    route = '/' + relative.removesuffix('index.html')
    assert canon == ['https://apps.mehrwert.tech' + args.baseurl + route], (relative, canon)
    alternates = {a['hreflang']: a['href'] for t,a in page.tags if t == 'link' and 'hreflang' in a}
    assert set(alternates) == {'de','en','x-default'}, relative
    for url in alternates.values(): target(urlsplit(url).path, path)
    description = [a.get('content') for t,a in page.tags if a.get('name') == 'description']
    assert len(description) == 1 and description[0], (relative, 'description')
    legal_draft = relative.removeprefix('en/') in ['bubble/privacy/index.html', 'mywork/privacy/index.html', 'mymoney/privacy/index.html', 'bubble/terms/index.html', 'bubble/provider/index.html']
    robots = [a.get('content') for t,a in page.tags if a.get('name') == 'robots']
    assert bool(robots) == (args.preview or legal_draft or relative.endswith('404.html')), (relative, robots)
    for tag,attrs in page.tags:
        for attr in ['href','src']:
            if attr in attrs: target(attrs[attr], path)
        if tag == 'img':
            assert all(key in attrs for key in ['alt','width','height']), (relative, attrs)
            assert not urlsplit(attrs['src']).netloc, 'Remote image'
        if tag == 'script': assert not urlsplit(attrs.get('src','')).netloc, 'Remote script'
    assert '{{' not in path.read_text() and '{%' not in path.read_text(), 'Unrendered Liquid'
    if not relative.startswith('en/'):
        translated = root/'en'/relative
        assert translated in pages, ('missing translation', relative)
        if relative in ['index.html', 'mywork/index.html', 'mymoney/index.html', 'bubble/index.html']:
            assert page.headings != pages[translated].headings, ('untranslated heading', relative)
for lang in ['', 'en']:
    sitemap = root/lang/'sitemap.xml'
    for loc in ET.parse(sitemap).iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc'):
        assert '404.html' not in loc.text
        assert not any('/bubble/' + kind + '/' in loc.text for kind in ['privacy', 'terms', 'provider'])
        assert not any('/' + app + '/privacy/' in loc.text for app in ['mywork', 'mymoney'])
        target(urlsplit(loc.text).path, root/'index.html')
assert not (root/'docs').exists() and not (root/'scripts').exists()
assert (root/'CNAME').exists() != args.preview
assert not (root/'en/assets').exists(), 'Duplicated assets'
print(f'OK: {len(pages)} pages; DE/EN, links, anchors, assets, SEO, sitemap, preview rules.')
