import json,re,hashlib,subprocess
from pathlib import Path
from html.parser import HTMLParser
P=Path(__file__).resolve().parents[1]; site=P/'site'; D=json.loads((P/'content/translations.json').read_text())
results=[]
def check(id,desc,value):
 results.append({'id':id,'description':desc,'result':'PASS' if value else 'FAIL','type':'automated source/generated-artifact check'})
 if not value:print('FAIL:',id,desc)
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.items=[];self.titles=[];self.in_title=False
 def handle_starttag(self,t,a):
  self.items.append((t,dict(a)))
  if t=="title":self.in_title=True;self.titles.append("")
 def handle_endtag(self,t):
  if t=="title":self.in_title=False
 def handle_data(self,v):
  if self.in_title:self.titles[-1]+=v
def shape(v):
 if isinstance(v,dict):return {k:shape(x) for k,x in v.items()}
 if isinstance(v,list):return [shape(x) for x in v]
 return type(v).__name__
check('T-05a','All four nested dictionary keys and array shapes match',all(shape(x)==shape(D['en']) for x in D.values()))
for lang in D:
 text=(site/f'{lang}.html').read_text();p=Parser();p.feed(text);items=p.items
 ids=[a['id'] for _,a in items if 'id'in a]
 check(f'T-01-{lang}','One H1 and complete basic structure',sum(t=='h1' for t,a in items)==1 and any(t=='main' for t,a in items))
 check(f'T-02-{lang}','Education/courses represented by 9 H4 entries',sum(t=='h4' for t,a in items)==9 and '2024' in text)
 check(f'T-03-{lang}','Four project cards and all supplied notebook/source links',sum(a.get('class')=='project' for t,a in items)==4 and all(u in text for u in ['github.com/YussufSmailov/TicketBooking','github.com/smooth-see/SPRING_SIS1','1PrFaQYBrN4bbeLJntTW5jOD1lmQO4E6f','1taf9gB8xS6yDK1kjUGHjVYaEU5GtLv2m']))
 check(f'T-04-{lang}','All three hobbies and future plan present',sum(a.get('class')=='hobby' for t,a in items)==3 and D[lang]['futureText'] in text)
 check(f'T-05-{lang}','Locale declaration, UTF8 and translated metadata',[a.get("lang") for t,a in items if t=="html"]==[lang] and [a.get("charset") for t,a in items if t=="meta" and "charset"in a]==["utf-8"] and p.titles==[D[lang]["title"]] and [a.get("content") for t,a in items if t=="meta" and a.get("name")=="description"]==[D[lang]["description"]])
 anchors=[a['href'][1:] for t,a in items if t=='a' and a.get('href','').startswith('#')]
 check(f'T-06-{lang}','Every section anchor resolves with unique IDs',all(x in ids for x in anchors) and len(ids)==len(set(ids)))
 check(f'T-07-{lang}','GitHub contact; no forms or private birth date/student ID', 'https://github.com/smooth-see"' in text and '18 February' not in text and '24B032009' not in text and not any(t=='form' for t,a in items))
 check(f'T-10-{lang}','All images have alt; navigation has labels; skip exists',all('alt'in a for t,a in items if t=='img') and all('aria-label'in a for t,a in items if t=='nav') and 'class="skip-link"' in text)
 assets=[a.get('src') or a.get('href') for t,a in items if t in ['img','script','link'] and (a.get('src')or a.get('href'))]
 check(f'T-12a-{lang}','Local assets/language alternates exist',all((site/u).is_file() for u in assets if not u.startswith('https:')))
 check(f'T-12b-{lang}','External new tabs have rel protections',all(set(['noopener','noreferrer']).issubset(a.get('rel','').split()) for t,a in items if t=='a' and a.get('target')=='_blank'))
 check(f'T-12c-{lang}','No third-party runtime scripts/fonts or inline script/style',all(not u.startswith('http') for u in assets) and not any(t=='style' or (t=='script' and 'src'not in a) for t,a in items))
 check(f'T-12d-{lang}','Restrictive CSP, no eval or injected HTML', 'Content-Security-Policy' in text and 'innerHTML' not in (site/'assets/app.js').read_text() and 'eval(' not in (site/'assets/app.js').read_text())
css=(site/'assets/style.css').read_text();js=(site/'assets/app.js').read_text()
check('T-15d','Mobile navigation visible by default; enhanced class hides it', '.enhanced .mobile-nav:not(.open){display:none}'in css and '.enhanced .menu-toggle'in css and "classList.add('enhanced')"in js)
check('T-10b','Visible focus and reduced-motion rules present',':focus-visible'in css and 'prefers-reduced-motion:reduce'in css)
sizes={l:sum((site/u).stat().st_size for u in [f'{l}.html','assets/style.css','assets/app.js','assets/landscape.svg','assets/favicon.svg']) for l in D}
size=max(sizes.values())
check('T-13','Initial local uncompressed resources below 150 KiB',size<150*1024)
check('T-15e','Four-language recovery page and server 404 mapping',all(f'/{l}.html'in (site/'404.html').read_text() for l in D) and 'ErrorDocument 404 /404.html'in (site/'.htaccess').read_text())
def digest():return {f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in site.glob('*.html') if f.name!='404.html'}
before=digest();subprocess.run(['python3',str(P/'scripts/build.py')],check=True,stdout=subprocess.DEVNULL)
check('T-14','Regeneration is deterministic',before==digest())
secret=[f for f in site.rglob('*') if f.is_file() and (f.name in ['.env','auth.json','id_rsa'] or '.git' in f.parts)]
check('T-12e','No credential or repository files in deploy tree',not secret)
receipt={'date':'2026-12-06','initial_resource_bytes':sizes,'passed':sum(r['result']=='PASS' for r in results),'failed':sum(r['result']=='FAIL' for r in results),'results':results}
(P/'evidence/automated-results.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='results'},indent=2))
raise SystemExit(1 if receipt['failed'] else 0)
