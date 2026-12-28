"""Local-only, real browser geometry and visual evidence; never contacts production."""
from pathlib import Path
from http.server import ThreadingHTTPServer
from threading import Thread
from functools import partial
import os,json,shutil,statistics,sys
from playwright.sync_api import sync_playwright
from check_browser import ROOT,DOCS,Quiet
from PIL import Image,ImageDraw,ImageFont
out=Path(os.environ["METRICS_PREVIEWS"]);out.mkdir(exist_ok=True,parents=True)
baseline=Path(os.environ["METRICS_BASELINE_DOCS"])
catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf8'))
fixtures={r['slug']:{'views':0 if i%3==1 else 34+i,'downloads':0,'likes':0 if i%3==1 else (i%7+2),'liked':i%3==0} for i,r in enumerate(catalog)}
def start(docs):
 s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(docs)));Thread(target=s.serve_forever,daemon=True).start();return s,'http://127.0.0.1:'+str(s.server_port)+'/'
before,old=start(baseline);after,new=start(DOCS)
def setup(b,base,width,theme):
 c=b.new_context(viewport={'width':width,'height':1000},device_scale_factor=1,color_scheme=theme,reduced_motion='reduce')
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort('blockedbyclient'))
 c.route('**/assets/engagement-config.js*',lambda r:r.fulfill(content_type='application/javascript',body="window.WELTIN_METRICS_API='/metrics-test';window.WELTIN_METRICS_AUTH='client';"))
 def mock(r):
  if not r.request.url.endswith('/reports') or r.request.method!='GET':return r.fulfill(status=503)
  return r.fulfill(json={'reports':fixtures})
 c.route('**/metrics-test/**',mock)
 return c
def geometry(p):
 return p.locator('article.card:visible').evaluate_all("""cards=>cards.map(c=>{const b=c.getBoundingClientRect(), h=c.querySelector('.report-like-icon').getBoundingClientRect(), t=c.querySelector('.card-tags').getBoundingClientRect(), d=c.querySelector('.card-visible-brief').getBoundingClientRect();return {slug:c.querySelector('[data-report-metrics]').dataset.reportMetrics,top:b.top+scrollY,left:b.left,width:b.width,bottom:b.bottom+scrollY,heartY:h.y+h.height/2+scrollY,heartHeight:h.height,tagsBottom:t.bottom+scrollY,descriptionHeight:d.height,descriptionChars:c.querySelector('.card-visible-brief').innerText.length}})""")
def groups(geo):
 result=[]
 for g in geo:
  if not result or abs(result[-1][0]['top']-g['top'])>1:result.append([])
  result[-1].append(g)
 return result
def sample(rows):
 return max([max(q['heartY'] for q in r)-min(q['heartY'] for q in r) for r in groups(rows)],default=0)
def capture(p,row,path,label):
 # Screenshot only same row, preserving rendered page styles and actual geometry.
 g=p.locator('.archive .grid');box=g.bounding_box()
 g.screenshot(path=str(path),animations='disabled')
 img=Image.open(path).convert('RGB')
 y0=round(row[0]['top']-min(x['top'] for x in geometry(p)))
 y1=round(max(x['bottom'] for x in row)-min(x['top'] for x in geometry(p)))
 img=img.crop((0,max(0,y0-4),img.width,min(img.height,y1+12)))
 canvas=Image.new('RGB',(img.width,img.height+36),'#ffffff');canvas.paste(img,(0,36));d=ImageDraw.Draw(canvas)
 font=ImageFont.truetype(str(Path(os.getenv('WINDIR',r'C:\Windows'))/'Fonts/arial.ttf'),14)
 d.text((12,10),label+'  |  PRIVATE QA SAMPLE, NOT LIVE',font=font,fill='#394a52');canvas.save(path)
