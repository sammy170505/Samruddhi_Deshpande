"""Approved copy, imagery and the shared contact component."""
from bs4 import BeautifulSoup
import re
from html import escape

def contact_markup(profile, top='top'):
    email = escape(profile['email'], quote=True)
    return f'''<footer class="contact-bar" id="contact" tabindex="-1"><div class="contact-wrap"><div class="contact-main"><div><h2>Contact</h2><p>For research, collaboration or questions about my work.</p></div><div class="contact-actions"><button class="contact-email" type="button" data-copy-email="{email}" aria-label="Copy email address: {email}" title="Click to copy email address"><span>{email}</span><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3" stroke="currentColor" stroke-width="1.8"/></svg></button><a href="{escape(profile['linkedin'], quote=True)}">Connect on LinkedIn</a><a href="{escape(profile['github'], quote=True)}">GitHub</a></div></div><p class="copy-status" role="status" aria-live="polite" aria-atomic="true"></p><div class="contact-base"><span>Samruddhi (Sammy) Deshpande · Binghamton, NY</span><a href="#{top}">Back to top</a></div></div></footer>'''
OPENINGS = {'I also built a multi-board man-in-the-middle testbed': 'A multi-board man-in-the-middle testbed I built made it possible', 'I deployed a lightweight Hugging Face model': 'The experiment began with a lightweight Hugging Face model that I deployed', 'I enabled CloudTrail management and data-event logging': 'CloudTrail management and data-event logging provided the evidence needed', 'I explored isolated decoy S3 resources': 'Isolated decoy S3 resources offered another direction I explored', 'I reverse-engineered competing firmware and communication formats': 'Reverse-engineering competing firmware and communication formats allowed me', 'I evaluated the MAX78000FTHR decoder’s physical attack surface and worked with a reproducible ChipWhisperer lab': 'The MAX78000FTHR decoder’s physical attack surface led me to a reproducible ChipWhisperer lab', 'I validated DNS resolution, reviewed system and DNS logs, and checked whether the Scorebot could reach the services we were defending.': 'Keeping BT2’s services reachable meant validating DNS resolution, reviewing system and DNS logs, and checking connectivity from the Scorebot.', 'I examined DNS queries, active connections and packet captures': 'DNS queries, active connections and packet captures were the evidence I examined', 'I collected and annotated 220 baseball images in Roboflow, then organized them': 'Preparing the detector’s dataset involved collecting and annotating 220 baseball images in Roboflow, then organizing them', 'I contributed to the application using Flutter and Firebase.': 'My development work used Flutter and Firebase to connect the interface with user accounts and marketplace data.', 'I worked on REST APIs for multi-currency donations, receipt generation and goal tracking, with structured MongoDB schemas for the data those flows needed.': 'Multi-currency donations, receipt generation and goal tracking formed the core of my API work, alongside structured MongoDB schemas for the records those flows needed.', 'I also developed a currency exchange service using externally supplied rates.': 'For currency conversion, I developed a service around externally supplied exchange rates.'}

def rewrite_opening(text):
    for old, new in OPENINGS.items():
        if text.startswith(old):
            return new + text[len(old):]
    return text

