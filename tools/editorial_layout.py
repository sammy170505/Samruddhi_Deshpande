"""Approved editorial layouts for the academic portfolio."""
from pathlib import Path
import re
import base_build as b
ROOT=Path(__file__).resolve().parents[1]
original_shell=b.shell
def shell(route,title,description,body):
    root='../'*len([p for p in route.split('/') if p])
    output=original_shell(route,title,description,body)
    output=output.replace('</head>',f'<link rel="stylesheet" href="{root}assets/editorial.css"></head>')
    return output
b.shell=shell;b.ARROW=''
def intro(title,text):
    return f'<header class="page-intro"><div class="wrap intro-grid"><h1>{b.e(title)}</h1><p>{b.e(text)}</p></div></header>'
b.intro=intro
L=b.link;F=b.figure;I=b.image;E=b.e

def research():
    return intro('Research','My work focuses on hardware and embedded security, with earlier research in computer vision through Binghamton’s First-year Research Immersion program.')+f'''<div class="page-body"><section class="research-status"><h2>Hardware &amp; embedded security</h2><p>{E(b.P['under_review'])}</p></section>
<section class="image-story"><div class="media">{F('../','ectf-2026.webp','Binghamton’s 2026 MITRE eCTF team together in a classroom','Bing NonceSense · MITRE eCTF 2026.','',True)}</div><div class="copy"><h2>Security through competition</h2><p>In MITRE eCTF 2026, I co-led Bing NonceSense and worked on secure file-storage firmware for TI MSPM0L2228 microcontrollers. My contribution included PIN verification, constant-time comparison, permission and packet checks, peer authentication, and Python UART and TCP tooling for adversarial testing.</p><p>My tooling captured 24 flags across eight competing teams. The team finished 13th of 161 internationally, and our accepted CISSE paper examines the competition as an educational setting for implementation, protocol analysis and teamwork.</p><div class="actions">{L('../projects/ectf-2026/','eCTF 2026 story','button')}{L('../publications/','Publication details')}</div></div></section>
<section class="image-story reverse"><div class="copy"><h2>Earlier research</h2><h3>Automatic Strike Zone Detection</h3><p>Working with a seven-member team and faculty mentor Dr. Umur Ciftci, I explored baseball video analysis through object detection, batter keypoints and perspective transformations.</p><p>I annotated 220 images in Roboflow, prepared training and evaluation splits, and fine-tuned a pretrained detector in Google Colab. Our project combined detector outputs with pose estimation and camera geometry; the full final poster is available alongside the project account.</p><p class="muted small">First-year Research Immersion · 2022–2023</p><div class="actions">{L('../projects/strike-zone/','Read the research story')}{L('../publications/#posters','See the full poster')}</div></div><div class="media poster-thumb">{F('../','fri-poster.webp','Full final FRI poster for Automatic Strike Zone Detection in Baseball','Final FRI research poster · Fall 2023.')}</div></section></div>'''
b.research=research

def publications():
    pub=b.P['publication']
    return intro('Publications','Papers and research presentations, with links to the official listings and the complete final FRI poster.')+f'''<div class="page-body"><section class="publication-feature"><figure>{I('../','ectf-2026.webp','Binghamton’s 2026 eCTF team, whose competition experience is discussed in the accepted paper',True)}<figcaption>Bing NonceSense · The team behind our 2026 MITRE eCTF experience.</figcaption></figure><article><h2>{E(pub['title'])}</h2><p class="context">Accepted paper · CISSE 2026</p><p class="pub-authors"><strong>Samruddhi Deshpande*</strong>, Pratik Kamble*, Arianna Carchi, and Aravind Prakash.</p><p class="venue">{E(pub['venue'])}.</p><p class="small">*Co-first authors with equal contribution.</p><p>This retrospective examines our 2026 embedded-security competition experience and the lessons it offers for learning security through implementation and adversarial testing.</p><div class="actions">{L(pub['url'],'Official listing & abstract','button')}{L('../projects/ectf-2026/','Related competition work')}</div></article></section>
<section class="research-status"><h2>Under review</h2><p>{E(b.P['under_review'])}</p></section>
<section id="posters"><div class="poster-header"><h2>Poster presentations</h2><div><h3 class="poster-title">Automatic Strike Zone Detection in Baseball</h3><p>Final research poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2023.</p><p class="poster-authors">Hannah Apenteng, Ameil Cherisme, <strong>Samruddhi Deshpande</strong>, Scott Gersten, Brianna Jules, Cody Musial, and Ethan Wofse.</p></div></div><figure class="poster-stage" id="poster-display"><a href="../assets/FRI_Strike_Zone_Poster.pdf" aria-label="Open the complete final FRI poster PDF">{I('../','fri-poster.webp','The complete Fall 2023 FRI poster, including methodology, diagrams, results and references')}</a><figcaption><span>The complete final poster. Open the PDF to read the figures and text at full size.</span>{L('../assets/FRI_Strike_Zone_Poster.pdf','Download poster (PDF)','button')}</figcaption></figure></section>
<section class="proposal-note"><h2>Earlier proposal</h2><div><h3>Strikezone Detection Based on a CNN</h3><p>Research proposal poster · First-year Research Immersion Poster Session, Binghamton University · Fall 2022.</p>{L('../projects/strike-zone/','Research context & figures')}</div></section></div>'''
b.publications=publications

