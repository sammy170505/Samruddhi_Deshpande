#!/usr/bin/env python3
"""Build the approved academic portfolio for GitHub Pages."""
from pathlib import Path
import hashlib
from bs4 import BeautifulSoup
import editorial_layout
import editorial_content

ROOT=Path(__file__).resolve().parents[1]
b=editorial_layout.b

def build():
    editorial_content.apply(b,ROOT)
    b.build()
    home=BeautifulSoup((ROOT/'site/home.html').read_text(),'html.parser')
    home.select_one('footer').replace_with(BeautifulSoup(editorial_content.contact_markup(b.P,'home'),'html.parser'))
    (ROOT/'dist/index.html').write_text(str(home))
    for path in (ROOT/'dist').rglob('*.html'):
        soup=BeautifulSoup(path.read_text(),'html.parser')
        for note in soup.select('.note,.review-note'):note.decompose()
        for element in soup.select('link[rel=stylesheet],script[src]'):
            attribute='href' if element.name=='link' else 'src'
            url=element[attribute].split('?')[0]
            if url.startswith(('http:','https:','data:')):continue
            asset=(path.parent/url).resolve()
            # The 404 document resolves references from the configured project root.
            if path.name=='404.html':asset=(ROOT/'dist'/url).resolve()
            if asset.is_file():
                element[attribute]=url+'?v='+hashlib.sha256(asset.read_bytes()).hexdigest()[:12]
        path.write_text(str(soup))

if __name__=='__main__':build()