matrix=[];old_max=0;new_max=0
with sync_playwright() as pw:
 exe=os.getenv('CHROMIUM_BIN') or shutil.which('google-chrome') or next((str(x) for x in [Path(os.getenv('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe'] if x.is_file()),None)
 b=pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
 for lang,width,theme in [('',1360,'light'),('en/',1360,'dark'),('',900,'dark'),('en/',900,'light'),('',390,'dark'),('en/',320,'light')]:
  c=setup(b,new,width,theme);p=c.new_page();p.set_default_timeout(14000)
  for pg in range(1,4):
   assert p.goto(new+lang+'?page='+str(pg)).ok
   p.wait_for_function("document.querySelector('article.card:not([hidden]) [data-metric-like]')?.disabled===false")
   p.evaluate("document.fonts.ready")
   g=geometry(p);assert len(g)==(15 if pg<3 else 7) and p.locator('article.card').count()==37
   assert p.locator('.wr-album-progress span').count()==10
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   each=sample(g);matrix.append(dict(lang=lang or 'zh',width=width,theme=theme,page=pg,spread=round(each,3),rows=groups(g)));new_max=max(new_max,each)
   if width>700:assert each<=1,(lang,width,pg,each,groups(g))
  if width>=900:
   p.locator('#q').fill('AI');p.wait_for_timeout(800);g=geometry(p);assert g
   assert p.locator('article.card:not([hidden]) mark').count()>0
   assert sample(g)<=1,('search',lang,width,sample(g));matrix.append(dict(lang=lang or 'zh',width=width,theme=theme,page='search AI',spread=round(sample(g),3),rows=groups(g)))
  if width<=390:
   assert not p.locator('.about-statistics').count()
   assert p.locator('.site-footer a[href$="privacy/"]').count()==1
   assert p.goto(new+lang+'privacy/').ok
   assert p.locator('h1').inner_text()==('Privacy' if lang else '隐私') and 'GPC' in p.locator('main').inner_text()
   assert not p.locator('script[src*="engagement.js"]').count()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   assert p.goto(new+lang+'data/').ok;p.wait_for_selector('[data-asset]')
   assert p.locator('[data-asset]').count()==242
  c.close()
 # Compare same desktop grid + fixture (largest pre-fix offset on pages 1..3)
 worst=None
 c=setup(b,old,1360,'light');p=c.new_page()
 for pg in (1,2,3):
  assert p.goto(old+'?page='+str(pg)).ok;p.wait_for_function("document.querySelector('article.card:not([hidden]) [data-metric-like]')?.disabled===false");p.evaluate("document.fonts.ready")
  for i,row in enumerate(groups(geometry(p))):
   gap=max(x['heartY'] for x in row)-min(x['heartY'] for x in row)
   if worst is None or gap>worst[0]:worst=(gap,pg,i,row)
 old_max,pg,row_no,before_row=worst
 assert p.goto(old+'?page='+str(pg)).ok;p.wait_for_function("document.querySelector('article.card:not([hidden]) [data-metric-like]')?.disabled===false");p.evaluate("document.fonts.ready");before_row=groups(geometry(p))[row_no];capture(p,before_row,out/'alignment-before.png','BEFORE');c.close()
 c=setup(b,new,1360,'light');p=c.new_page();p.goto(new+'?page='+str(pg));p.wait_for_function("document.querySelector('article.card:not([hidden]) [data-metric-like]')?.disabled===false");p.evaluate("document.fonts.ready")
 after_row=groups(geometry(p))[row_no];capture(p,after_row,out/'alignment-after.png','AFTER')
 assert [x['slug'] for x in before_row]==[x['slug'] for x in after_row]
 rows=[before_row,after_row]
 combined=Image.new('RGB',(Image.open(out/'alignment-before.png').width,sum(Image.open(out/f'alignment-{x}.png').height for x in ('before','after'))+8),'#ececeb')
 y=0
 for x in ('before','after'):
  im=Image.open(out/f'alignment-{x}.png');combined.paste(im,(0,y));y+=im.height+8
 combined.save(out/'alignment-comparison.jpg',quality=92)
 # Flat heart, exact real zero accessible state, positive number, both themes.
 assert p.locator('.report-like-heart').first.locator('linearGradient, radialGradient').count()==0
 assert p.locator('[data-metric-views][data-zero=true]').first.evaluate("e=>getComputedStyle(e).clipPath==='inset(50%)'")
 c.close();b.close()
 doc={'max_before_px':round(old_max,3),'max_after_px':round(new_max,3),'same_row_page':pg,'same_row_index':row_no,'before':before_row,'after':after_row,'matrix':matrix}
 (out/'alignment-evidence.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),'utf8')
 print('PASS',len(matrix),'layout checks; 37 catalogue / 15,15,7; 10 featured; 242 data items; bilingual search; before %.2f px, after max %.2f px' %(old_max,new_max))
 print(json.dumps({'before':before_row,'after':after_row},ensure_ascii=False))
before.shutdown();after.shutdown()
