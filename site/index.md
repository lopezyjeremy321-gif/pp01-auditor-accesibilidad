---
title: "WCAG 2.2 audit tool for online stores | Jeiperd"
description: "Case study: a WCAG 2.2 AA audit tool (Playwright, axe-core) found 40 of 40 seeded barriers in a demo store. See before and after. Book a 15-min call."
url: "https://pp01-wcag-auditor.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

# WCAG 2.2 audit tool for online stores: 40 of 40 barriers found

I built a fictional Dominican crafts store, broke it in 40 realistic ways, then built the tool that finds the barriers and the fixed version that passes. Everything below was measured by a script, not estimated.

40/40

seeded barriers detected

100%

detection rate

0

issues left after the fix

✓

keyboard-only checkout: passes

## Before / After

### Before: the broken store

193 instances of 33 issue types across 4 pages and their interactive states. Try buying a vase with only the Tab key.

[Open the store](antes/)[Report (EN)](informe/antes/en.html)[Informe (ES)](informe/antes/es.html)[PDF](informe/antes/audit-en.pdf)

### After: the fixed store

Same design, same content. 0 automated findings, full purchase with the keyboard, captions in EN and ES, no CAPTCHA puzzle.

[Open the store](despues/)[Report (EN)](informe/despues/en.html)[Informe (ES)](informe/despues/es.html)[PDF](informe/despues/audit-en.pdf)

## Why store owners care