def apply(b, dest):
    for p in b.PROJECTS:
        for section in p['sections']:
            section['paragraphs'] = [rewrite_opening(t) for t in section['paragraphs']]
    intros = {'shadow-roles': 'Imported model code runs with the permissions of its SageMaker execution role. That was the starting point for this independent cloud-security project: reproduce the access in a controlled environment, trace it through AWS telemetry, and test a detection and mitigation workflow against the same experiment.', 'polymorphic-detection': 'Changes to a program’s static representation can affect what a detector sees. This controlled-VM project compares a basic entropy-and-pattern detector with a second tool that combines those signals with YARA signatures and brings the findings together in JSON reports.', 'strike-zone': 'Automatic Strike Zone Detection in Baseball began in Binghamton’s First-year Research Immersion program in 2022. Working with faculty mentor Dr. Umur Ciftci, our seven-person team investigated how ball detection, batter keypoints and camera geometry could be combined to analyze a pitch from baseball video.', 'binghamton-marketplace': 'Binghamton Marketplace, also known as ShopBing, was a campus-focused place for students to buy and sell items. From January 2023 to May 2024, my work with Binghamton Tech Collective contributed to a shared Flutter and Firebase application for mobile devices and web browsers.'}
    for slug, intro in intros.items():
        b.BY_SLUG[slug]['intro'] = intro
    role_copy = {'Soapbox SA': 'A summer in Cape Town brought full-stack development into a team setting at Soapbox SA. My work crossed a React interface and Node.js, Express and MongoDB services: donation APIs, cached currency rates, receipt generation and goal-tracking data models. Code reviews and Jira connected those implementation tasks with the rest of the engineering team.', 'Binghamton University Undergraduate Admissions': 'Campus tours bring together prospective students, families and international visitors, each with different questions about Binghamton. As a senior guide, I explain academic and campus resources while adapting the tour to the group, and help train new guides through interviews and feedback.', 'Binghamton University New Student Program': 'Orientation was an opportunity to help incoming students find their footing at Binghamton. The work included leading sessions on academic resources and student services, answering questions, and helping students navigate their first connections with the campus community.', 'Capture the Flag Club': 'The club’s hands-on sessions connect Linux tools, GDB and Ghidra with the memory layout and program behavior behind format-string vulnerabilities, buffer overflows and cryptographic failures. Embedded sessions use the TI MSPM0L2228 LaunchPad to explore GPIO, interrupts, timers and capture mode before connecting those peripherals to hardware-security experiments.', 'First-year Research Immersion': 'Returning to the Image and Acoustic Signals Analysis stream as a peer mentor meant supporting newer researchers with Python, computer vision and Linux. Alongside that mentoring, I coordinated an IT-support effort with five peer mentors to maintain Linux workstations and resolve software and cloud-storage problems that interrupted research.', 'Girls Who Code': 'Over a ten-week Python game-development curriculum, 20 middle and high school students worked through programming fundamentals, game logic and debugging. Teaching combined shared explanations with individual help as students developed their own projects.'}
    for group in ('professional', 'teaching', 'service'):
        for role in b.EXP[group]:
            if role['title'] in role_copy:
                role['text'] = role_copy[role['title']]
            if role['title'] == 'Capture the Flag Club':
                role['extra'] = 'An attack-reproduction curriculum now in development uses the 2026 eCTF secure-storage system to carry those ideas further: students examine a protocol, identify an implementation weakness and explain which defensive check should prevent it.'
    original_projects = b.projects

    def projects():
        return re.sub('<section class="additional-work">.*?</section>', '', original_projects(), flags=re.S)
    b.projects = projects
    original_about = b.about

    def about():
        soup = BeautifulSoup(original_about(), 'html.parser')
        soup.select_one('.page-intro p').string = 'Security research, teaching and campus life have shaped my time at Binghamton, from undergraduate computer vision to embedded systems and a computer science master’s degree.'
        paragraphs = soup.select('.about-layout .measure > p')
        copies = ['Binghamton has been home to several different parts of my life: computer science research, the CTF club, teaching and many campus tours. Hardware security, embedded systems and the security of AI on devices now sit at the center of my academic work.', 'That direction began with a baseball computer-vision project in First-year Research Immersion, working with Dr. Umur Ciftci. Joining Binghamton’s first eCTF team later brought reverse engineering and hardware experiments into the picture, with a way to investigate the security assumptions inside an actual device.', 'Software development has been another part of that path, through Binghamton Marketplace and a summer in Cape Town studying full-stack development and interning at Soapbox SA. Outside the internship, that trip meant hiking Table Mountain and exploring a city I had traveled to on my own.', 'As a senior tour guide, I meet prospective students and families, answer their questions about Binghamton and help train new guides. Together with teaching and mentoring, those conversations are a substantial part of my campus experience.']
        for node, copy in zip(paragraphs, copies):
            node.string = copy
        for img in soup.select('.degree-frame img'):
            if 'masters' in img['src']:
                img['alt'] = 'Sammy at her master’s graduation, wearing a black sari beside Binghamton’s Bearcat statue'
            else:
                img['alt'] = 'Sammy at her bachelor’s graduation, wearing a green gown against a Binghamton University backdrop'
        for fig in soup.select('.degree-frame'):
            fig.select_one('figcaption').string = 'Master’s graduation · Binghamton University.' if 'masters' in fig.img['src'] else 'Bachelor’s graduation · Binghamton University.'
            fig.a['aria-label'] = fig.img['alt'] + ' — open full-size image'
        community = next((s for s in soup.select('section.two-column') if s.h2 and 'Teaching' in s.h2.text), None)
        if community:
            community.select_one('p').string = 'Teaching and community work run alongside the technical projects: co-leading the CTF club, mentoring undergraduate researchers, teaching with Girls Who Code, and supporting students through orientation and professional-development workshops.'
        conference = f"""<section class="conference-chapter" id="ghc"><div class="conference-intro"><h2>Grace Hopper Celebration</h2><p>Grace Hopper Celebration brought another side of the computing community into view, beyond the lab, the classroom and competition weekends. These photographs hold both parts of that experience: time with other women in computing and a moment exploring the conference.</p></div><div class="conference-gallery">{b.figure('../', 'ghc-group.webp', 'Sammy with a group of women at Grace Hopper Celebration', 'Grace Hopper Celebration · With the computing community.')}{b.figure('../', 'ghc-portrait.webp', 'Sammy in a red blouse at an Uber exhibit during Grace Hopper Celebration', 'Grace Hopper Celebration · Exploring the conference.')}</div></section>"""
        education = soup.select_one('#education')
        education.insert_after(BeautifulSoup(conference, 'html.parser'))
        return str(soup)
    b.about = about
    original_shell = b.shell

    def shell(route, title, description, body):
        soup = BeautifulSoup(original_shell(route, title, description, body), 'html.parser')
        old_footer = soup.select_one('footer')
        old_footer.replace_with(BeautifulSoup(contact_markup(b.P), 'html.parser'))
        contact_script = soup.new_tag('script', src='../' * len([part for part in route.split('/') if part]) + 'assets/contact.js')
        contact_script['defer'] = ''
        soup.body.append(contact_script)
        for anchor in soup.select('main a.text-link'):
            if anchor.find_parent(['h1', 'h2', 'h3', 'figure', 'nav']):
                continue
            anchor['class'] = list(dict.fromkeys(anchor.get('class', []) + ['action-link']))
        for aside in soup.select('.story-sidebar'):
            for li in aside.select('li')[4:]:
                li.decompose()
        if route == 'projects/ectf-2026/':
            result = soup.new_tag('p', attrs={'class': 'opening-result'})
            result.string = 'Individual contribution: 24 flags across eight teams. Team result: 57 flags from 14 targets, 13th of 161 internationally and first in New York State.'
            soup.select_one('.story-intro').append(result)
        if route.startswith('projects/') and route != 'projects/':
            slug = route.split('/')[1]
            project = b.BY_SLUG.get(slug)
            if project and project['links']:
                item = project['links'][0]
                action = BeautifulSoup('<div class="actions">' + b.link(item['url'], item['label'], 'button') + '</div>', 'html.parser')
                soup.select_one('.story-intro').append(action)
        for anchor in soup.select('.project-row > div > a.action-link'):
            title = anchor.parent.select_one('h2').get_text(strip=True)
            anchor.string = 'Explore ' + title
        for p in soup.select('p'):
            if p.string:
                text = p.string
                replacements = {'I joined the red team in Binghamton’s first season in 2025 and returned as a co-lead in 2026, working on firmware defenses, protocol analysis and exploit tooling.': 'Binghamton’s first eCTF season in 2025 introduced me to red-team analysis. Returning as a co-lead in 2026 extended that work into firmware defenses, protocol analysis and exploit tooling.', 'As a BT2 member in October 2025, I investigated DNS and service-connectivity issues and shared traffic indicators with the Linux, Windows and network defense teams.': 'BT2’s live defense in October 2025 depended on keeping services reachable while investigating suspicious traffic. My work connected DNS and connectivity checks with indicators shared across the Linux, Windows and network teams.', 'My teaching includes the CTF club, first-year research mentoring and Girls Who Code. I also contribute through academic review service and campus leadership.': 'Teaching through the CTF club, first-year research mentoring and Girls Who Code has grown alongside academic review service and campus leadership.', 'I annotated 220 images in Roboflow, prepared training and evaluation splits, and fine-tuned a pretrained detector in Google Colab. Our project combined detector outputs with pose estimation and camera geometry; the full final poster is available alongside the project account.': 'Preparing 220 annotated images in Roboflow, organizing training and evaluation splits, and fine-tuning a pretrained detector in Google Colab formed my part of the pipeline. The team then connected detector outputs with pose estimation and camera geometry; the full final poster sits alongside the project account.'}
                if text in replacements:
                    p.string = replacements[text]
        intro = soup.select_one('.page-intro p')
        if route == 'teaching/' and intro:
            intro.string = 'Programming and security projects provide a shared thread through the CTF club, undergraduate research mentoring and Girls Who Code, with service and campus leadership alongside the teaching.'
        return str(soup)
    b.shell = shell
