#!/usr/bin/env python3
"""Check generated navigation, fragments, assets and public disclosure boundaries."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import yaml
import hashlib

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'dist'

class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.ids=set();self.h1=0;self.errors=[];self.base_href=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='base':self.base_href=a.get('href')
        if 'id' in a:
            if a['id'] in self.ids:self.errors.append('Duplicate ID '+a['id'])
            self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='img' and not a.get('alt'):self.errors.append('Image without descriptive alt')
        if tag in ['a','link','script','img']:
            name='src' if tag in ['script','img'] else 'href'
            if a.get(name):self.links.append(a[name])

pages={}
for f in OUT.rglob('*.html'):
    if f.name.startswith('__'):continue
    p=Page();p.feed(f.read_text());pages[f.resolve()]=p

errors=[];count=0
base=yaml.safe_load((ROOT/'content/deployment.yaml').read_text())['base_path']
error_html=(OUT/'404.html').read_text()
if pages[(OUT/'404.html').resolve()].base_href!=base:errors.append('404 base does not match deployment path')
for path,page in pages.items():
    errors.extend(str(path.relative_to(OUT))+': '+x for x in page.errors)
    if page.h1!=1:errors.append(str(path)+': expected one h1')
    for href in page.links:
        u=urlsplit(href)
        if path.name=='404.html' and not u.scheme and not u.netloc:
            from urllib.parse import urljoin
            resolved=urljoin('https://example.invalid'+base,href)
            if not urlsplit(resolved).path.startswith(base):errors.append('404 escapes configured project path: '+href)
        if u.scheme or u.netloc:continue
        count+=1
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        if target.is_dir():target=target/'index.html'
        if not target.exists():errors.append(str(path.relative_to(OUT))+': missing '+href)
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(str(path.relative_to(OUT))+': missing fragment '+href)

text='\n'.join(f.read_text() for f in OUT.rglob('*') if f.is_file() and f.suffix in ['.html','.css','.js','.svg'])
for pattern in [r'\bB\d{8}\b',r'\(\d{3}\)\s*\d{3}[- .]\d{4}']:
    if re.search(pattern,text):errors.append('Potential private identifier in public page source')
approved_review_summary='Voltage-glitch attacks on embedded AI accelerators. Co-first author, under review.'
profile=yaml.safe_load((ROOT/'content/profile.yaml').read_text())
if profile['under_review']!=approved_review_summary:errors.append('Under-review summary differs from approved public wording')
for path in OUT.rglob('*'):
    if path.suffix in ['.zip','.docx','.pptx']:errors.append('Private/source archive in public output: '+path.name)
if not (OUT/'assets/Samruddhi_Deshpande_CV.pdf').exists():errors.append('Missing public CV')
source_cv=ROOT/'site/assets/Samruddhi_Deshpande_CV.pdf'
if hashlib.sha256(source_cv.read_bytes()).digest()!=hashlib.sha256((OUT/'assets/Samruddhi_Deshpande_CV.pdf').read_bytes()).digest():errors.append('Supplied CV was changed during build')
for removed in ['Build it. Test it.','Learning goes','Backend contribution','reliable-transfer/','figma.com/proto/']:
    if removed.lower() in text.lower():errors.append('Removed content remains: '+removed)
if (OUT/'projects/reliable-transfer').exists():errors.append('Removed project page remains')
if not (OUT/'assets/FRI_Strike_Zone_Poster.pdf').is_file():errors.append('Missing FRI poster download')
for path,page in pages.items():
    if 'contact' not in page.ids:errors.append('Missing contact section: '+str(path))
    content=path.read_text()
    if 'Connect on LinkedIn' not in content:errors.append('Missing contact LinkedIn link: '+str(path))


def luminance(h):
    rgb=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return sum(v*w for v,w in zip([x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb],[.2126,.7152,.0722]))
ratios=[]
for foreground in ['142d4e','334d68']:
    for background in (['d6e7f4','e5f0f8','bdd5e7','f28c28'] if foreground=='142d4e' else ['d6e7f4','e5f0f8','bdd5e7']):
        a,b=sorted([luminance(foreground),luminance(background)])
        ratio=(b+.05)/(a+.05);ratios.append(ratio)
        if ratio<4.5:errors.append(f'Contrast {foreground} on {background}: {ratio:.2f}')
if errors:
    print('\n'.join(errors));raise SystemExit(1)
print(f'PASS: {len(pages)} HTML pages; {count} local links, fragments and assets; alt text; public disclosure scan; palette contrast minimum {min(ratios):.2f}:1.')
