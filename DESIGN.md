---
name: Sammy's academic website
description: Dawn-blue academic portfolio with navy typography, tangerine controls and real photography.
colors:
  dawn: '#d6e7f4'
  navy: '#142d4e'
  ink-soft: '#334d68'
  paper: '#e5f0f8'
  blue: '#bdd5e7'
  rule: '#9fbbd1'
  orange: '#f28c28'
  orange-hover: '#f6a249'
typography:
  display:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: clamp(2.5rem,5.3vw,4.5rem)
    fontWeight: 700
    lineHeight: 1.13
    letterSpacing: -.035em
  headline:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: clamp(2.5rem,5.2vw,4.6rem)
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -.025em
  section:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: clamp(1.7rem,3vw,2.4rem)
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -.025em
  title:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: 1.3rem
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -.025em
  body:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.7
  label:
    fontFamily: '''Noto Sans'', sans-serif'
    fontSize: .86rem
    fontWeight: 400
    lineHeight: 1.7
  button:
    fontFamily: '''Noto Sans'', sans-serif'
    fontWeight: 700
    lineHeight: 1.7
rounded:
  control: 6px
  button: 7px
  supporting-image: 8px
  image: 12px
spacing:
  text: 1rem
  item: 1.5rem
  pair: 2rem
  row: 32px
  compact-section: 44px
  media-gap: 48px
  section: 64px
  column-gap: 76px
components:
  button-primary:
    backgroundColor: '{colors.orange}'
    textColor: '{colors.navy}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: .75rem 1.15rem
  button-primary-hover:
    backgroundColor: '{colors.orange-hover}'
  button-outline:
    backgroundColor: transparent
    textColor: '{colors.navy}'
    rounded: '{rounded.control}'
    padding: .35rem .8rem
  category-filter:
    backgroundColor: transparent
    textColor: '{colors.navy}'
    rounded: '{rounded.control}'
    padding: .5rem .85rem
  category-filter-selected:
    backgroundColor: '{colors.orange}'
    textColor: '{colors.navy}'
  category-filter-hover:
    backgroundColor: '{colors.blue}'
  photo-frame:
    backgroundColor: '{colors.paper}'
    padding: 12px 12px 14px
  project-thumbnail:
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.image}'
    height: 186px
    width: 100%
---

# Design System: Sammy's academic website

## Overview

**Creative North Star: "Dawn-blue academic portfolio"**

A quiet, approachable academic portfolio built around a continuous dawn-blue field, dark navy writing and small tangerine controls. Noto Sans gives the large introductions and long-form research stories a shared, direct voice. Real portraits, team photographs and clearly identified technical figures supply the human and evidential detail.

The visual rhythm comes from generous spacing, clear heading scales and thin rules. Most content remains on the page background; pale paper frames and soft offset shadows are reserved for personal photographs and the expanded mobile menu. This document records the implemented site, rather than a new visual direction.

**Key Characteristics:**

- Continuous blue canvas with readable navy text.
- Bold, compact headings above relaxed reading copy.
- Editorial rows and thin dividers rather than repeated raised cards.
- Real imagery, with softly tilted paper frames for personal photographs.
- Restrained motion and visible keyboard focus.

## Colors

A cool blue surface family keeps the site calm; warm tangerine marks actions and selection. Token values in the frontmatter are the source of truth and mirror `site/assets/site.css`.

### Primary

- **Tangerine (`orange`):** primary action backgrounds, selected category controls, selection highlight and the small brand dot. The lighter hover variant belongs only to primary buttons.

### Neutral

- **Dawn Blue (`dawn`):** continuous page canvas.
- **Deep Navy (`navy`):** headings, body copy, links, control outlines and focus rings.
- **Soft Ink (`ink-soft`):** captions, dates, context and supporting text.
- **Pale Blue Paper (`paper`):** photograph mats, expanded mobile navigation and diagram surfaces.
- **Mid Blue (`blue`):** diagram shapes, unselected-filter hover and scrollbar track.
- **Blue Rule (`rule`):** thin section, row and header dividers.

**The Navy Writing Rule.** Use navy for primary writing and control labels, with soft ink for secondary context. Tangerine is an action or selection fill, never body text; pale blue never carries white text.

## Typography

**Display Font:** Noto Sans with sans-serif fallback.  
**Body Font:** Noto Sans with sans-serif fallback.

The locally hosted regular and bold faces use font-display swap. A single family carries the portfolio: broad bold headings, ordinary sentence-case labels and comfortable paragraph leading. No mono or ornamental display face is present.

- **Display:** the homepage name uses the frontmatter display token; its second line is smaller (0.78em on desktop). It becomes a fixed, compact scale across narrow breakpoints.
- **Headline:** general page titles use the headline token. Story titles use a related clamp (`clamp(2.4rem,5vw,4.1rem)`).
- **Section:** major sections use the section token. Individual reading rows and story sections use smaller contextual headings.
- **Title:** the base third-level heading; featured project titles can be larger to distinguish their role.
- **Body:** the body token drops to 16px at the narrow breakpoint. Most reading copy is limited to 70ch; supporting copy often uses shorter measures.
- **Label:** understated sentence-case context, dates and captions, usually in soft ink. Primary control labels use bold body type.

The hierarchy is contextual rather than a fixed modular scale. Preserve the source's responsive overrides when extending an existing page.

## Layout

The centered container is capped at 1200px, with 48px side gutters on wide layouts. Gutters become 32px at 1050px and 20px at 800px and below. Header height steps from 102px to 82px. Major homepage sections use the section spacing token and a thin top rule; narrow sections tighten to the compact-section token.