role_photos={'Soapbox SA':('soapbox-team.webp','Sammy with her Soapbox SA internship team in Cape Town','Soapbox SA internship team · Cape Town, 2024.'),'Capture the Flag Club':('ectf-2026.webp','Binghamton’s 2026 eCTF team','Bing NonceSense · MITRE eCTF 2026.'),'First-year Research Immersion':('strike-zone.webp','Pose estimation from the final FRI research poster','Computer-vision research from the Image and Acoustic Signals Analysis stream.')}
role_photos.update({
    'Binghamton University Undergraduate Admissions':('campus-tour.webp','Sammy standing with a Campus Tours sign','Senior tour guide · Binghamton University.'),
    'Binghamton University New Student Program':('orientation-advisor.webp','Sammy wearing her Binghamton orientation staff shirt and name badge','Orientation advisor · Binghamton University.'),
    'Girls Who Code':('girls-who-code.webp','Sammy with the Girls Who Code group','Girls Who Code · Teaching and mentoring.'),
    'Alpha Omega Epsilon · Psi Chapter':('aoe-chapter.webp','The Alpha Omega Epsilon Psi chapter together in matching chapter shirts','Alpha Omega Epsilon · Psi Chapter.'),
    'Society of Automotive Engineers':('sae-go-karts.webp','Go-karts and team members at an SAE event','Society of Automotive Engineers · Go-kart project.'),
})
role_ids={'Binghamton University Undergraduate Admissions':'tour-guide','Binghamton University New Student Program':'orientation-advisor','Girls Who Code':'girls-who-code','Alpha Omega Epsilon · Psi Chapter':'aoe','Society of Automotive Engineers':'sae'}
def experience_items(items,root='../'):
    rows=[]
    for x in items:
        heading=f'<h3>{E(x["title"])}</h3><p class="role">{E(x["role"])}</p><p class="date">{E(x["date"])}</p>'
        more=f'<p>{E(x["extra"])}</p>' if x.get('extra') else ''
        action=L(root+x['link'],x['label']) if x.get('link') else ''
        photo=role_photos.get(x['title'])
        if photo:
            extra_class=''
            if photo[0]=='campus-tour.webp':extra_class=' portrait-role tour-role'
            if photo[0]=='orientation-advisor.webp':extra_class=' portrait-role orientation-role'
            media=F(root,*photo)
            if photo[0]=='sae-go-karts.webp':
                extra_class=' kart-role'
                media=f'<figure><a href="{root}assets/{photo[0]}" aria-label="{E(photo[1])} — open full-size original"><div class="kart-window">{I(root,photo[0],photo[1])}</div></a><figcaption>{E(photo[2])}</figcaption></figure>'
            section_id=f' id="{role_ids[x["title"]]}"' if x['title'] in role_ids else ''
            rows.append(f'<article class="role-entry has-photo{extra_class}"{section_id}>{media}<div class="role-body">{heading}<p>{E(x["text"])}</p>{more}{action}</div></article>')
        else:
            rows.append(f'<article class="role-entry"><div>{heading}</div><div class="role-body"><p>{E(x["text"])}</p>{more}{action}</div></article>')
    return '<div class="role-list">'+''.join(rows)+'</div>'
