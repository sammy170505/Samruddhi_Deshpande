#!/usr/bin/env python3
"""Build the static academic website and copy the supplied CV."""
from pathlib import Path
import html
import hashlib
import json
import shutil
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
P = yaml.safe_load((ROOT / 'content/profile.yaml').read_text())
PROJECTS = yaml.safe_load((ROOT / 'content/projects.yaml').read_text())
MENTIONS = yaml.safe_load((ROOT / 'content/mentions.yaml').read_text())
EXP = yaml.safe_load((ROOT / 'content/experience.yaml').read_text())
ADDITIONAL = yaml.safe_load((ROOT / 'content/additional-projects.yaml').read_text())
BY_SLUG = {p['slug']: p for p in PROJECTS}
ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NAV = [('research/', 'Research'), ('publications/', 'Publications'), ('projects/', 'Projects'), ('experience/', 'Experience'), ('mentions/', 'Mentions'), ('about/', 'About'), ('#contact', 'Contact')]

def e(value):
    return html.escape(str(value), quote=True)

def link(url, label, cls='text-link', arrow=True):
    if url.endswith('assets/Samruddhi_Deshpande_CV.pdf'):
        url += '?v=' + hashlib.sha256((ROOT / 'site/assets/Samruddhi_Deshpande_CV.pdf').read_bytes()).hexdigest()[:12]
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
    css_version = hashlib.sha256((ROOT / 'site/assets/site.css').read_bytes()).hexdigest()[:12]
    js_version = hashlib.sha256((ROOT / 'site/assets/site.js').read_bytes()).hexdigest()[:12]
    cv_version = hashlib.sha256((ROOT / 'site/assets/Samruddhi_Deshpande_CV.pdf').read_bytes()).hexdigest()[:12]
    nav = ''.join(f'<a href="{path if path.startswith(chr(35)) else root+path}" {"aria-current=page" if route == path else ""}>{label}</a>' for path,label in NAV)
    if route.startswith('projects/') and route != 'projects/':
        nav = nav.replace(f'href="{root}projects/" ', f'href="{root}projects/" aria-current="true" ')
    footer = f'''<footer class="site-footer" id="contact" tabindex="-1"><div class="wrap"><div class="footer-top"><div><h2>Contact</h2><p>For research, collaboration or questions about my work, you can reach me by email or LinkedIn.</p><div class="contact-methods"><a id="contact-email" href="mailto:{P['email']}">{P['email']}</a>{link(P['linkedin'],'Connect on LinkedIn')}</div><button class="copy-email" type="button" data-copy-email="{P['email']}">Copy email address</button><p class="small copy-status" role="status" aria-live="polite"></p></div><div><div class="footer-links">{link(P['github'],'GitHub',arrow=False)}{link(root+'assets/Samruddhi_Deshpande_CV.pdf','CV (PDF)',arrow=False)}</div><div class="footer-links">{link(root+'teaching/','Teaching & service',arrow=False)}{link(root+'mentions/','Mentions',arrow=False)}</div></div></div><div class="footer-bottom"><span>Samruddhi (Sammy) Deshpande · Binghamton, NY</span><a href="#top">Back to top</a></div></div></footer>'''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#d6e7f4"><title>{e(title)} · Sammy Deshpande</title><meta name="description" content="{e(description)}"><meta property="og:title" content="{e(title)} · Sammy Deshpande"><meta property="og:description" content="{e(description)}"><meta property="og:type" content="website"><link rel="icon" type="image/svg+xml" href="{root}assets/favicon.svg"><link rel="preload" href="{root}assets/noto-sans-regular.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="{root}assets/site.css?v={css_version}"><script src="{root}assets/site.js?v={js_version}" defer></script></head>
<body id="top"><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="wrap header-inner"><a href="{root or './'}" class="brand" aria-label="Sammy — home">Sammy<span class="brand-dot" aria-hidden="true"></span></a><button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false"><span>Menu</span><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.6"/></svg></button><nav id="site-nav" class="site-nav" aria-label="Main navigation">{nav}<a class="nav-cv" href="{root}assets/Samruddhi_Deshpande_CV.pdf?v={cv_version}">CV <span class="sr-only">PDF</span></a></nav></div></header><main id="main" class="wrap">{body}</main>{footer}</body></html>'''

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
    return f'''<section class="hero" aria-labelledby="home-title"><div><h1 id="home-title">Samruddhi<span>(Sammy) Deshpande</span></h1><p class="lead">{e(P['intro'])}</p><p class="degree">{e(P['degree'])}<br>{e(P['graduation'])}</p><div class="actions">{link('assets/Samruddhi_Deshpande_CV.pdf','View my CV (PDF)','button')}{link('#contact','Say hello')}</div></div>{figure('', 'portrait.webp', 'Sammy Deshpande in a red shirt', 'Samruddhi (Sammy) Deshpande', 'portrait-frame', True)}</section>
