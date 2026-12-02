#!/usr/bin/env python3
"""Build a portable, static academic website and its curated public CV."""
from pathlib import Path
import html
import json
import shutil
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
P = yaml.safe_load((ROOT / 'content/profile.yaml').read_text())
PROJECTS = yaml.safe_load((ROOT / 'content/projects.yaml').read_text())
MENTIONS = yaml.safe_load((ROOT / 'content/mentions.yaml').read_text())
EXP = yaml.safe_load((ROOT / 'content/experience.yaml').read_text())
BY_SLUG = {p['slug']: p for p in PROJECTS}
ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NAV = [('research/', 'Research'), ('publications/', 'Publications'), ('projects/', 'Projects'), ('experience/', 'Experience'), ('mentions/', 'Mentions'), ('about/', 'About')]

def e(value):
    return html.escape(str(value), quote=True)

def link(url, label, cls='text-link', arrow=True):
    return f'<a class="{cls}" href="{e(url)}">{e(label)}{ARROW if arrow else ""}</a>'

def image(root, name, alt, eager=False, cls=''):
    from PIL import Image
    path = ROOT / 'site/assets' / name
    if path.suffix == '.svg':
        width, height = 960, 480
    else:
        with Image.open(path) as im:
            width, height = im.size
    return f'<img class="{cls}" src="{root}assets/{e(name)}" alt="{e(alt)}" width="{width}" height="{height}" loading="{"eager" if eager else "lazy"}" decoding="async" {"fetchpriority=high" if eager else ""}>'

def figure(root, name, alt, caption, cls='', eager=False):
    return f'<figure class="{cls}"><a href="{root}assets/{name}" aria-label="{e(alt)} — open full-size image">{image(root,name,alt,eager)}</a><figcaption>{e(caption)}</figcaption></figure>'

def shell(route, title, description, body):
    root = '../' * len([part for part in route.split('/') if part])
    nav = ''.join(f'<a href="{root}{path}" {"aria-current=page" if route == path else ""}>{label}</a>' for path,label in NAV)
    if route.startswith('projects/') and route != 'projects/':
        nav = nav.replace(f'href="{root}projects/" ', f'href="{root}projects/" aria-current="true" ')
    footer = f'''<footer class="site-footer"><div class="wrap"><div class="footer-top"><div><h2>Let’s talk.</h2><p>{link('mailto:'+P['email'],P['email'],arrow=False)}</p></div><div><div class="footer-links">{link(P['github'],'GitHub',arrow=False)}{link(P['linkedin'],'LinkedIn',arrow=False)}{link(root+'assets/Samruddhi_Deshpande_CV.pdf','Public CV (PDF)',arrow=False)}</div><div class="footer-links">{link(root+'teaching/','Teaching & service',arrow=False)}{link(root+'mentions/','Mentions',arrow=False)}</div></div></div><div class="footer-bottom"><span>Samruddhi (Sammy) Deshpande · Binghamton, NY</span><a href="#top">Back to top</a></div></div></footer>'''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#d6e7f4"><title>{e(title)} · Sammy Deshpande</title><meta name="description" content="{e(description)}"><meta property="og:title" content="{e(title)} · Sammy Deshpande"><meta property="og:description" content="{e(description)}"><meta property="og:type" content="website"><link rel="icon" type="image/svg+xml" href="{root}assets/favicon.svg"><link rel="preload" href="{root}assets/noto-sans-regular.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="{root}assets/site.css"><script src="{root}assets/site.js" defer></script></head>
