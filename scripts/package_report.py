"""Build an honest pre-launch submission checkpoint from recorded evidence."""
import csv
import json
import re
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
OUT = P.parent
TMP = OUT / 'build'
TMP.mkdir(exist_ok=True)
req = json.loads((P/'docs/requirements.json').read_text())
checks = json.loads((P/'evidence/automated-results.json').read_text())
exchanges = json.loads((P/'evidence/ai/agent-exchanges.json').read_text())
commit = subprocess.check_output(['git', '-C', str(P), 'rev-parse', 'HEAD'], text=True).strip()

def block(block_type, text='', **kw):
    return {'type':block_type, 'text':text, **kw}

def markdown(text):
    """Preserve full prose and tables, without relying on an HTML print engine."""
    result=[]
    lines=text.splitlines()
    i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():
            i+=1
            continue
        if line.startswith('|') and i+1<len(lines) and re.match(r'^\|[\s:|\-]+\|$',lines[i+1]):
            cells=lambda s:[v.strip() for v in s.strip().strip('|').split('|')]
            headers=cells(line)
            rows=[]
            i+=2
            while i<len(lines) and lines[i].startswith('|'):
                rows.append(cells(lines[i]));i+=1
            result.append(block('table',headers=headers,rows=rows))
            continue
        if line.startswith('```'):
            code=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):
                code.append(lines[i]);i+=1
            result.append(block('code','\n'.join(code)));i+=1
            continue
        if line.startswith('#'):
            result.append(block('h1' if line.startswith('# ') else 'h2',line.lstrip('#').strip()))
        else:
            result.append(block('p',line))
        i+=1
    for item in result:
        if item['type'] in ['p','h1','h2']:
            item['text']=item['text'].replace('**','').replace('`','')
    return result

trace=[]
statuses={
 'T-01':('PASS (structural)','One H1 and identity in each locale; automated-results.json.'),
 'T-02':('PASS (structural)','Four locales contain education and nine course headings.'),
 'T-03':('PASS (structural)','Four project cards; supplied source/notebook URLs preserved. External availability not asserted.'),
 'T-04':('PASS (structural)','Three hobbies and future plans in generated pages.'),
 'T-05':('PASS (structural)','Matching nested translation schema, UTF-8, metadata and language declarations.'),
 'T-06':('PASS (harness/source)','All anchors resolve. Hash retention and stale-context clearing have harness tests.'),
 'T-07':('PASS (structural)','GitHub professional contact and privacy; no forms/private identifiers.'),
 'T-08':('PASS (harness)','Software/AI show two matching cards, All restores four; aria-pressed updates.'),
 'T-09':('PASS (harness + UI)','Toggle, close on section navigation and Escape focus return tested. Georgian mobile toggle and Escape observed in browser.'),
 'T-10':('PARTIAL','Labels, alt text, skip link, focus/reduced-motion rules checked in source. Full keyboard/contrast/screen-reader audit not completed.'),
 'T-11':('PARTIAL','Existing sweep: actual 360/390/767/1440px, four locales, no recorded overflow. Exact 768px not established; second receipt records 769px.'),
 'T-12':('PASS (source)','Existing local targets, safe rel attributes, CSP source, no third-party runtime code or deploy-tree secrets. Hosted enforcement pending.'),
 'T-13':('PASS (file sizes)','All locale initial-resource totals below 150 KiB; not a measured network speed score.'),
 'T-14':('PASS (build)','Deterministic rebuild; README/AGENTS and commands present. Source archived with actual Git history.'),
 'T-15':('PASS (source/harness)','Content and links in static HTML, external CSS no-JS fallback, missing controls/storage denial handled. Hosted 404 routing pending.'),
 'T-16':('NOT RUN','InfinityFree login required. No public domain, certificate, production screenshots or host response-header evidence yet.'),
 'T-17':('PARTIAL','Local browser inspection exists; separate Safari verification not recorded.'),
}
for story in req['stories']:
    status,evidence=statuses[story['test']]
    trace.append({'acceptance':story['ac_id'],'requirements':story['requirements'],'test':story['test'],'status':status,'evidence':evidence})