<section class="section research-overview" aria-labelledby="research-home"><div><h2 id="research-home">Research &<br>publications</h2><p>My research interests grew from embedded-security competitions into questions about firmware, physical attacks and AI running on devices.</p>{link('research/','Explore my research')}</div><div>{publication_preview()}</div></section>
<section class="section" aria-labelledby="selected-home"><div class="section-head"><h2 id="selected-home">Selected security work</h2>{link('projects/','All projects')}</div><article class="feature-work"><a class="photo" href="projects/ectf-2026/">{image('','ectf-2026.webp','Binghamton’s 2026 eCTF team')}</a><div><p class="context">MITRE eCTF 2026 · Co-lead</p><h3>Embedded file-storage security at MITRE eCTF</h3><p>I co-led the 2026 team and worked on firmware checks, peer authentication and Python exploit tooling. My tooling captured 24 flags across eight teams; our team placed 13th internationally and first in New York.</p>{project_link('ectf-2026')}</div></article><div class="work-shortlist"><article><h3>AWS Shadow Roles</h3><p>I reproduced a SageMaker role-permission problem, traced S3 marker writes through CloudTrail and connected the evidence to CloudWatch alarms and SNS alerts.</p>{project_link('shadow-roles')}</article><article><h3>ProVJoes · BT2</h3><p>I investigated DNS and connectivity problems, correlated logs with packet captures, and shared indicators with the Linux, Windows and network defense teams.</p>{project_link('provjoes')}</article></div></section>
<section class="section teaching-strip" aria-labelledby="teaching-home"><div><h2 id="teaching-home">Teaching and mentoring</h2>{link('teaching/','Teaching & service')}</div><div class="roles"><article><h3>CTF Club co-lead</h3><p>I develop sessions on cryptography, reverse engineering and embedded peripherals, and I’m building an attack-reproduction curriculum from our eCTF work.</p></article><article><h3>Mentoring & outreach</h3><p>I have mentored undergraduate computer-vision researchers and taught Python game development to middle and high school students through Girls Who Code.</p></article></div></section>
<section class="section" aria-labelledby="building-home"><div class="section-head"><h2 id="building-home">Software projects</h2>{link('projects/','Explore the projects')}</div><div class="app-row"><article><a href="projects/binghamton-marketplace/">{image('','marketplace-team.webp','Binghamton Marketplace development team')}</a><div><h3>{link('projects/binghamton-marketplace/','Binghamton Marketplace',arrow=False)}</h3><p>I worked with the ShopBing team on a Flutter and Firebase marketplace for students to buy and sell across mobile and web.</p></div></article><article><a href="projects/vibecheck/">{image('','vibecheck-team.webp','VibeCheck team at Cornell')}</a><div><h3>{link('projects/vibecheck/','VibeCheck',arrow=False)}</h3><p>At Cornell’s BigRedHacks, I worked on backend and authentication integration for our React Native and Expo check-in app.</p></div></article><article><a href="projects/soapbox/">{image('','soapbox-team.webp','Soapbox SA internship team in Cape Town')}</a><div><h3>{link('projects/soapbox/','Soapbox SA internship',arrow=False)}</h3><p>During my Cape Town internship, I developed donation APIs, currency-rate caching and related services in a MERN application.</p></div></article></div></section>
<section class="section about-preview" aria-labelledby="about-home">{figure('','candid.webp','Sammy on a boat with Table Mountain behind her','Cape Town, South Africa, 2024.','candid-frame')}<div><h2 id="about-home">About me</h2><p class="measure">I’m a computer science master’s student at Binghamton. Alongside research, I co-lead our CTF club, mentor students and introduce prospective students to campus as a senior tour guide.</p><p>Before focusing on embedded security, I worked on computer-vision research and student-facing software, including Binghamton Marketplace. I also spent a summer in Cape Town studying full-stack development and interning at Soapbox SA.</p>{link('about/','Meet Sammy')}</div></section>'''

def research():
    return intro('Research','My work focuses on hardware and embedded security, with earlier research in computer vision through Binghamton’s First-year Research Immersion program.')+f'''<div class="page-body"><section class="two-column"><div><h2>Hardware & embedded security</h2></div><div class="measure"><p>{e(P['under_review'])}</p></div></section><section class="two-column"><div><h2>Security through competition</h2></div><div class="measure"><p>In MITRE eCTF 2026, I co-led Bing NonceSense and worked on secure file-storage firmware for TI MSPM0L2228 microcontrollers. My contribution included PIN verification, constant-time comparison, permission and packet checks, peer authentication, and Python UART and TCP tooling for adversarial testing.</p><p>My tooling captured 24 flags across eight competing teams. The team finished 13th of 161 internationally, and our accepted CISSE paper examines the competition as an educational setting for implementation, protocol analysis and teamwork.</p><div class="inline-links">{project_link('ectf-2026','eCTF 2026 story','../')}{link('../publications/','Publication details')}</div></div></section><section class="two-column"><div><h2>Earlier research</h2><p class="muted">First-year Research Immersion<br>2022–2023</p></div><div class="measure"><h3>Automatic Strike Zone Detection</h3><p>Working with a seven-member team and faculty mentor Dr. Umur Ciftci, I explored baseball video analysis through object detection, batter keypoints and perspective transformations.</p><p>I annotated 220 images in Roboflow, prepared training and evaluation splits, and fine-tuned a pretrained detector in Google Colab. Our project combined detector outputs with pose estimation and camera geometry; the full final poster is available alongside the project account.</p>{figure('../','strike-zone.webp','Baseball pose-estimation frame from our FRI poster','Pose-estimation example from the final FRI poster, 2023.')}<div class="actions">{project_link('strike-zone','Read the research story','../')}{link('../assets/FRI_Strike_Zone_Poster.pdf','Full FRI poster (PDF)')}</div></div></section></div>'''

def publications():
    pub=P['publication']
    return intro('Publications','Papers and research presentations.')+f'''<div class="page-body"><section><h2>Accepted paper</h2><article class="measure"><h3>{e(pub['title'])}</h3><p class="pub-authors"><strong>Samruddhi Deshpande*</strong>, Pratik Kamble*, Arianna Carchi, and Aravind Prakash.</p><p>{e(pub['venue'])}.</p><p class="small">*Co-first authors with equal contribution.</p><p>This retrospective examines our 2026 embedded-security competition experience and the lessons it offers for learning security through implementation and adversarial testing.</p><div class="story-links">{link(pub['url'],'Official listing & abstract')}{project_link('ectf-2026','Related competition work','../')}</div></article></section><section><h2>Under review</h2><p class="measure">{e(P['under_review'])}</p></section><section><h2>Poster presentations</h2><div class="measure"><p>Hannah Apenteng, Ameil Cherisme, <strong>Samruddhi Deshpande</strong>, Scott Gersten, Brianna Jules, Cody Musial, and Ethan Wofse.</p><ul class="reading-list"><li><h3>Automatic Strike Zone Detection in Baseball</h3><p>Final research poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2023.</p></li><li><h3>Strikezone Detection Based on a CNN</h3><p>Research proposal poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2022.</p></li></ul><div class="actions">{project_link('strike-zone','Research context & figures','../')}{link('../assets/FRI_Strike_Zone_Poster.pdf','Download the final poster (PDF)')}</div></div></section></div>'''

def projects():
    filters=''.join(f'<button class="filter" type="button" data-filter="{c}" aria-pressed="{"true" if c=="All" else "false"}">{c}</button>' for c in ['All','Security','Vision','Apps'])
    rows=[]
    for p in PROJECTS:
        diagram=' diagram' if p['image'].endswith('.svg') else ''
        rows.append(f'''<li class="project-row{diagram}" data-category="{p['category']}"><a class="project-image" href="{p['slug']}/">{image('../',p['image'],p['alt'])}</a><div><p class="context">{e(p['category'])} · {e(p['period'])}</p><h2>{link(p['slug']+'/',p['title'],arrow=False)}</h2><p>{e(p['summary'])}</p><p class="context">{e(p['role'])}</p>{link(p['slug']+'/','Read the story')}</div></li>''')
    additional=''.join('<li><h3>'+link(x['url'],x['title'],arrow=False)+'</h3><p>'+e(x['text'])+'</p></li>' for x in ADDITIONAL)
    return intro('Projects','These projects cover embedded and cloud security, computer vision, and software I have built with other students and engineering teams.')+f'<div class="page-body"><div class="filters" role="group" aria-label="Filter projects by category">{filters}</div><p id="result-count" class="result-count" aria-live="polite" aria-atomic="true">Showing all {len(PROJECTS)} projects.</p><ul class="project-list">{"".join(rows)}</ul><section class="additional-work"><h2>Additional software and write-ups</h2><ul class="reading-list">{additional}</ul></section></div>'

def story(p):
    root='../../'
    sections=''.join(f'<section id="section-{i}"><h2>{e(s["heading"])}</h2>'+''.join(f'<p>{e(t)}</p>' for t in s['paragraphs'])+'</section>' for i,s in enumerate(p['sections']))
    side=''.join(f'<li><a href="#section-{i}">{e(s["heading"])}</a></li>' for i,s in enumerate(p['sections']))
    supporting=p.get('supporting')
    if supporting:
        sections+=figure(root,supporting['image'],supporting['alt'],supporting['caption'])
    if p.get('downloads'):
        sections+='<section><h2>Poster download</h2><div class="story-links">'+''.join(link(root+'assets/'+x['file'],x['label']) for x in p['downloads'])+'</div></section>'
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
    return intro('Experience','My experience includes full-stack engineering in Cape Town, embedded-security competitions, teaching and campus leadership at Binghamton.')+f'''<div class="page-body"><section><h2>Professional & campus work</h2>{experience_items(EXP['professional'])}</section><section><div class="section-head"><h2>Competitions</h2>{link('../projects/','Project stories')}</div><div class="work-shortlist"><article><h3>MITRE eCTF</h3><p>I joined the red team in Binghamton’s first season in 2025 and returned as a co-lead in 2026, working on firmware defenses, protocol analysis and exploit tooling.</p><div class="inline-links">{project_link('ectf-2026','2026 season','../')}{project_link('ectf-2025','2025 season','../')}</div></article><article><h3>ProVJoes</h3><p>As a BT2 member in October 2025, I investigated DNS and service-connectivity issues and shared traffic indicators with the Linux, Windows and network defense teams.</p>{project_link('provjoes','BT2 story','../')}</article></div></section><section><h2>Teaching & service</h2><p class="measure">My teaching includes the CTF club, first-year research mentoring and Girls Who Code. I also contribute through academic review service and campus leadership.</p>{link('../teaching/','Teaching & service details')}</section><section><h2>Honors & support</h2><ul class="measure">{''.join('<li>'+e(a)+'</li>' for a in EXP['awards'])}</ul></section></div>'''

def teaching():
    return intro('Teaching & service','I teach through programming and security projects, drawing on my experience in the CTF club, undergraduate research and Girls Who Code.')+f'''<div class="page-body"><section><h2>Teaching & mentoring</h2>{experience_items(EXP['teaching'])}</section><section><h2>Academic & professional service</h2>{experience_items(EXP['service'])}</section><section class="measure"><h2>Teaching secure design through competition</h2><p>In the CTF club, I use the eCTF secure-storage system to connect protocol design with the checks inside an implementation. Students can work through who holds a key, what a message authenticates and where a permission check belongs before examining how an attack reaches the same code.</p>{project_link('ectf-2026','Where the examples come from','../')}</section></div>'''

def about():
    education=''.join(f'<li><strong>{e(x["title"])}</strong>{e(x["institution"])}<br><span class="muted">{e(x["details"])}<br>{e(x["date"])}</span></li>' for x in EXP['education'])
    return intro('About Samruddhi','I’m a computer science master’s student at Binghamton University, where I work on security, co-lead the CTF club and serve as a senior campus tour guide.')+f'''<div class="page-body"><section class="about-layout"><div class="measure"><p>I’m Samruddhi Deshpande, a computer science master’s student at Binghamton University. My interests are in hardware security, embedded systems and the security of AI on devices.</p><p>I began in the First-year Research Immersion program, working on a baseball computer-vision project with Dr. Umur Ciftci. I later joined Binghamton’s first eCTF team, where reverse engineering and hardware experiments gave me a way to investigate the security assumptions inside an actual device.</p><p>I have also worked on student-facing software through Binghamton Marketplace and spent a summer in Cape Town, first studying full-stack development and then interning at Soapbox SA. Outside the internship, that trip included hiking Table Mountain and exploring a city I had traveled to on my own.</p><p>As a senior tour guide, I meet prospective students and families, answer their questions about Binghamton and help train new guides. Alongside teaching and mentoring, it is a substantial part of my campus experience.</p><div class="actions">{link('#contact','Say hello','button')}{link('../experience/','My experience')}</div></div>{figure('../','candid.webp','Sammy on a boat in Cape Town with Table Mountain in the background','Cape Town, South Africa.','candid-frame',True)}</section><section class="two-column"><h2>Education</h2><ul class="education-list">{education}</ul></section><section class="two-column"><h2>Teaching & community</h2><div class="measure"><p>I co-lead Binghamton’s CTF club and have taught through Girls Who Code and mentored in the First-year Research Immersion program. I have also supported students through orientation and professional-development workshops.</p>{link('../teaching/','Teaching & service')}</div></section><section class="two-column"><h2>Elsewhere</h2><div><div class="inline-links">{link(P['github'],'GitHub')}{link(P['linkedin'],'LinkedIn')}{link('../mentions/','Mentions')}</div><p class="muted small" style="margin-top:1rem">My CV contains my academic background, research experience, teaching and selected technical work.</p>{link('../assets/Samruddhi_Deshpande_CV.pdf','CV (PDF)')}</div></section></div>'''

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
    for name,title,desc,content in [('shadow-roles.svg','AWS Shadow Roles study','Simplified data flow, not a product screenshot.',shadow)]:
        (OUT/'assets'/name).write_text(svg(title,desc,content))
        (ROOT/'site/assets'/name).write_text(svg(title,desc,content))
    detector=box(55,95,225,120,'Entropy','Byte distribution')+box(367,95,225,120,'Patterns','Static code markers')+box(678,95,225,120,'YARA','Signature rules')+line(167,215,167,280)+line(480,215,480,280)+line(790,215,790,280)+'<path d="M167 280H790" stroke="#142d4e" stroke-width="2"/>'+line(480,280,480,325)+box(330,340,300,95,'Combined findings','JSON report')
    detector_svg=svg('Layered static analysis','Entropy, pattern matching and YARA findings are combined in a static-analysis report.',detector)
    (OUT/'assets/detection-layers.svg').write_text(detector_svg)
    (ROOT/'site/assets/detection-layers.svg').write_text(detector_svg)
    (OUT/'assets/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d6e7f4"/><path d="M44 20c-5-4-19-5-23 3-6 13 26 7 21 21-4 9-19 8-25 3" fill="none" stroke="#142d4e" stroke-width="6" stroke-linecap="round"/><circle cx="51" cy="49" r="5" fill="#f28c28"/></svg>')

def cv():
    supplied = ROOT / 'site/assets/Samruddhi_Deshpande_CV.pdf'
    if not supplied.is_file():
        raise FileNotFoundError('The user-supplied CV PDF is missing.')
    shutil.copyfile(supplied, OUT / 'assets/Samruddhi_Deshpande_CV.pdf')


def build():
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'site/assets',OUT/'assets')
    diagrams()
    save('','Samruddhi (Sammy) Deshpande',P['intro'],home())
    pages=[('research/', 'Research',research),('publications/','Publications',publications),('projects/','Projects',projects),('experience/','Experience',experience),('teaching/','Teaching & service',teaching),('about/','About Sammy',about),('mentions/','Mentions',mentions)]
    for route,title,fn in pages:save(route,title,'Samruddhi Deshpande — '+title.lower()+'.',fn())
    for p in PROJECTS:save('projects/'+p['slug']+'/',p['title'],p['summary'],story(p))
    missing='<div class="not-found"><h1>Page not found</h1><p>The link may have moved. You can return to the homepage or browse my projects.</p><div class="actions">'+link('./','Go to homepage','button')+link('projects/','Browse projects')+'</div></div>'
    # A deployment-safe 404 uses the configured project path rather than the missing URL's depth.
    config=yaml.safe_load((ROOT/'content/deployment.yaml').read_text())
    base=config.get('base_path','/')
    error=shell('', 'Page not found', 'Samruddhi Deshpande — page not found.',missing)
    error=error.replace('<head>','<head><base href="'+e(base)+'">')
    (OUT/'404.html').write_text(error)
    (OUT/'.nojekyll').touch()
    cv()
    print(f'Built {len(list(OUT.rglob("*.html")))} pages and public CV in {OUT}')

if __name__=='__main__':build()
