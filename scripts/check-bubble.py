#!/usr/bin/env python3
"""Bubble release-state and ordering checks; run after check-site.py."""
from pathlib import Path
from html.parser import HTMLParser
import sys

class Document(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.links=[]; self.text=[]; self.titles=[]; self.in_title=False
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='a': self.links.append(attrs.get('href',''))
        if tag=='title': self.in_title=True
    def handle_endtag(self, tag):
        if tag=='title': self.in_title=False
    def handle_data(self, data):
        self.text.append(data)
        if self.in_title:self.titles.append(data)

root=Path(sys.argv[1] if len(sys.argv)>1 else '_site')
for prefix, title, status in [('', 'Bubble für macOS – Schützt, was dir wichtig ist', 'Der Download ist hier noch nicht verfügbar.'),('en/', 'Bubble for macOS – Protects what matters to you', 'A download is not available here yet.')]:
    home=Document(root/prefix/'index.html')
    # Each navigation has a direct product link and an overview link per app.
    links=[url.rstrip('/').split('/')[-1] for url in home.links if url.rstrip('/').split('/')[-1] in ['bubble','mywork','mymoney']]
    assert links==['bubble','bubble','mywork','mywork','mymoney','mymoney']*2+['bubble','mywork','mymoney'], (prefix,links)
    product=Document(root/prefix/'bubble/index.html')
    text=' '.join(product.text)
    assert product.titles==[title]
    assert status in text
    assert '#download' in product.links and '#schutz' in product.links
    assert 'filter' not in text.lower(), 'Bubble copy says blocking, not filtering'
    assert not any('apps.apple.com' in url for url in product.links), 'Unconfirmed store CTA'
    assert not (root/prefix/'new-app').exists(), 'Old announcement still built'
    assert 'iOS' in text and 'iPadOS' in text
    for kind in ['privacy','terms','support']:
        assert any(url.endswith('/bubble/'+kind+'/') for url in product.links), kind
    # Bubble's provider information is the mehr.wert imprint on the corporate site.
    assert any(url.startswith('https://mehrwert.tech/') and 'imprint' in url for url in product.links), 'provider'
print('OK: Bubble first in desktop/mobile navigation and portfolio; DE/EN SEO, download state and legal links.')