b.experience_items=experience_items

def experience():
    return intro('Experience','My experience includes full-stack engineering in Cape Town, embedded-security competitions, teaching and campus leadership at Binghamton.')+f'''<div class="page-body"><section class="role-section"><h2>Professional &amp; campus work</h2>{experience_items(b.EXP['professional'])}</section><section><div class="section-head"><h2>Competitions</h2>{L('../projects/','Project stories')}</div><div class="competition-gallery"><article>{F('../','ectf-2026.webp','Binghamton’s 2026 eCTF team','Bing NonceSense · MITRE eCTF 2026.')}<h3>MITRE eCTF</h3><p>I joined the red team in Binghamton’s first season in 2025 and returned as a co-lead in 2026, working on firmware defenses, protocol analysis and exploit tooling.</p><div class="inline-links">{L('../projects/ectf-2026/','2026 season')}{L('../projects/ectf-2025/','2025 season')}</div></article><article>{F('../','provjoes-team.webp','ProVJoes competition group with Sammy added to the photograph','ProVJoes · Composite group photo, with Sammy added.')}<h3>ProVJoes</h3><p>As a BT2 member in October 2025, I investigated DNS and service-connectivity issues and shared traffic indicators with the Linux, Windows and network defense teams.</p>{L('../projects/provjoes/','BT2 story')}</article></div></section><section class="honors"><h2>Teaching &amp; service</h2><div><p>My teaching includes the CTF club, first-year research mentoring and Girls Who Code. I also contribute through academic review service and campus leadership.</p>{L('../teaching/','Teaching & service details')}</div></section><section class="honors"><h2>Honors &amp; support</h2><ul>{''.join('<li>'+E(a)+'</li>' for a in b.EXP['awards'])}</ul></section></div>'''
b.experience=experience

def mentions():
    photos=[('ectf-2026.webp','Binghamton’s 2026 eCTF team','Bing NonceSense · 2026.'),None,('ectf-2026.webp','Binghamton’s eCTF team in its second season','MITRE eCTF · 2026 team.'),('ectf-2025.webp','Binghamton’s first MITRE eCTF team','MITRE eCTF · 2025 team.'),('vibecheck-team.webp','The VibeCheck team at Cornell’s BigRedHacks','VibeCheck · BigRedHacks, Cornell.')]
    rows=[]
    for x,photo in zip(b.MENTIONS,photos):
        media=F('../',*photo) if photo else ''
        rows.append(f'<li class="mention">{media}<article><h2>{L(x["url"],x["title"],arrow=False)}</h2><p class="source">{E(x["source"])}</p><time datetime="{E(x["datetime"])}">{E(x["date"])}</time><p>{E(x["description"])}</p><div class="actions">{L(x["url"],"Read the original")}</div></article></li>')
    return intro('Mentions','News, articles and public references to my work, alongside photographs from the teams and projects they discuss.')+'<div class="page-body"><ol class="mentions-list">'+''.join(rows)+'</ol></div>'
b.mentions=mentions

original_about=b.about
def about():
    cards=[]
    for degree,image_name,alt,caption in [
        (b.EXP['education'][0],'masters-graduation.webp','Sammy in a black graduation gown with a yellow academic hood','Master’s graduation portrait.'),
        (b.EXP['education'][1],'bachelors-graduation.webp','Sammy seated in graduation attire outside Binghamton’s Bartle Library','Bachelor’s graduation photograph · Bartle Library.'),
    ]:
        cards.append(f'<article><h3>{E(degree["title"])}</h3><p class="degree-meta">{E(degree["institution"])}<br>{E(degree["details"])}<br>{E(degree["date"])}</p>{F("../",image_name,alt,caption,"degree-frame")}</article>')
    section='<section id="education"><h2>Education</h2><div class="education-photos">'+''.join(cards)+'</div></section>'
    return re.sub(r'<section class="two-column"><h2>Education</h2>.*?</section>',lambda match:section,original_about(),count=1,flags=re.S)
b.about=about

original_story=b.story
def story(p):
    html=original_story(p)
    html=html.replace('<article class="page-body">','<article class="page-body story-page"><div class="story-hero">',1)
    marker='<div class="story-columns">'
    html=html.replace(marker,'</div>'+marker,1)
    return html
b.story=story