- UsableNet counted 5,114 digital accessibility lawsuits in the US in 2025, about 64% against companies under $25M in revenue. [Source](https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text)
- The European Accessibility Act applies since 28 June 2025 to B2C e-commerce; only micro-enterprises providing services (under 10 staff and €2M) are exempt. [Source](https://eur-lex.europa.eu/eli/dir/2019/882/oj)
- The FTC fined accessiBe $1M in 2025 for claiming its overlay made sites WCAG compliant. Overlays are not a fix. [Source](https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million)

## How the auditor works

-

### Crawl pages and states

Playwright opens each page, then the menu, the dialog and the form with errors, because many barriers only exist in those states.

-

### axe-core + 11 custom checks

axe-core covers the rule-based part; custom checks cover focus visibility, focus in dialogs, moving content, captions, language of parts, dragging and cognitive tests.

-

### Evidence and fixes

Every finding gets a screenshot, the failing HTML, the WCAG criterion and a code fix, in English and Spanish.

-

### Manual pass and monitoring

A 12-point manual checklist (keyboard, NVDA/VoiceOver, zoom, reflow) and a weekly re-audit that flags regressions.

## The 40 seeded barriers

| ID | WCAG | Barrier | Page | Detected |
| F01 | 3.1.1 | Page has no lang attribute | index | found |
| F02 | 1.1.1 | Logo image has no alt text | index | found |
| F03 | 4.1.2 | Icon-only cart button has no accessible name | index | found |
| F04 | 1.4.3 | Hero subtitle has low contrast | index | found |
| F05 | 2.2.2 | Carousel auto-rotates with no way to pause | index | found |
| F06 | 1.1.1 | Carousel slide image has no alt text | index | found |
| F07 | 2.4.3 | Newsletter modal does not move or keep focus | index | found |
| F08 | 4.1.2 | Modal close button is an unlabeled icon | index | found |
| F09 | 4.1.2 | Newsletter email field has no label | index | found |
| F10 | 2.4.4 | Social icon links have no accessible name | index | found |
| F11 | 1.3.1 | Content sits outside any landmark | index | found |
| F12 | 2.4.7 | Focus outline removed site-wide | index | found |
| F13 | 2.4.3 | Positive tabindex breaks the tab order | index | found |
| F14 | 3.1.2 | Spanish paragraph not marked with lang=es | index | found |
| F15 | 1.3.1 | Heading levels skip from h1 to h4 | index | found |
| F16 | 1.3.1 | role=menu contains plain links | index | found |
| F17 | 2.5.8 | Social icons are 14 px targets packed together | index | found |
| F18 | 1.3.1 | Empty heading used as a spacer | index | found |
| F19 | 4.1.2 | Filter checkboxes have no labels | productos | found |
| F20 | 4.1.2 | Sort select has no label | productos | found |
| F21 | 1.1.1 | Product card images have no alt text | productos | found |
| F22 | 1.4.3 | Prices have low contrast | productos | found |
| F23 | 1.3.1 | Size table has no header cells | productos | found |
| F24 | 2.1.1 | 'Add' controls are clickable divs, not reachable by keyboard | productos | found |
| F25 | 1.3.1 | List contains div children | productos | found |
| F26 | 4.1.2 | Focusable link inside aria-hidden region | productos | found |
| F27 | 4.1.2 | Gallery thumbnail buttons have no names | producto | found |
| F28 | 1.2.2 | Product video has no captions | producto | found |
| F29 | 2.5.7 | Quantity can only be set by dragging | producto | found |
| F30 | 4.1.2 | aria-pressed has an invalid value | producto | found |
| F31 | 4.1.2 | Size-guide iframe has no title | producto | found |
| F32 | 1.4.4 | Viewport blocks zoom (user-scalable=no) | producto | found |
| F33 | 1.4.3 | Description text has low contrast | producto | found |
| F34 | 4.1.2 | Checkout fields have no labels | checkout | found |
| F35 | 3.3.1 | Error messages are not tied to their fields | checkout | found |
| F36 | 3.3.8 | Puzzle CAPTCHA required to place the order | checkout | found |
| F37 | 1.3.5 | Invalid autocomplete value | checkout | found |
| F38 | 2.4.2 | Page has no title | checkout | found |
| F39 | 1.3.1 | Shipping radios have no group label | checkout | found |
| F40 | 1.4.3 | 'Place order' button has low contrast | checkout | found |

## Honest limits

I seeded these barriers and built the detector, so 100% here is a best case. On real sites automated tools find only part of the problems, which is why every audit includes the manual checklist and a screen reader pass.

This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance.

## Want this for your store?

I audit, fix and monitor WCAG 2.2 AA for e-commerce sites in English and Spanish.

[Book a 15-minute call](https://cal.com/viralclip-studio/15min)

## Frequently asked questions

### What does this WCAG auditor check beyond what axe-core finds?

Eleven custom checks: focus visibility, focus in dialogs, moving content, captions, language of parts, dragging and cognitive tests. It also opens menus, dialogs and forms with errors, because many barriers only exist in those states.

### Will an automated accessibility audit find every barrier on my real online store?

No. On real sites automated tools find only part of the problems; the 100% here is a best case because I seeded the barriers and built the detector. That is why every audit includes a 12-point manual checklist and a screen reader pass.

### What do I get for each accessibility issue the audit finds on my store?

A screenshot, the failing HTML, the WCAG criterion and a code fix, in English and Spanish. A weekly re-audit can then flag regressions.

### Is Casa Tamarindo a real store or a client?

No. Casa Tamarindo is a fictional Dominican crafts store built for this case study, and no real customer data was used.

### Can an accessibility overlay widget fix my store instead of an audit?

No, overlays are not a fix. The FTC fined accessiBe $1M in 2025 for claiming its overlay made sites WCAG compliant.

### Does the audit report mean my store is legally compliant?

No. The report documents conformance findings at a point in time; it is not a legal sign-off or a promise of compliance.

### What does it mean for an online store to follow WCAG 2.2 level AA?

WCAG 2.2 is the W3C's web accessibility guideline, and AA is the middle level that companies and regulations usually use as the reference. It covers things like contrast, keyboard use, alt text, captions and understandable forms.

### How many accessibility barriers did the auditor find in the demo store?

All 40 barriers seeded on purpose, 40 out of 40, and after fixing them there were 0 automated findings. A script measured it; it is not an estimate.

### How many accessibility problems did the broken store have in total?

193 instances of 33 problem types across 4 pages and their interactive states, because the same barrier repeats across many elements.

### Which pages of the Casa Tamarindo store did the audit cover?

The homepage, the product listing, the product page and checkout, each also with its menu open, its dialog open or its form showing errors.

### Can you buy from the fixed store using only the keyboard?

Yes, the full purchase works with the keyboard alone in the fixed version. In the broken version, for example, the add buttons were built with divs and did not respond to the keyboard.

### What Lighthouse accessibility score did the case page, the store and the report get?

100 out of 100 on all three: the case page, the fixed store and the report. Lighthouse is a useful signal, but it does not replace manual review.

### Which tools does this accessibility auditor use under the hood?

Playwright with Chromium to open pages and their states, axe-core 4.14 for automated rules and 11 custom checks for what axe does not test.

### Can the auditor's custom checks give false positives?

They can, because they are heuristics; that is why each finding from those checks gets confirmed by hand before it is accepted.

### How do you know the 100% detection rate is not inflated?

Each barrier is marked on its exact element, and detection counts only when the rule points at that node, not when the rule shows up anywhere on the page.

### In what format and languages does the accessibility report come?

In HTML and PDF, in English and Spanish. You can open the sample report for the broken store and the one for the fixed store from the case page.

### What does the 12-point manual review checklist include?

Keyboard-only checkout, focus order and visibility, screen reader, zoom and reflow, text spacing, alt text quality, captions, Spanish content, error messages, flashing, touch target size and help in a consistent place.

### Which screen readers are used to test the store in the manual review?

NVDA with Firefox and VoiceOver with Safari, checking the names, roles, states and announcements of each control.

### What is reflow and why is the store tested at 400% zoom?

Reflow means content rearranges without being lost or forcing horizontal scrolling at 320 CSS px. It is tested at 200% and 400% because many people with low vision browse that way.

### How does the weekly accessibility monitoring work?

The site is re-audited and compared with the previous audit; if new problems appear, the comparison fails and flags them. In the demo it runs every Monday with GitHub Actions on the fixed store.

### What is the WCAG auditor's prospecting mode?

An automated, partial check of a single page, the homepage, in one visit like a normal visitor: it respects robots.txt, does not crawl or submit forms and produces a 2-page PDF. It is not an audit.

### Does the auditor detect whether my store has an accessibility overlay widget installed?

Yes, prospecting mode recognizes known overlays such as accessiBe, UserWay, AudioEye or EqualWeb and notes it in the PDF, pointing out that an overlay does not make a site conform to WCAG.

### Can I use this auditor to check another company's website?

Only the demo store, your own sites or sites with written permission from the owner. Prospecting mode is limited to one visit to the homepage.

### Is the WCAG auditor open source?

Yes, the code is published under the MIT license, so you can read it and run it on your own sites.

### How do I run the accessibility auditor myself on my computer?

Install the dependencies with pip, install Chromium through Playwright and run the audit command with the base URL and a config file; then report builds the report and compare detects regressions.

### Does the Casa Tamarindo demo store process real payments?

No. There are no real payments or customer data; the checkout form exists only to show barriers such as unlabeled fields or poorly linked errors.

### Why is low-contrast text an accessibility problem?

Because it is hard to read with low vision, in sunlight or on poor screens. Criterion 1.4.3 generally asks for a 4.5 to 1 contrast ratio for normal text and 3 to 1 for large text.

### Why does an auto-rotating carousel with no pause button fail WCAG?

Criterion 2.2.2 requires a way to pause, stop or hide content that moves on its own for more than a few seconds, because it distracts and keeps many people from reading in time.

### Is a puzzle CAPTCHA at checkout an accessibility barrier?

Yes. WCAG 2.2 criterion 3.3.8 says not to require a cognitive test, like solving a puzzle, without offering an alternative. The fixed store checks out without any puzzle.

### What does WCAG 2.2 require when an action can only be done by dragging?

Criterion 2.5.7 asks for a single-pointer alternative, such as plus and minus buttons. In the broken store the quantity could only be changed by dragging.

### How large should buttons and touch icons be under WCAG 2.2?

Criterion 2.5.8 generally asks for targets of at least 24 by 24 CSS px or enough spacing between them. In the broken store the social icons were 14 px and packed close together.

### What happens if my site removes the focus outline with CSS?

Keyboard users can no longer see where they are, which fails criterion 2.4.7. It is barrier F12 in the demo store, fixed by giving focus a visible style instead of removing it.

### Why should a bilingual store mark the language of each part of the text?

So the screen reader pronounces it correctly: the page declares its language (3.1.1) and passages in another language carry their own lang (3.1.2). Otherwise a Spanish paragraph is read with an English voice.

### Do the product videos in my store need captions?

Yes, criterion 1.2.2 requires captions for the audio in prerecorded video. The fixed store includes captions in English and Spanish.

### Why shouldn't the mobile viewport tag block zooming?

Because it stops people who need it from enlarging text, which conflicts with criterion 1.4.4 on resizing text. It is barrier F32 in the demo store.

### How should checkout form errors be shown to be accessible?

Each error should be identified in text and tied to its field (3.3.1), explain how to fix it and not erase what the person already typed.

### What alt text do product images need?

An alt that describes the function or the product (1.1.1); purely decorative images are hidden from screen readers. The manual review checks the quality of the alt, not just that it exists.

### What does the European Accessibility Act say about online stores?

It applies to B2C e-commerce since June 28, 2025, and only service microenterprises with fewer than 10 employees and €2M are exempt. This is not legal advice; check your case with a lawyer.

### Does it matter if my store's headings jump from h1 to h4?

Yes, because screen reader users navigate by headings and a jump like that implies sections that do not exist (1.3.1). Levels should follow the real structure, and empty headings should not be used as spacers.

### Is a small store safe from accessibility claims just because it is small?

It is unwise to assume so: per the UsableNet figure cited on the page, about 64% of 2025 US lawsuits targeted companies with under $25M in revenue. For your specific case, ask a lawyer.

### How do I hire an accessibility audit for my online store?

Book a 15-minute call from the page. The service audits, fixes and monitors WCAG 2.2 AA on online stores, in English and Spanish.

### Besides auditing, do you also fix the accessibility problems in my store?

Yes, the service covers auditing, fixing and monitoring. In the demo case, the fixed store keeps the same design and content and goes from 40 barriers to 0 automated findings.

### What does a full audit add over the quick one-page check?

It covers every template and state (menus, cart, checkout, forms), tests with keyboard and screen reader, delivers a prioritized fix list with code and re-tests after fixes.

### Does zero automated findings mean my site is accessible?

No. It means the automated rules found nothing; before claiming conformance the manual checklist has to be completed, because many barriers can only be judged by a person.

### Can I see a sample WCAG audit report before hiring?

Yes, the page links the report for the broken store and the one for the fixed store, in HTML and PDF, in English and Spanish. Both are for the fictional Casa Tamarindo store.

### What changed between the store before and after the fixes?

Same design and content, but with 0 automated findings, full keyboard checkout, captions in English and Spanish and no puzzle CAPTCHA at checkout.

### Which new criteria does WCAG 2.2 add compared with WCAG 2.1?

Among others, focus not obscured, dragging alternatives (2.5.7), minimum target size (2.5.8), consistent help (3.2.6) and accessible authentication (3.3.8). Several of them appear among the demo store's barriers.

### Why doesn't a button built with a div work for keyboard users?

A div does not receive focus or respond to Enter or Space by default, so it fails criterion 2.1.1. The fix is to use a real button element.

### What happens when a modal does not move or hold keyboard focus?

Keyboard and screen reader users end up behind the modal without knowing it opened, which breaks focus order (2.4.3). The custom check flags a leak if focus lands on the page behind.

### Is an email field without a label a problem even if it has placeholder text?

Yes, the field needs an accessible name, usually an associated label; placeholder text disappears while typing and screen readers do not always announce it. In the demo it is barrier F09.
