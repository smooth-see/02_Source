import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]
fr=[('FR-01','Present a short introduction and identity.'),('FR-02','Show KBTU, Information Systems, school and previous lyceum.'),('FR-03','Describe all listed completed subjects accurately.'),('FR-04','Present four projects with supplied source links and clear team attribution.'),('FR-05','Present boxing, First-Class Athlete rank, football and gym interests.'),('FR-06','Present the stated goal of an IT job after university.'),('FR-07','Offer English, Kazakh, Russian and Georgian essential content and metadata.'),('FR-08','Provide language selection and section navigation on every language page.'),('FR-09','Provide a public GitHub professional link and privacy statement.'),('FR-10','Filter projects by all, software and applied AI with accessible state.'),('FR-11','Provide usable mobile navigation and keyboard operation.'),('FR-12','Provide a recoverable missing-page experience and graceful JS failure.')]
nfr=[('NFR-01','Responsive: no horizontal page overflow at 360, 390, 768 and 1440 CSS pixels; readable stacked layouts.'),('NFR-02','Usability: clear heading hierarchy, consistent sections and reachable professional links.'),('NFR-03','Accessibility: labelled navigation, visible focus, skip link, alt text, native controls and reduced-motion support; target WCAG 2.2 AA, without claiming certification.'),('NFR-04','Privacy: omit exact birthday, private IDs, grades, address, phone and third-party personal details; no tracking or form data.'),('NFR-05','Security: HTTPS at launch, no secrets, no third-party runtime dependencies, escaped generated text and safe outbound links.'),('NFR-06','Performance: local SVGs, no web fonts, lazy below-fold artwork; initial uncompressed local assets plus HTML under 150 KiB.'),('NFR-07','Maintainability: one translation dictionary, one template, shared CSS/JS, README, AGENTS, editable diagrams and reproducible checks.'),('NFR-08','Dependability: essential content and language links work without JS; backup source, tag release and distinguish external service failures.')]
stories=[
('US-01','As an internship reviewer, I want a concise introduction so I can understand Sayak’s interests.', 'AC-01','Given any language page, when it loads, then one H1 and the introduction identify Sayak and Information Systems.','FR-01','T-01'),
('US-02','As a reviewer, I want education and subjects so I can assess the academic foundation.','AC-02','Given the education section, when inspected, then KBTU, major, school, lyceum, 2024 graduation and nine course entries are present.','FR-02,FR-03','T-02'),
('US-03','As a technical reviewer, I want project evidence and honest attribution.','AC-03','Given projects, when all work is selected, then four cards, supplied links and the team contribution are visible.','FR-04','T-03'),
('US-04','As a visitor, I want personal interests and future plans.','AC-04','Given beyond/future sections, when read, then the stated sporting history and IT employment goal appear without invented claims.','FR-05,FR-06','T-04'),
('US-05','As a multilingual visitor, I want a complete version in my preferred language.','AC-05','Given any of four language links, when followed, then content, navigation, metadata and html lang match the selected language.','FR-07','T-05'),
('US-06','As a visitor, I want to retain my place while switching languages.','AC-06','Given #projects, when a language is changed with JS available, then the new page retains #projects; without JS, the full page still opens.','FR-08','T-06'),
('US-07','As a recruiter, I want a professional link and clear privacy information.','AC-07','Given contact, when inspected, then GitHub and a truthful privacy disclosure are available without exposing phone/email/private IDs.','FR-09,NFR-04','T-07'),
('US-08','As a visitor, I want to narrow the project list.','AC-08','Given all projects, when software or AI is selected, then exactly two matching cards remain and aria-pressed/status update; all restores four.','FR-10','T-08'),
('US-09','As a mobile visitor, I want access to every section.','AC-09','Given a narrow screen, when menu is activated, then all five links appear; Escape closes the menu and returns focus; links remain accessible without JS.','FR-11','T-09'),
('US-10','As a visitor using assistive technology, I want clear structure and keyboard access.','AC-10','Given keyboard navigation, when Tab is used, then a visible skip link, focus indication and operable native controls are available.','NFR-02,NFR-03','T-10'),
('US-11','As a visitor on a small device, I want a readable layout.','AC-11','Given 360/390/768/1440px widths, when each language is viewed, then the page does not overflow horizontally.','NFR-01','T-11'),
('US-12','As a visitor, I want reliable and secure pages.','AC-12','Given generated pages, when inspected, then no missing local assets, unsafe target links, injected markup or secret files are found.','NFR-05','T-12'),
('US-13','As a visitor, I want quick loading.','AC-13','Given a cold initial page, when local resource sizes are summed, then total is under 150 KiB and no external fonts/runtime scripts load.','NFR-06','T-13'),
('US-14','As a maintainer, I want reproducible changes.','AC-14','Given the repository, when the documented build/check commands run, then pages regenerate deterministically and tests record results.','NFR-07','T-14'),
('US-15','As a visitor, I want content even if enhancement fails.','AC-15','Given JS unavailable, when pages are loaded, then all projects and language/section links are in the HTML; the custom error page links to each locale.','FR-12,NFR-08','T-15'),
('US-16','As an evaluator, I want an authentic live release.','AC-16','Given the InfinityFree public HTTPS URL, when opened, then all four locales, section paths, assets and mobile views work and launch evidence identifies the final commit.','NFR-05,NFR-08','T-16'),
('US-17','As a visitor across browsers, I want the same core experience.','AC-17','Given Chrome and Safari, when opened, then essential content, language switching and navigation render and operate in each.','NFR-01,NFR-08','T-17')]
obj={'date':'2026-12-06','functional':[{'id':i,'requirement':t} for i,t in fr],'nonfunctional':[{'id':i,'requirement':t} for i,t in nfr],'stories':[dict(zip(['id','story','ac_id','acceptance','requirements','test'],s)) for s in stories]}
(P/'docs/requirements.json').write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
text='''# Requirements baseline and Agile plan

Audience: internship recruiters, university assessors and technical peers.
Goals: understand Sayak, inspect truthful learning evidence, choose a language and find a professional profile.
Scope: one-page portfolio per language, five navigable sections plus future plans, four projects, GitHub contact, privacy.
Constraints: original individual work, free InfinityFree subdomain and HTTPS, no paid hosting/domain/AI purchases, complete EN/KK/RU/KA, desktop/mobile, deadline 6 December 2026 23:59:59 (assignment).
Exclusions: login/admin, payments, collecting messages, copied portraits, CV certificates, invented results or employment dates. Exact birthday is omitted despite being supplied.

User clarification (6 December 2026): teacher checkpoints and testing with another person were cancelled. They are excluded; no approvals or participant evidence are invented. Four languages extend the original three-language brief. The user confirmed the goal of a job in IT after university and use of supplied links.

Process note: the assignment and user's biography were reviewed before implementation. The stable-ID register was formalised after the first prototype; no claim of prior teacher approval is made.

## Prioritized backlog and two iterations

| Backlog | Priority | Iteration | Result |
|---|---|---|---|
| BL-01 Truthful profile, education, subjects, hobbies and plans | Must | 1 | Four complete static pages |
| BL-02 Four-language dictionary and consistent semantic template | Must | 1 | EN/KK/RU/KA, UTF-8 and metadata |
| BL-03 Original visual identity and project evidence | Must | 1 | Editorial layout and five original SVG artworks |
| BL-04 Mobile/keyboard/JS-failure review | Must | 2 | Agent feedback, patch and executed checks |
| BL-05 Requirements, UML, ethics, traceability and AI record | Must | 2 | Versioned documentation and PDF evidence |
| BL-06 InfinityFree HTTPS release and launch evidence | Must | 2 | External hosting workflow; status recorded accurately |
| BL-07 Category filters | Should | 1/2 | Optional enhancement; all work remains in HTML |
| BL-08 Backend form or authentication | Won't | — | Unnecessary collection and server attack surface |

Iteration 1: preserved in commit fdec68e, with a screenshot of the first usable English desktop page. Generated from the user's prompt and assignment. Contains the four complete versions.
Iteration 2: verified agent review, progressive-enhancement repairs, readability improvements, automated and browser checks, documentation, release packaging. Commit IDs are obtained from actual Git history.
Teacher supervision change log: none claimed; cancelled by the user's explicit clarification. The two iterations are actual implementation checkpoints, not teacher approvals.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| InfinityFree account/DNS/certificate delay | Required launch may be blocked | Prepare static upload early; verify public HTTPS rather than claiming success |
| Georgian/Cyrillic text expands | Header/hero overflow | Locale typography, responsive testing at four widths |
| Notebook/demo unavailable | Reviewer cannot inspect project | Provide source links and honest external availability note |
| AI overstates achievements | False portfolio claims | Use supplied bio and repository attribution; no invented metrics |
| Generated controls fail without JS | Lost mobile navigation | Visible default native links and progressive enhancement |
| Deadline and evidence gaps | Incomplete submission | Trace each AC to executed checks or an explicit outstanding status |

'''
for key,title in [('functional','Functional requirements'),('nonfunctional','Non-functional requirements')]:
 text+='## '+title+'\n\n'+''.join('- **'+r['id']+'** '+r['requirement']+'\n' for r in obj[key])+'\n'
text+='## User stories and acceptance criteria\n\n'+''.join('### '+s['id']+'\n\n'+s['story']+'\n\n'+s['ac_id']+': '+s['acceptance']+'\n\nMaps to '+s['requirements']+'; test '+s['test']+'.\n\n' for s in obj['stories'])
(P/'docs/requirements.md').write_text(text)