<body id="top"><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="wrap header-inner"><a href="{root or './'}" class="brand" aria-label="Sammy — home">Sammy<span class="brand-dot" aria-hidden="true"></span></a><button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false"><span>Menu</span><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.6"/></svg></button><nav id="site-nav" class="site-nav" aria-label="Main navigation">{nav}<a class="nav-cv" href="{root}assets/Samruddhi_Deshpande_CV.pdf">CV <span class="sr-only">PDF</span></a></nav></div></header><main id="main" class="wrap">{body}</main>{footer}</body></html>'''

def save(route, title, description, body):
    path = OUT / route / 'index.html'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(shell(route, title, description, body))

def intro(title, text):
    return f'<header class="page-intro"><h1>{e(title)}</h1><p>{e(text)}</p></header>'

def project_link(slug, label='Read the story', root=''):
    return link(f'{root}projects/{slug}/', label)

def publication_preview(root=''):
    return f'''<article class="publication-preview"><h3>Hardware & embedded security</h3><p>{e(P['under_review'])}</p></article><article class="publication-preview"><h3>{link(root+'publications/','Learning Through Competition',arrow=False)}</h3><p>A retrospective on our 2026 MITRE eCTF experience.</p><p class="small">Accepted · CISSE 2026 · Co-first author</p>{link(root+'publications/','Authors & publication details')}</article>'''

def home():
    return f'''<section class="hero" aria-labelledby="home-title"><div><h1 id="home-title">Samruddhi<span>(Sammy) Deshpande</span></h1><p class="lead">{e(P['intro'])}</p><p class="degree">{e(P['degree'])}<br>{e(P['graduation'])}</p><div class="actions">{link('assets/Samruddhi_Deshpande_CV.pdf','View my CV (PDF)','button')}{link('mailto:'+P['email'],'Say hello')}</div></div>{figure('', 'portrait.webp', 'Sammy Deshpande in a red shirt', 'Samruddhi, but you can call me Sammy.', 'portrait-frame', True)}</section>