Desktop layouts combine unequal editorial columns, paired summaries and illustrated project rows. The hero uses a 1.7:1 grid; research and teaching use a narrow section heading beside broader content. The project index uses a 300px thumbnail column and flexible text with a 44px gap. Detail stories combine a 240px in-page navigation column with a reading column, separated by 64px. Mentions and experience use aligned date and content columns.

At 1050px, gaps and fixed image columns contract. At 800px, research and teaching become single-column, detail navigation moves above the story, and the mobile navigation control appears when JavaScript is available. At 580px, the hero, project rows, dated rows, feature work and about layouts stack; the portrait follows the introduction. The homepage name has a further adjustment at 360px. At 1400px and above, the hero gap expands; the portrait stays capped at 350px on desktop. These are component-specific breakpoints, not a replacement grid system.

## Elevation & Depth

Most surfaces are flat. Tone, spacing and fine blue rules distinguish content. A shared soft navy shadow gives pale paper photograph frames a little physical depth; the expanded mobile menu uses the same shadow. Personal frames rotate gently in opposite directions, while research and team photographs remain square to the layout.

**The Reading Surface Rule.** Keep ordinary reading content flat on the dawn-blue canvas. Reserve the shared soft shadow for paper-framed personal photographs and the expanded mobile menu.

The portrait settles once over 850ms using the shared easing curve. It starts visible with a small vertical and rotational offset. Link arrows shift horizontally on hover over 0.25s. Exact shadows, keyframe endpoints and motion tokens live in `.impeccable/design.json`.

**The Visible Content Rule.** Content is visible before animation. Reduced motion removes animations and transitions and disables smooth scrolling.

## Shapes

Small, gently rounded controls use the control and button radii. Project thumbnails and major photo covers use the image radius; supporting story images use the smaller supporting-image radius. Paper photograph frames have square outer corners, inset mats and captions beneath. The tiny circular tangerine brand dot is the only recurring purely decorative mark. Borders and separators are thin navy or blue rules; there is no pill-shaped navigation or decorative blob vocabulary.

## Components

### Buttons and text links

Primary actions are tangerine with bold navy labels, the button radius and the frontmatter padding. They have a minimum height of 48px and lighten on hover. The header CV action is a transparent navy-outlined control with the control radius. Inline links retain underlines; arrow links place a small line arrow after the label and move it on hover. Global focus uses a navy outline (3px) offset from the target (5px). Disabled buttons reduce opacity to 0.6 and use the default cursor. The source does not define a separate pressed-button visual.

### Project filters

Category controls are compact navy-outlined buttons with a minimum height of 44px. Unselected hover uses mid blue; the selected state uses tangerine and bold text and keeps that fill on hover. Selection is expressed through `aria-pressed`; a polite live count reports the result. With JavaScript unavailable, the controls are hidden and all stories remain visible. These are functional filters, not decorative tags.

### Reading rows and imagery

Project rows pair real photographs or precise diagrams with context, a linked title, a short description and a story link. A top rule separates each row; ordinary rows have no background panel or shadow. Desktop thumbnails crop photographs while diagrams use contain. On narrow screens, image and text stack. Publication previews use a related text-only reading pattern with a rule between entries.

Personal portraits use pale blue paper mats, captions, slight rotation and the shared shadow. The professional portrait uses a 4:5 crop on desktop and a shorter crop on narrow screens. Candid imagery uses an opposing tilt. Full story covers preserve complete evidence with contain; image links open the full-size asset.

### Navigation

The desktop header places the bold Sammy wordmark and tangerine dot opposite a restrained text navigation row and outlined CV link. The current top-level page is underlined. At 800px and below, JavaScript enables a Menu button and a pale paper dropdown; Escape closes it and restores focus to the button, outside clicks and link activation close it, and returning to desktop resets it. Without JavaScript, the links remain visible and wrap. The header is not sticky.

### Forms

No text fields or submission form are implemented. Contact is a direct email link; this document does not introduce an unbuilt form system.

## Do's and Don'ts

### Do:

- Do keep primary text navy and secondary context in soft ink on the blue canvas.
- Do use tangerine for primary actions and the selected project filter.
- Do preserve generous section spacing, thin dividers and readable text measures.
- Do use real photography and explicitly identified technical figures.
- Do retain visible keyboard focus and the reduced-motion treatment.
- Do stack reading layouts and media into a comfortable single column on narrow screens.

### Don't:

- Don't use white text on pale blue or orange for body copy.
- Don't turn ordinary reading rows into a wall of elevated cards.
- Don't fabricate photographs or interface screenshots to fill missing evidence.
- Don't hide copy behind scroll-triggered entrances or add bouncing decoration.
- Don't introduce a terminal aesthetic or a second type family into this system.


### Contact and project-content revision

The shared footer is now explicitly named Contact and has the `contact` anchor target. Say hello and Contact navigation links scroll to it. Email and LinkedIn appear together, with a bordered email-copy control and a polite status message for success or clipboard failure. Project prose uses connected technical explanations rather than promotional fragments. Project detail pages may include a full-poster preview with a PDF download. Actual team photographs replace the Soapbox schematic and illustrate Binghamton Marketplace. The palette and typography remain unchanged.


## Approved editorial design, December 2026
The approved design uses Noto Serif Display headings, broader continuous reading chapters, dawn-blue body surfaces and navy feature bands, with tangerine primary actions. One shared navy contact component fixes sizing across pages; the email address itself copies to the clipboard and announces success without an extra button. The undergraduate, master's and Grace Hopper Celebration photographs are included in About. Additional software and write-ups are removed from Projects. Existing FRI teaching imagery and the complete poster presentation remain unchanged. The user approved applying this design to the live GitHub Pages site.
