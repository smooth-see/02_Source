"""Replace checkpoint wording only when an actual hosted-browser receipt exists."""
import csv
import hashlib
import json
from datetime import datetime
from zoneinfo import ZoneInfo


def finalize(source, out, temporary, commit, blocks, trace):
    receipt = json.loads((source/'evidence/hosted-browser.json').read_text())
    observations = receipt['observations']
    views = [x for x in observations if x['case']=='Hosted responsive page']
    assert len(views)==16
    assert {(x['lang'], x['width']) for x in views} == {
        (lang, width) for lang in ['en','kk','ru','ka'] for width in [360,390,768,1440]
    }
    assert all(x['width']==x['scroll'] and x['heroLoaded'] for x in views)
    verified = datetime.fromisoformat(receipt['verified_at'].replace('Z','+00:00'))
    local_time = verified.astimezone(ZoneInfo('Asia/Almaty')).isoformat()
    url = receipt['public_url']
    updates = {
        'T-06':('PASS (hosted + harness)','All anchors resolve; EN-to-KK switching retained #projects on the public host. Hash regressions covered by harness.'),
        'T-08':('PASS (hosted + harness)','Real hosted Software and Applied AI controls each showed their two matching projects; All restored four.'),
        'T-09':('PASS (hosted + harness)','Hosted Georgian mobile menu opens, Escape closes with focus returned, and Projects closes the menu with #projects.'),
        'T-11':('PASS (hosted browser)','All four locales at actual 360, 390, 768 and 1440 CSS px; document scroll width equals viewport width in all 16 cases.'),
        'T-15':('PASS (source/harness + hosted)','Static no-JS fallback/source and harness verified; unknown hosted path displayed the custom 404 with four locale recovery links.'),
        'T-16':('PASS (hosted core checks)','Public HTTPS opened without certificate bypass. Four locales, mobile views, hero assets, filters, language context, navigation and 404 exercised; response-header enforcement not independently recorded.'),
    }
    for row in trace:
        if row['test'] in updates:
            row['status'], row['evidence'] = updates[row['test']]
    (source/'docs/traceability.json').write_text(json.dumps(trace,ensure_ascii=False,indent=2)+'\n')
    with (source/'docs/traceability.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(trace[0]),lineterminator='\n');writer.writeheader();writer.writerows(trace)

    replacement = {
        'Pre-launch submission checkpoint':'Published website and engineering evidence',
        'A working four-language static portfolio and recorded local engineering evidence. This report is not a claim of completed InfinityFree deployment. It must be updated with the real public HTTPS URL, release and launch evidence before final submission.':
            f'Four-language personal portfolio published on free InfinityFree hosting. Public URL: {url} Launch verified: {local_time} (Asia/Almaty). Hosted Chrome checks and screenshots are included. Remaining evidence and audit limits are stated in the traceability table.',
        'Upload archive prepared; public launch blocked by account login; pre-launch reflection':
            'Public HTTPS release, 16 responsive locale observations, hosted screenshots, release archive and 400-600-word reflection',
        'Source checks do not prove enforcement of HTTPS, security headers or ErrorDocument routing on InfinityFree. These must be tested after upload.':
            'The public HTTPS page and custom 404 were exercised in Chrome. Actual HTTP security-response-header enforcement was not independently recorded; source configuration alone is not treated as enforcement evidence.',
        'Local visual evidence':'Visual evidence: prototype and public release',
        'Screenshots below were captured from the local portfolio, not from InfinityFree. Existing browser sweep receipts record actual widths 360, 390, 767 and 1440 px; the file named exact-768.json records 769 px. A later in-app viewport request reported 1280 px, so it is not used as proof of exact 768px acceptance.':
            'The first screenshot records the local prototype. Subsequent screenshots were captured from the public InfinityFree HTTPS release. The earlier local viewport receipts had a 768px measurement gap; hosted-browser.json closes that gap with actual 360/390/768/1440px measurements in all four languages.',
        'Production state: NOT DEPLOYED / NOT VERIFIED. The InfinityFree dashboard opened at its login page. Account access and the actual free subdomain are required. No public URL or launch date is guessed. Local preview: http://localhost:3000/en.html.':
            f'Production state: PUBLISHED AND CHECKED IN CHROME. Public HTTPS URL: {url} Verification time: {local_time}. The files were uploaded and extracted directly into htdocs using the InfinityFree File Manager. The account owner completed account/password creation. No credential is included in the site or this submission.',
        'After upload, install and verify the free SSL certificate, then check every locale, section, asset, filter, mobile view and custom missing-page route on the public HTTPS URL. Verify the actual security response headers and host compatibility before enabling redirects. Record the final public URL, commit, release time and hosted screenshots, then regenerate this report and the demo file.':
            'The HTTPS origin opened successfully without a browser certificate warning; no certificate bypass or purchase was used. The supplied free domain served HTTPS without a separate manual certificate-install step. The HTTP entry also ended at HTTPS in Chrome; that observation alone is not proof of a specific server redirect status. Independent command-line header verification could not resolve the new domain from its environment. No unsupported redirect configuration was added.',
        'This pre-launch engineering checkpoint':'Engineering report with public-release evidence',
        'Current release identifier, local URL, outstanding deployment status':'Public HTTPS URL, actual source/release identifiers and known limitations',
        'Reflection - pre-launch draft':'Reflection',
        'This 400-600-word draft must be updated after actual launch. It does not describe events that have not occurred.':
            'Reflection on the recorded process, verified public launch and remaining limitations. AI-assisted wording is provided for student review.',
    }
    for item in blocks:
        for old,new in replacement.items():
            item['text'] = item['text'].replace(old,new)
        if item['type']=='table':
            item['rows']=[[replacement.get(value,value) for value in row] for row in item['rows']]
        if item['type']=='table' and item.get('headers')==['AC / requirements','Test / result','Evidence and limit']:
            item['rows']=[[r['acceptance']+'\n'+r['requirements'],r['test']+'\n'+r['status'],r['evidence']] for r in trace]
        if item['type']=='image':
            original=item['path'].rsplit('/',1)[-1]
            mapping={'desktop-en.jpg':'hosted-en-desktop.jpg','mobile-en.jpg':'hosted-en-mobile.jpg','mobile-ka.jpg':'hosted-ka-mobile.jpg','desktop-ru.jpg':'hosted-ru-desktop.jpg'}
            if original in mapping:
                item['path']=str(source/'evidence/screenshots'/mapping[original])
                item['caption']=item['caption'].replace('Iteration 2','Public HTTPS release')

    new_reflection='''The project began with a practical goal: turn a personal biography and university work into a clear portfolio for internship reviewers. The content included education, completed subjects, projects, interests and future plans. English, Kazakh and Russian were required, and Georgian was added as a fourth complete version. The same structure across languages helps a visitor find information without learning a different interface.

The first usable version is preserved in the actual prototype commit. Its visual direction uses restrained typography, an off-white background, a blue accent and original geometric artwork. Creating the artwork avoided copying external images or publishing personal photographs. One translation dictionary feeds a Python template that generates complete static HTML pages. This makes translated metadata and ordinary language links available even without JavaScript. The trade-off is duplicated generated HTML, but shared content prevents manual divergence.

AI assistance made it possible to move quickly from a brief to a working interface. Review also exposed defects that required independent judgment. The first mobile navigation depended on JavaScript and disappeared when enhancement failed. Review identified unused language storage, an identity label whose background depended on cropped artwork, and a stale section hash in language links. The fixes use progressive enhancement, remove unnecessary storage, give the identity label a solid background and derive each language destination from the current section. A proposed inline-style fallback was corrected because it conflicted with the intended content security policy.

Verification was separated into kinds of evidence. Fifty-five structural checks inspect generated pages, translations, local targets, outbound-link attributes and deterministic rebuilding. Twelve Node harness tests exercise filters, menu state, Escape handling and language-link regressions. Early browser receipts had a measurement gap around the exact 768-pixel breakpoint. After deployment, Chrome recorded all four languages at actual widths of 360, 390, 768 and 1440 pixels without horizontal page overflow. This closed that specific gap instead of treating an intended viewport as a measured result.

The public release was uploaded through InfinityFree File Manager into the domain's htdocs directory. The account owner completed password creation. The HTTPS address opened without bypassing a certificate warning. Hosted checks exercised category filters, a language change that retained the projects section, mobile menu opening and Escape behavior, keyboard access to the skip link, and the custom missing-page recovery links. Screenshots and the hosted-browser receipt preserve those observations. The HTTP entry also ended at HTTPS in Chrome, although that alone does not establish the server's redirect status.

Privacy decisions remained part of the implementation. The pages omit private identifiers, exact birth date, grades, home address, phone number and credentials. GitHub provides a professional contact route without collecting messages. Team work is attributed, and learning projects are not presented as invented employment or performance results. Remaining limitations are an unavailable verbatim initial generation prompt, unrecorded independent Safari verification and a full accessibility audit, and security-header enforcement that could not be confirmed from the command-line environment. The next improvement is to close those evidence gaps while preserving the small, maintainable static design.'''
    assert 400<=len(new_reflection.split())<=600
    start=next(i for i,b in enumerate(blocks) if b['type']=='h1' and b['text']=='Reflection')
    end=next(i for i in range(start+1,len(blocks)) if blocks[i]['type']=='h1' and blocks[i]['text']=='Sources and record locations')
    blocks[start+2:end]=[{'type':'p','text':p} for p in new_reflection.split('\n\n')]
    (source/'docs/reflection.md').write_text('# Reflection\n\n'+new_reflection+'\n')
    point=next(i for i,b in enumerate(blocks) if b['type']=='h1' and b['text']=='Deployment and release record')
    blocks[point:point]=[
        {'type':'h2','text':'Hosted Kazakh mobile page'},
        {'type':'image','text':'','path':str(source/'evidence/screenshots/hosted-kk-mobile.jpg'),'caption':'Public HTTPS release - Kazakh mobile, 390 CSS px.','maxHeight':470},
        {'type':'page','text':''},
    ]
    (temporary/'report.json').write_text(json.dumps({'title':'Sayak Yedige - TSIS #01 report','blocks':blocks},ensure_ascii=False,indent=2))
    tree_hash=hashlib.sha256()
    for file in sorted((source/'site').rglob('*')):
        if file.is_file():
            tree_hash.update(str(file.relative_to(source/'site')).encode()+b'\0'+file.read_bytes())
    manifest={'status':'published_verified_in_chrome','public_url':url,'verified_at':receipt['verified_at'],'source_commit':commit,'site_tree_sha256':tree_hash.hexdigest(),'hosting':'InfinityFree free subdomain','production_evidence':'evidence/hosted-browser.json','responsive_cases':len(views),'limits':receipt['limits']}
    (source/'evidence/launch.json').write_text(json.dumps(manifest,indent=2)+'\n')
    demo=f'''Software Engineering - TSIS #01
Sayak Yedige | 24B032009
Public HTTPS URL: {url}
Locales: en.html, kk.html, ru.html, ka.html
Launch verified: {local_time} (Asia/Almaty)
Source commit: {commit}
Release tag: release-2026-12-06
Deployed site tree SHA-256: {tree_hash.hexdigest()}
First usable prototype: fdec68ef1a5d419fc1f08a520b6a0a82ea437156
Test credentials: Not applicable - the portfolio has no authentication.

Verified: 55 structural checks, 12 Node harness tests, public HTTPS,
four languages at 360/390/768/1440 CSS px (16 hosted layout observations),
project filters, mobile menu/Escape, section retention on language change,
keyboard skip link and custom 404 recovery.
Evidence: 02_Source/evidence/hosted-browser.json and hosted-*.jpg screenshots.

Known limitations: verbatim original generation prompt unavailable;
independent Safari and complete accessibility audit not recorded;
HTTP response-header enforcement not independently confirmed.
The HTTP entry ended at HTTPS in Chrome; exact server redirect status is not asserted.
External GitHub, Colab and Railway content may depend on their providers or sign-in.
Teacher checkpoints and other-person testing excluded by user clarification.
No account, FTP, email or personal passwords are included.
'''
    (out/'04_Demo.txt').write_text(demo)
    print(json.dumps({'status':manifest['status'],'public_url':url,'reflection_words':len(new_reflection.split()),'responsive_cases':len(views),'verified_at':local_time}))