<section class="section research-overview" aria-labelledby="research-home"><div><h2 id="research-home">Research &<br>publications</h2><p>Understanding what systems trust, and what happens when those assumptions fail.</p>{link('research/','Explore my research')}</div><div>{publication_preview()}</div></section>
<section class="section" aria-labelledby="selected-home"><div class="section-head"><h2 id="selected-home">Security, in practice.</h2>{link('projects/','All projects')}</div><article class="feature-work"><a class="photo" href="projects/ectf-2026/">{image('','ectf-2026.webp','Binghamton’s 2026 eCTF team')}</a><div><p class="context">MITRE eCTF 2026 · Co-lead</p><h3>Build it. Test it.<br>Learn from both.</h3><p>Secure file-storage firmware, protocol analysis, and a team that placed 13th internationally and first in New York.</p>{project_link('ectf-2026')}</div></article><div class="work-shortlist"><article><h3>AWS Shadow Roles</h3><p>A controlled study of how model code inherits cloud permissions, and how to reduce the exposed access.</p>{project_link('shadow-roles')}</article><article><h3>ProVJoes · BT2</h3><p>Keeping services reachable, following suspicious traffic, and sharing evidence across a blue team.</p>{project_link('provjoes')}</article></div></section>
<section class="section teaching-strip" aria-labelledby="teaching-home"><div><h2 id="teaching-home">Learning goes<br>both ways.</h2>{link('teaching/','Teaching & service')}</div><div class="roles"><article><h3>CTF Club co-lead</h3><p>I teach security through hands-on work with firmware, tools and real design decisions.</p></article><article><h3>Mentoring & outreach</h3><p>From first-year research to Girls Who Code, I help students turn questions into things they can build.</p></article></div></section>
<section class="section" aria-labelledby="building-home"><div class="section-head"><h2 id="building-home">A few other things I’ve built.</h2>{link('projects/','Explore the projects')}</div><div class="app-row"><article><a href="projects/vibecheck/">{image('','vibecheck-team.webp','VibeCheck team at Cornell')}</a><div><h3>{link('projects/vibecheck/','VibeCheck',arrow=False)}</h3><p>Backend and authentication for a playful emotional check-in prototype at BigRedHacks.</p></div></article><article><a href="projects/soapbox/">{image('','donation-flow.svg','Donation platform workflow diagram')}</a><div><h3>{link('projects/soapbox/','Building in Cape Town',arrow=False)}</h3><p>Full-stack donation services and multi-currency flows during my Soapbox SA internship.</p></div></article></div></section>
<section class="section about-preview" aria-labelledby="about-home">{figure('','candid.webp','Sammy on a boat with Table Mountain behind her','A different view, in Cape Town.','candid-frame')}<div><h2 id="about-home">A little more about me.</h2><p class="measure">I’m a computer science master’s student at Binghamton. Alongside research, I co-lead our CTF club, mentor students and introduce prospective students to campus as a senior tour guide.</p><p>Research, teaching and building things with people are the threads that connect my work.</p>{link('about/','Meet Sammy')}</div></section>'''

def research():
    return intro('Research','Hardware security, embedded systems, and AI on devices.')+f'''<div class="page-body"><section class="two-column"><div><h2>Hardware & embedded security</h2></div><div class="measure"><p>{e(P['under_review'])}</p></div></section><section class="two-column"><div><h2>Security through competition</h2></div><div class="measure"><p>MITRE eCTF has been a place to connect secure-design decisions to implementation and adversarial analysis. In 2026, I co-led Bing NonceSense, working on embedded file-storage firmware, protocol checks and exploit tooling.</p><p>Our accepted CISSE paper reflects on the educational experience of the season, including what competition reveals about security practice and teamwork.</p><div class="inline-links">{project_link('ectf-2026','eCTF 2026 story','../')}{link('../publications/','Publication details')}</div></div></section><section class="two-column"><div><h2>Earlier research</h2><p class="muted">First-year Research Immersion<br>2022–2023</p></div><div class="measure"><h3>Automatic Strike Zone Detection</h3><p>Working with a seven-member team and faculty mentor Umur Ciftci, I explored baseball video analysis through object detection, batter keypoints and perspective transformations.</p><p>I collected and annotated training images, fine-tuned a detector, and helped present our proposal and final research posters.</p>{figure('../','strike-zone.webp','Baseball pose-estimation frame from our FRI poster','Pose-estimation example from the final FRI poster, 2023.')}<div class="actions">{project_link('strike-zone','Read the research story','../')}</div></div></section></div>'''

def publications():
    pub=P['publication']
    return intro('Publications','Papers and research presentations.')+f'''<div class="page-body"><section><h2>Accepted paper</h2><article class="measure"><h3>{e(pub['title'])}</h3><p class="pub-authors"><strong>Samruddhi Deshpande*</strong>, Pratik Kamble*, Arianna Carchi, and Aravind Prakash.</p><p>{e(pub['venue'])}.</p><p class="small">*Co-first authors with equal contribution.</p><p>This retrospective examines our 2026 embedded-security competition experience and the lessons it offers for learning security through implementation and adversarial testing.</p><div class="story-links">{link(pub['url'],'Official listing & abstract')}{project_link('ectf-2026','Related competition work','../')}</div></article></section><section><h2>Under review</h2><p class="measure">{e(P['under_review'])}</p></section><section><h2>Poster presentations</h2><div class="measure"><p>Hannah Apenteng, Ameil Cherisme, <strong>Samruddhi Deshpande</strong>, Scott Gersten, Brianna Jules, Cody Musial, and Ethan Wofse.</p><ul class="reading-list"><li><h3>Automatic Strike Zone Detection in Baseball</h3><p>Final research poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2023.</p></li><li><h3>Strikezone Detection Based on a CNN</h3><p>Research proposal poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2022.</p></li></ul><div class="actions">{project_link('strike-zone','Research context & figures','../')}</div></div></section></div>'''

def projects():
    filters=''.join(f'<button class="filter" type="button" data-filter="{c}" aria-pressed="{"true" if c=="All" else "false"}">{c}</button>' for c in ['All','Security','Vision','Systems','Apps'])
    rows=[]
    for p in PROJECTS:
        diagram=' diagram' if p['image'].endswith('.svg') else ''
        rows.append(f'''<li class="project-row{diagram}" data-category="{p['category']}"><a class="project-image" href="{p['slug']}/">{image('../',p['image'],p['alt'])}</a><div><p class="context">{e(p['category'])} · {e(p['period'])}</p><h2>{link(p['slug']+'/',p['title'],arrow=False)}</h2><p>{e(p['summary'])}</p><p class="context">{e(p['role'])}</p>{link(p['slug']+'/','Read the story')}</div></li>''')
    return intro('Projects','Research, security competitions, systems and a few apps. Each story explains what I worked on and what the evidence shows.')+f'<div class="page-body"><div class="filters" role="group" aria-label="Filter projects by category">{filters}</div><p id="result-count" class="result-count" aria-live="polite" aria-atomic="true">Showing all {len(PROJECTS)} projects.</p><ul class="project-list">{"".join(rows)}</ul></div>'

def story(p):
    root='../../'
    sections=''.join(f'<section id="section-{i}"><h2>{e(s["heading"])}</h2>'+''.join(f'<p>{e(t)}</p>' for t in s['paragraphs'])+'</section>' for i,s in enumerate(p['sections']))
    side=''.join(f'<li><a href="#section-{i}">{e(s["heading"])}</a></li>' for i,s in enumerate(p['sections']))
    supporting=p.get('supporting')
    if supporting:
        sections+=figure(root,supporting['image'],supporting['alt'],supporting['caption'])
    if p['links']:
        sections+='<section><h2>Links & evidence</h2><div class="story-links">'+''.join(link(x['url'],x['label']) for x in p['links'])+'</div></section>'
    next_p=PROJECTS[(PROJECTS.index(p)+1)%len(PROJECTS)]
    return f'''<article class="page-body"><header class="story-intro"><p class="breadcrumb"><a href="../">All projects</a></p><h1>{e(p['title'])}</h1><p class="context">{e(p['role'])}<br>{e(p['period'])}</p><p class="lead">{e(p['intro'])}</p></header>{figure(root,p['image'],p['alt'],p['caption'],'story-cover'+(' diagram' if p['image'].endswith('.svg') else ''),True)}<div class="story-columns"><nav class="story-sidebar" aria-label="On this page"><h2>In this story</h2><ul>{side}</ul></nav><div class="story-copy">{sections}</div></div><div class="story-bottom">{link('../','Back to all projects')}{link('../'+next_p['slug']+'/',next_p['title'])}</div></article>'''

def experience_items(items, root='../'):
    result=[]
    for x in items:
        more=f'<p>{e(x["extra"])}</p>' if x.get('extra') else ''
        action=link(root+x['link'],x['label']) if x.get('link') else ''
        result.append(f'<article class="experience-item"><p class="date">{e(x["date"])}</p><div><h3>{e(x["title"])}</h3><p class="role">{e(x["role"])}</p><p>{e(x["text"])}</p>{more}{action}</div></article>')
    return ''.join(result)

def experience():
    return intro('Experience','Building systems, working with teams, and helping people find their place in computing.')+f'''<div class="page-body"><section><h2>Professional & campus work</h2>{experience_items(EXP['professional'])}</section><section><div class="section-head"><h2>Competitions</h2>{link('../projects/','Project stories')}</div><div class="work-shortlist"><article><h3>MITRE eCTF</h3><p>Co-lead in 2026; red team member in 2025. Two seasons of embedded security, firmware analysis and teamwork.</p><div class="inline-links">{project_link('ectf-2026','2026 season','../')}{project_link('ectf-2025','2025 season','../')}</div></article><article><h3>ProVJoes</h3><p>Blue team member, BT2 · October 2025. Service availability, DNS analysis and shared incident evidence.</p>{project_link('provjoes','BT2 story','../')}</article></div></section><section><h2>Teaching & service</h2><p class="measure">My teaching includes the CTF club, first-year research mentoring and Girls Who Code. I also contribute through academic review service and campus leadership.</p>{link('../teaching/','Teaching & service details')}</section><section><h2>Honors & support</h2><ul class="measure">{''.join('<li>'+e(a)+'</li>' for a in EXP['awards'])}</ul></section></div>'''

def teaching():
    return intro('Teaching & service','Hands-on learning, patient troubleshooting, and room for students to ask their own questions.')+f'''<div class="page-body"><section><h2>Teaching & mentoring</h2>{experience_items(EXP['teaching'])}</section><section><h2>Academic & professional service</h2>{experience_items(EXP['service'])}</section><section class="measure"><h2>Connected to practice</h2><p>Competition work gives me concrete examples for teaching secure design. Mentoring gives me a reason to explain those decisions clearly, from the first protocol sketch to the checks inside an implementation.</p>{project_link('ectf-2026','Where the examples come from','../')}</section></div>'''

def about():
    education=''.join(f'<li><strong>{e(x["title"])}</strong>{e(x["institution"])}<br><span class="muted">{e(x["details"])}<br>{e(x["date"])}</span></li>' for x in EXP['education'])
    return intro('Hi, I’m Sammy.','A researcher, builder, mentor, and familiar face on Binghamton’s campus.')+f'''<div class="page-body"><section class="about-layout"><div class="measure"><p>I’m Samruddhi Deshpande, a computer science master’s student at Binghamton University. My interests sit in hardware security, embedded systems and the security of AI on devices.</p><p>I like work that lets me connect an idea to something I can test: a protocol, an implementation, a classroom exercise, or a system built with a team.</p><p>That has taken me from computer-vision research to embedded-security competitions, and from a software engineering internship in Cape Town to mentoring students back at Binghamton.</p><p>On campus, I also work as a senior tour guide. It is another chance to make an unfamiliar place feel a little more approachable.</p><div class="actions">{link('mailto:'+P['email'],'Say hello','button')}{link('../experience/','My experience')}</div></div>{figure('../','candid.webp','Sammy on a boat in Cape Town with Table Mountain in the background','Cape Town, South Africa.','candid-frame',True)}</section><section class="two-column"><h2>Education</h2><ul class="education-list">{education}</ul></section><section class="two-column"><h2>Teaching & community</h2><div class="measure"><p>I co-lead Binghamton’s CTF club and have taught through Girls Who Code and mentored in the First-year Research Immersion program. I have also supported students through orientation and professional-development workshops.</p>{link('../teaching/','Teaching & service')}</div></section><section class="two-column"><h2>Elsewhere</h2><div><div class="inline-links">{link(P['github'],'GitHub')}{link(P['linkedin'],'LinkedIn')}{link('../mentions/','Mentions')}</div><p class="muted small" style="margin-top:1rem">For my academic background and selected work, download the public CV.</p>{link('../assets/Samruddhi_Deshpande_CV.pdf','Public CV (PDF)')}</div></section></div>'''

def mentions():
    rows=''.join(f'<li class="mention"><time datetime="{e(x["datetime"])}">{e(x["date"])}</time><article><p class="source">{e(x["source"])}</p><h2>{link(x["url"],x["title"],arrow=False)}</h2><p>{e(x["description"])}</p></article></li>' for x in MENTIONS)
    return intro('Mentions','News, articles, and public references to my work.')+f'<div class="page-body"><ol class="mentions-list">{rows}</ol></div>'

def diagrams():
    def svg(title,desc,content):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="480" viewBox="0 0 960 480" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">{desc}</desc><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 6 3 0 6" fill="none" stroke="#142d4e" stroke-width="1.2"/></marker></defs><rect width="960" height="480" fill="#e5f0f8"/><g font-family="sans-serif" fill="#142d4e">{content}</g></svg>'
    def box(x,y,w,h,text,sub='',fill='#bdd5e7'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}"/><text x="{x+w/2}" y="{y+h/2-4}" font-size="24" text-anchor="middle">{text}</text><text x="{x+w/2}" y="{y+h/2+28}" font-size="17" text-anchor="middle">{sub}</text>'
    def line(x1,y1,x2,y2):
        return f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="#142d4e" stroke-width="2" marker-end="url(#arrow)"/>'
    shadow=box(55,95,225,120,'Model code','Imported inference handler')+box(367,95,225,120,'SageMaker role','Inherited permissions')+box(678,95,225,120,'S3 access','Benign marker writes')+line(280,155,350,155)+line(592,155,661,155)+line(790,215,790,290)+line(790,290,570,290)+box(368,275,225,100,'Audit events','CloudTrail · CloudWatch')+'<text x="55" y="400" font-size="22">Scope the role. Review the code. Monitor cross-service access.</text>'
    transfer='<text x="245" y="72" font-size="28" text-anchor="middle">Sender</text><text x="715" y="72" font-size="28" text-anchor="middle">Receiver</text><path d="M245 100v300M715 100v300" stroke="#9fbbd1" stroke-width="2"/>'+line(245,130,700,175)+line(715,210,260,255)+line(245,285,700,330)+'<text x="480" y="124" font-size="22" text-anchor="middle">Data + sequence + checksum</text><text x="480" y="218" font-size="22" text-anchor="middle">Acknowledgment</text><text x="480" y="304" font-size="22" text-anchor="middle">Retransmit when needed</text><text x="480" y="443" font-size="20" text-anchor="middle">Reliable UDP makes delivery decisions explicit.</text>'
    donation=box(70,75,340,120,'Choose currency','Cached exchange rates')+box(550,75,340,120,'Make a donation','React · REST API')+box(550,290,340,120,'Receipt &amp; goal tracking','Node.js · MongoDB')+line(410,135,530,135)+line(720,195,720,270)+'<text x="70" y="310" font-size="26">From interface</text><text x="70" y="350" font-size="26">to supporting services.</text>'
    for name,title,desc,content in [('shadow-roles.svg','AWS Shadow Roles study','Simplified data flow, not a product screenshot.',shadow),('reliable-transfer.svg','Reliable file transfer','Simplified sequence diagram from the course implementation.',transfer),('donation-flow.svg','Donation platform workflow','Schematic based on the internship work, not an interface screenshot.',donation)]:
        (OUT/'assets'/name).write_text(svg(title,desc,content))
        (ROOT/'site/assets'/name).write_text(svg(title,desc,content))
    (OUT/'assets/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d6e7f4"/><path d="M44 20c-5-4-19-5-23 3-6 13 26 7 21 21-4 9-19 8-25 3" fill="none" stroke="#142d4e" stroke-width="6" stroke-linecap="round"/><circle cx="51" cy="49" r="5" fill="#f28c28"/></svg>')

def cv():
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.colors import HexColor
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.enums import TA_LEFT
    pdfmetrics.registerFont(TTFont('Noto', str(ROOT/'tools/fonts/NotoSans-Regular.ttf')))
    pdfmetrics.registerFont(TTFont('NotoBold', str(ROOT/'tools/fonts/NotoSans-Bold.ttf')))
    pdfmetrics.registerFontFamily('Noto',normal='Noto',bold='NotoBold',italic='Noto',boldItalic='NotoBold')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='CV',fontName='Noto',fontSize=9.3,leading=14,textColor=HexColor('#142d4e'),spaceAfter=7))
    styles.add(ParagraphStyle(name='NameCV',parent=styles['CV'],fontName='NotoBold',fontSize=22,leading=28,spaceAfter=8))
    styles.add(ParagraphStyle(name='SectionCV',parent=styles['CV'],fontName='NotoBold',fontSize=12,leading=17,spaceBefore=14,spaceAfter=8,keepWithNext=True))
    items=[]
    def para(t,style='CV'):
        return Paragraph(t,styles[style])
    def add(t,style='CV'):items.append(para(t,style))
    add(e(P['name']),'NameCV')
    add('Binghamton, NY · <link href="mailto:'+P['email']+'">'+P['email']+'</link><br/><link href="'+P['github']+'">github.com/sammy170505</link> · <link href="'+P['linkedin']+'">linkedin.com/in/sammy05</link>')
    add('Education','SectionCV')
    for x in EXP['education']:
        add('<b>'+e(x['title'])+'</b> · '+e(x['institution'])+'<br/>'+e(x['details'])+' · '+e(x['date']))
    add('Research &amp; publications','SectionCV')
    add(e(P['under_review']))
    add('<b>Learning Through Competition: A Retrospective on the 2026 MITRE eCTF at Binghamton University.</b><br/>Samruddhi Deshpande*, Pratik Kamble*, Arianna Carchi, and Aravind Prakash.<br/>Accepted to the 30th Colloquium for Information Systems Security Education (CISSE 2026).<br/>*Co-first authors with equal contribution.')
    add('<b>Automatic Strike Zone Detection in Baseball</b> · Undergraduate researcher<br/>First-year Research Immersion, Binghamton University · August 2022–December 2023<br/>Mentor: Umur Ciftci. Collaborated in a seven-member team on ball detection, batter keypoints and perspective transformations. Annotated 220 images, fine-tuned a detector, and presented proposal and final posters in Fall 2022 and Fall 2023.')
    add('Selected security work','SectionCV')
    for slug in ['ectf-2026','ectf-2025','shadow-roles','provjoes']:
        x=BY_SLUG[slug]
        text={'ectf-2026':'Co-led Bing NonceSense to 13th of 161 internationally and first in New York. Worked on firmware checks, peer authentication and UART/TCP tooling. My tooling captured 24 flags across eight teams; the team captured 57 flags across 14 targets.', 'ectf-2025':'Red team member; team finished 26th internationally and second in New York. Reverse-engineered firmware and protocols to study authentication, key management and timestamp checks.', 'shadow-roles':'Reproduced an existing SageMaker role-permission abuse pattern in a controlled project. Traced benign S3 marker writes through CloudTrail and CloudWatch and developed least-privilege mitigations.', 'provjoes':'BT2 blue team member. Maintained service reachability, reviewed DNS and system logs, analyzed packet captures, and shared indicators with Linux, Windows and network defense teams.'}[slug]
        items.append(KeepTogether([para('<b>'+e(x['title'])+'</b> · '+e(x['period'])+'<br/>'+e(text))]))
    items.append(PageBreak())
    add('Teaching &amp; mentoring','SectionCV')
    for x in EXP['teaching']:
        add('<b>'+e(x['title'])+'</b> · '+e(x['role'])+' · '+e(x['date'])+'<br/>'+e(x['text']))
    add('Professional experience','SectionCV')
    x=EXP['professional'][0]
    add('<b>'+e(x['title'])+'</b> · '+e(x['role'])+' · '+e(x['date'])+'<br/>'+e(x['text']))
    add('Leadership &amp; service','SectionCV')
    for x in EXP['professional'][1:]+EXP['service']:
        add('<b>'+e(x['title'])+'</b> · '+e(x['role'])+' · '+e(x['date'])+'<br/>'+e(x['text']))
    add('Honors &amp; support','SectionCV')
    for a in EXP['awards']:add(e(a))
    add('Technical background','SectionCV')
    add('Python, C, C++, Java · Embedded systems and firmware analysis · GDB, Ghidra, Linux · Computer vision and model training · AWS IAM, S3, SageMaker, CloudTrail · React, Node.js, Express, MongoDB · Git, Jira, Figma')
    def page(canvas, doc):
        canvas.saveState();canvas.setFont('Noto',8);canvas.setFillColor(HexColor('#334d68'));canvas.drawString(42,27,'Samruddhi Deshpande · Public CV');canvas.drawRightString(570,27,str(doc.page));canvas.restoreState()
    SimpleDocTemplate(str(OUT/'assets/Samruddhi_Deshpande_CV.pdf'),pagesize=(612,792),rightMargin=42,leftMargin=42,topMargin=35,bottomMargin=42,title='Samruddhi Deshpande — Public CV',author='Samruddhi Deshpande').build(items,onFirstPage=page,onLaterPages=page)

def build():
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'site/assets',OUT/'assets')
    diagrams()
    save('','Samruddhi (Sammy) Deshpande',P['intro'],home())
    pages=[('research/', 'Research',research),('publications/','Publications',publications),('projects/','Projects',projects),('experience/','Experience',experience),('teaching/','Teaching & service',teaching),('about/','About Sammy',about),('mentions/','Mentions',mentions)]
    for route,title,fn in pages:save(route,title,'Samruddhi Deshpande — '+title.lower()+'.',fn())
    for p in PROJECTS:save('projects/'+p['slug']+'/',p['title'],p['summary'],story(p))
    missing='<div class="not-found"><h1>This page took a wrong turn.</h1><p>The link may have moved. You can return to the homepage or browse my projects.</p><div class="actions">'+link('./','Go to homepage','button')+link('projects/','Browse projects')+'</div></div>'
    # A deployment-safe 404 uses the configured project path rather than the missing URL's depth.
    config=yaml.safe_load((ROOT/'content/deployment.yaml').read_text())
    base=config.get('base_path','/')
    error=shell('', 'Page not found', 'Find your way back to Sammy’s website.',missing)
    error=error.replace('<head>','<head><base href="'+e(base)+'">')
    (OUT/'404.html').write_text(error)
    (OUT/'.nojekyll').touch()
    cv()
    print(f'Built {len(list(OUT.rglob("*.html")))} pages and public CV in {OUT}')

if __name__=='__main__':build()