(P/'docs/traceability.json').write_text(json.dumps(trace,ensure_ascii=False,indent=2)+'\n')
with (P/'docs/traceability.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(trace[0]),lineterminator='\n');writer.writeheader();writer.writerows(trace)

reflection='''The project began with a practical goal: turn a personal biography and university work into a clear portfolio for internship reviewers. The requested content included education, completed subjects, projects, interests and future plans. English, Kazakh and Russian were required, and Georgian was added as a fourth complete version. The implementation keeps the same structure in every language so that a visitor can compare the content without learning a different interface.

The first usable version is preserved in the actual prototype commit. Its visual direction uses restrained typography, an off-white background, a blue accent and original geometric artwork. The artwork avoids publishing personal photographs or copying external images. A single translation dictionary feeds one Python template, which generates complete static HTML pages. This makes translated metadata and ordinary language links available even when JavaScript is unavailable. The trade-off is duplicated generated HTML, but shared source content reduces manual inconsistency.

AI assistance was useful for moving quickly from a brief to a working interface, but source inspection showed why generated output still needed review. The first mobile navigation depended on JavaScript and disappeared when enhancement failed. Review also identified unused language storage, an identity label whose background depended on cropped artwork, and a stale section hash in language links. These were concrete defects rather than reasons to rewrite the whole site. The improvements use progressive enhancement, remove unnecessary storage, give the identity label a solid background and update each language destination from the current section.

Verification was separated into different kinds of evidence. Fifty-five structural checks inspect generated pages, translations, local assets, outbound-link attributes and deterministic regeneration. Twelve Node harness tests exercise filters, mobile-menu state, Escape handling and language-link regressions. Existing browser receipts cover four languages at several actual viewport widths. These checks support specific conclusions, but they do not establish complete accessibility compliance or successful deployment. A viewport requested as 768 pixels was recorded at adjacent widths, so that exact acceptance point remains open rather than being reported as passed.

Privacy decisions also shaped the design. The public pages omit private identifiers, exact birth date, grades, home address, phone number and account credentials. GitHub supplies a professional contact route without collecting messages through a backend form. Project descriptions distinguish team contributions from individual practice, and learning goals are not presented as invented employment or measured model results. Six preserved agent exchanges show accepted changes, a corrected inline-style suggestion and a rejected caching suggestion with reasons.

This reflection records the pre-launch checkpoint, not a completed public launch. InfinityFree requires account access before the prepared static files can be uploaded and HTTPS verified. The public URL, certificate, hosted error handling, final production screenshots and cross-browser evidence still need completion. The verbatim original generation prompt is also unavailable in the recovered record; it has not been invented. The next improvement is to complete that deployment evidence and replace this checkpoint reflection with a verified account of the launch.'''
assert 400<=len(reflection.split())<=600, len(reflection.split())
(P/'docs/reflection-prelaunch.md').write_text('# Pre-launch reflection (draft pending verified launch)\n\n'+reflection+'\n')

review=[
 ['Mobile links without JavaScript','Accepted; external CSS/late enhanced class','site/assets/style.css; app.js; T-15d and menu harness'],
 ['Remove unused language storage','Accepted','No storage calls in app.js; privacy updated'],
 ['Solid identity-label background','Accepted','visual-bottom CSS and screenshots'],
 ['Clear stale section hash','Accepted','Twelfth harness test and current click handler'],
 ['Native language/project accessible names','Accepted','Generated aria-label values and template'],
 ['Inline noscript style','Corrected','Conflicts with style-src self; external progressive-enhancement CSS used'],
 ['Long-lived caching of unversioned files','Rejected for this release','DD-06: could keep old CSS/JS after deployment'],
]

b=[block('title','Personal portfolio'),block('subtitle','Software Engineering - TSIS #01\nSayak Yedige | 24B032009\n6 December 2026'),
 block('h1','Pre-launch submission checkpoint'),
 block('p','A working four-language static portfolio and recorded local engineering evidence. This report is not a claim of completed InfinityFree deployment. It must be updated with the real public HTTPS URL, release and launch evidence before final submission.'),
 block('p','Author identity is included only in the submission. Public pages omit the student identifier and exact birth date. Teacher checkpoints and testing with another person are excluded according to the user\'s explicit clarification; no teacher approval or participant evidence is invented.'),
 block('table',headers=['Task','Recorded state'],rows=[['T1 Requirements and plan','12 FR, 8 NFR, 17 stories/criteria, backlog and two implementation iterations'],['T2 Content/privacy/ethics','Four-language inventory and asset ownership; data classification'],['T3 Design/UML','Sitemap, desktop/mobile wireframes, editable sequence/component source, trade-offs'],['T4 Implementation','Complete static pages, prototype commit, shared generator, README/AGENTS'],['T5 Languages/accessibility','EN/KK/RU/KA; metadata/labels; accessibility limits recorded'],['T6 Quality','55 structural checks + 12 harness tests; browser evidence and remaining checks'],['T7 AI workflow/review','Six exact exchanges and disposition of suggestions; original initial prompt missing'],['T8 Launch/reflection','Upload archive prepared; public launch blocked by account login; pre-launch reflection']]),
 block('page')]
b+=markdown((P/'docs/requirements.md').read_text())
b += [block('page')]+markdown((P/'docs/content-ethics.md').read_text())
b += [block('p','The complete inventory is provided as docs/content-inventory.csv. It lists the corresponding content keys for English, Kazakh, Russian and Georgian with ownership/source descriptions.'),block('page')]
b+=markdown((P/'docs/design.md').read_text())
b += [block('h2','Sitemap (editable Mermaid source)'),block('code',(P/'docs/sitemap.mmd').read_text()),block('page'),block('h1','Desktop wireframe'),block('wireframe',mobile=False),block('page'),block('h1','Mobile wireframe'),block('wireframe',mobile=True),block('page'),block('h1','UML and component relationships'),block('h2','Language-switch sequence'),block('diagram',kind='sequence'),block('p','Editable source: docs/interaction.mmd. The two enhancement paths are alternatives; both request a complete translated document.'),block('h2','Component relationships'),block('diagram',kind='component'),block('page'),block('h1','Implementation and evidence'),block('p','Tool: OpenAI Codex. Exact runtime model identifier was not recorded in the preserved reviewer transcript. The first usable prototype is preserved in commit fdec68ef1a5d419fc1f08a520b6a0a82ea437156. Current source commit: '+commit+'.'),block('p','The verbatim initial generation prompt is not available in the recovered record. The six preserved review exchanges are real requests and full responses, but do not replace that missing initial prompt. No reconstruction is labelled exact.'),block('code','python3 scripts/build.py\npython3 scripts/check.py\nnode --test tests/enhancement.test.cjs\npython3 -m http.server 3000 --directory site'),block('h2','Executed checks'),block('p',f"Recorded structural checks: {checks['passed']} passed, {checks['failed']} failed. Node harness: 12 passed, zero failed. These counts refer to generated artifacts and a VM harness respectively, not 67 end-to-end browser tests."),block('table',headers=['Locale','Initial local resource bytes'],rows=[[locale,str(size)] for locale,size in checks['initial_resource_bytes'].items()]),block('p','Resource totals include the initial HTML and local assets according to scripts/check.py. They are uncompressed file-size budgets, not measured hosted download times.'),block('h2','Requirements-to-test traceability'),block('table',headers=['AC / requirements','Test / result','Evidence and limit'],rows=[[t['acceptance']+'\n'+t['requirements'],t['test']+'\n'+t['status'],t['evidence']] for t in trace],widths=[.20,.23,.57]),block('h2','Defects and decisions'),block('table',headers=['Finding','Disposition','Verification'],rows=review,widths=[.27,.33,.40]),block('p','Forms and authentication are not applicable: there is no form collection, login or private content area. Source checks do not prove enforcement of HTTPS, security headers or ErrorDocument routing on InfinityFree. These must be tested after upload.'),block('page'),block('h1','Local visual evidence'),block('p','Screenshots below were captured from the local portfolio, not from InfinityFree. Existing browser sweep receipts record actual widths 360, 390, 767 and 1440 px; the file named exact-768.json records 769 px. A later in-app viewport request reported 1280 px, so it is not used as proof of exact 768px acceptance.')]
for filename,caption in [('iteration-1-desktop.jpg','First usable prototype - local English desktop.'),('desktop-en.jpg','Iteration 2 - English desktop.'),('mobile-en.jpg','Iteration 2 - English mobile.'),('mobile-ka.jpg','Iteration 2 - Georgian mobile; longer text.'),('desktop-ru.jpg','Iteration 2 - Russian desktop.')]:
    b += [block('image',path=str(P/'evidence/screenshots'/filename),caption=caption,maxHeight=470)]
b += [block('page'),block('h1','Deployment and release record'),block('p','Production state: NOT DEPLOYED / NOT VERIFIED. The InfinityFree dashboard opened at its login page. Account access and the actual free subdomain are required. No public URL or launch date is guessed. Local preview: http://localhost:3000/en.html.'),block('p','Upload only the contents of site/ into the selected domain\'s htdocs/. InfinityFree_upload.zip contains index.html and assets/ at its root. Never upload docs/, evidence/, scripts/, source Git history, account credentials or the submission PDFs into the web root.'),block('p','After upload, install and verify the free SSL certificate, then check every locale, section, asset, filter, mobile view and custom missing-page route on the public HTTPS URL. Verify the actual security response headers and host compatibility before enabling redirects. Record the final public URL, commit, release time and hosted screenshots, then regenerate this report and the demo file.'),block('h2','Submission contents'),block('table',headers=['Item','Purpose'],rows=[['01_Report.pdf','This pre-launch engineering checkpoint'],['02_Source/','Complete source, docs, tests, editable diagrams, receipts and Git history'],['03_AI_Evidence.pdf','Six exact requests/responses with evaluations and review dispositions'],['04_Demo.txt','Current release identifier, local URL, outstanding deployment status'],['InfinityFree_upload.zip','Only the deployable web root; no private source/evidence']]),block('page'),block('h1','Reflection - pre-launch draft'),block('p','This 400-600-word draft must be updated after actual launch. It does not describe events that have not occurred.')]
b += [block('p',paragraph) for paragraph in reflection.split('\n\n')]
b += [block('h1','Sources and record locations'),block('p','Assignment: Lesson #14 - Software Engineering - TSIS #01.pdf, supplied by the user. Biography, four-language preference, project URLs, IT career goal and checkpoint/testing exclusions: user instructions, 6 December 2026. Source code, requirement register, screenshots, automated receipts and review transcript: accompanying 02_Source/.'),block('p','External project links: https://github.com/YussufSmailov/TicketBooking ; https://github.com/smooth-see/SPRING_SIS1 ; https://github.com/smooth-see . The exact notebook and Railway URLs are retained in content/translations.json and the generated pages. External project content belongs to its respective owners.')]
(TMP/'report.json').write_text(json.dumps({'title':'Sayak Yedige - TSIS #01 report (pre-launch)','blocks':b},ensure_ascii=False,indent=2))

ai=[block('title','AI workflow evidence'),block('subtitle','Sayak Yedige | 24B032009\nTSIS #01 | 6 December 2026'),block('p','Tool: OpenAI Codex. Model: exact runtime identifier was not exposed to the reviewer and is not invented. This document preserves six exact review requests and complete final responses already saved in evidence/ai/agent-exchanges.json, including code blocks, followed by separate evaluations. Private reasoning and tool-call traces are not included.'),block('p','The requests cover planning, implementation, testing, debugging, refactoring and review. They are bounded review exchanges. Recommendations are not execution evidence; the report and test receipts distinguish applied changes from unexecuted advice. The verbatim original generation prompt is missing from the recovered record and is not reconstructed.'),block('p','First usable prototype: fdec68ef1a5d419fc1f08a520b6a0a82ea437156. Current source commit: '+commit+'.'),block('h2','Suggestion dispositions'),block('table',headers=['Suggestion','Decision','Evidence'],rows=review,widths=[.27,.33,.40])]
for ex in exchanges['exchanges']:
    ai += [block('page'),block('h1',f"Exchange {ex['exchange']} - {ex['phase']}"),block('p',f"Date: {ex['date']} | Tool: {ex['tool']} | Model: {ex['model']}"),block('h2','Exact request'),block('p',ex['prompt']),block('h2','Complete response')]
    # Single plain text block preserves every original character, including Markdown syntax.
    ai += [block('transcript',ex['response']),block('h2','Evaluation (separate from the response)'),block('p',ex['evaluation'])]
(TMP/'ai.json').write_text(json.dumps({'title':'Sayak Yedige - TSIS #01 AI evidence','blocks':ai},ensure_ascii=False,indent=2))
demo=f'''Software Engineering - TSIS #01
Sayak Yedige | 24B032009
Checkpoint date: 2026-12-06 (Asia/Almaty)
Status: PRE-LAUNCH. Not yet a completed deployment submission.
Public HTTPS URL: NOT AVAILABLE - InfinityFree account login required.
Local preview: http://localhost:3000/en.html
Locales: en.html, kk.html, ru.html, ka.html
Source commit: {commit}
First usable prototype: fdec68ef1a5d419fc1f08a520b6a0a82ea437156
Production launch date: NOT RECORDED
Test credentials: Not applicable - no site authentication.

Verified: 55 structural checks, 12 Node harness tests; local browser evidence.
Outstanding: InfinityFree upload/domain/HTTPS, hosted checks/screenshots,
exact 768px acceptance, separate Safari verification, complete keyboard/contrast audit,
verbatim original initial generation prompt, final launch reflection.
Teacher checkpoints and other-person user testing: excluded by user clarification.
No hosting, email, FTP or personal passwords are included.

Deploy: extract InfinityFree_upload.zip into the domain's htdocs/ directory.
index.html must be directly inside htdocs/. Complete free SSL setup and verify
public HTTPS before enabling redirects. Update this file and the report with
real URL, release identifier, launch date and hosted evidence before submission.
'''
(OUT/'04_Demo.txt').write_text(demo)
(P/'evidence/launch.json').write_text(json.dumps({'status':'pending_account_login','public_url':None,'launched_at':None,'source_commit':commit,'checkpoint_date':'2026-12-06','hosting':'InfinityFree free account and subdomain','production_tests':'not_run'},indent=2)+'\n')
print(json.dumps({'report_blocks':len(b),'ai_blocks':len(ai),'reflection_words':len(reflection.split()),'source_commit':commit}))
if (P/'evidence/hosted-browser.json').exists():
    from finalize_launch import finalize
    finalize(P, OUT, TMP, commit, b, trace)
