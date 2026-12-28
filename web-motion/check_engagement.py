"""Exercise the built portfolio in a private loopback browser, never against production."""
import json, os, shutil, tempfile, uuid
from functools import partial
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import ROOT, DOCS, Quiet
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)))
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
rows=json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf-8'))
slug=rows[0]['slug']
out=Path(os.environ.get('METRICS_PREVIEWS',Path(tempfile.gettempdir())/'weltin-metrics-preview'))
out.mkdir(exist_ok=True,parents=True)
def mock(context, *, auth='client', fixture=False):
 flags={'views':34 if fixture else 0,'downloads':0,'likes':7 if fixture else 0}; ids=set(); likes={}; logs=[]; faults={'abort':False,'abort_like':False,'hold_get_for':None,'held':None,'fail_get_for':None}
 def route(r):
  req=r.request; path=req.url.split('/qa-api/')[-1]; data=req.post_data_json or {}; token=req.headers.get('x-weltin-client','')
  logs.append((path,data,token))
  status=lambda:{'slug':slug,**flags,'liked':likes.get(token,False)}
  if path=='reports':
   value={'reports':{slug:status()}}
   if faults['hold_get_for'] is req.frame.page:
    faults['hold_get_for']=None;faults['held']=(r,value);return
   if faults['fail_get_for'] is req.frame.page:
    faults['fail_get_for']=None;return r.fulfill(status=503)
   return r.fulfill(json=value)
  eid=data.get('event_id')
  if eid: assert uuid.UUID(eid).version==4
  if not eid or eid not in ids:
   if path.endswith('/view'):flags['views']+=1
   if path.endswith('/like'):
    assert auth!='client' or (token and eid)
    flags['likes']+=int(data['liked'])-int(likes.get(token,False));likes[token]=data['liked']
   if path.endswith('/download'):flags['downloads']+=1
  if eid:ids.add(eid)
  if path.endswith('/view') and faults['abort']:
   faults['abort']=False;return r.abort('failed')
  if path.endswith('/like') and faults['abort_like']:
   faults['abort_like']=False;return r.abort('failed')
  return r.fulfill(json=status())
 context.route('**/assets/engagement-config.js*',lambda r:r.fulfill(content_type='application/javascript',body="window.WELTIN_METRICS_API='/qa-api'; window.WELTIN_METRICS_AUTH="+json.dumps(auth)))
 context.route('**/qa-api/**',route)
 return flags,logs,faults
def check_tags(p,card):
 assert card.locator('.card-tags + [data-report-metrics]').count()==1
 assert card.locator('[data-metric-downloads]').count()==0
def shot(loc,name):
 loc.scroll_into_view_if_needed();loc.screenshot(path=str(out/name),animations='allow')
def stamp(p):
 p.evaluate("""() => {const t=document.createElement('span');t.textContent='本地交互示意 · Sample data, not live';t.style.cssText='display:block;font:12px system-ui;opacity:.8;margin-block:4px'; const el=document.querySelector('article.card:not([hidden]) [data-report-metrics], .article-intro [data-report-metrics]');if(el)el.after(t);}""")
with sync_playwright() as pw:
 exe=os.getenv('CHROMIUM_BIN') or shutil.which('google-chrome') or next((str(x) for x in [Path(os.getenv('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe'] if x.is_file()),None)
 b=pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
 # No backend: visible unavailability, never a fake zero or local-only social proof.
 c=b.new_context(viewport={'width':1200,'height':850});c.route('**/assets/engagement-config.js*',lambda r:r.fulfill(content_type='application/javascript',body="window.WELTIN_METRICS_API='';window.WELTIN_METRICS_AUTH='client';"));p=c.new_page();assert p.goto(url).ok
 card=p.locator('article.card').first;check_tags(p,card);assert card.locator('[data-metric-like]').is_disabled(); assert card.locator('[data-metric-views] [data-count]').inner_text()=='—';assert p.evaluate("localStorage.getItem('weltin.metrics.client.v1')===null");c.close()
 for lang,width,theme,rm in [('',1360,'light',False),('en/',390,'dark',True)]:
  c=b.new_context(viewport={'width':width,'height':850},color_scheme=theme,reduced_motion='reduce' if rm else 'no-preference')
  flags,logs,faults=mock(c,fixture=True);p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(12000)
  assert p.goto(url+lang).ok;p.wait_for_selector('[data-flip-ready=true]');card=p.locator('article.card').first;check_tags(p,card);row=card.locator('[data-report-metrics]');like=row.locator('button')
  p.wait_for_function("!document.querySelector('[data-metric-like]').disabled")
  assert card.locator('[data-metric-views] [data-count]').inner_text()=='34'
  assert p.locator('article.card').count()==len(rows) and p.locator('article.card:visible').count()==15
  assert p.locator('.wr-album-progress span').count()==10
  assert row.evaluate('e=>e.getBoundingClientRect().width <= innerWidth')
  stamp(p);shot(card,'card-'+theme+'.png')
  like.hover();p.wait_for_timeout(2900); assert flags['views']==34
  like.focus();p.keyboard.press('Space');p.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='true'");assert flags['likes']==8
  assert (like.get_attribute('data-burst') is not None)==(not rm)
  if not rm:
   assert like.locator('.report-like-heart').evaluate("e=>getComputedStyle(e).animationName")=='wr-heart-pop'
   p.wait_for_function("Array.from(document.querySelectorAll('article.card:first-child .burst-heart')).some(e=>Number(getComputedStyle(e).opacity)>.1)",timeout=900)
   assert like.locator('.report-like-heart').evaluate("e=>getComputedStyle(e).transform").startswith('matrix3d')
  else:
   assert like.locator('.report-like-heart').evaluate("e=>getComputedStyle(e).animationName")=='none'
  shot(card,'card-liked-'+theme+'.png')
  like.press('Enter');p.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='false'")
  assert flags['likes']==7 and like.get_attribute('data-burst') is None
  flip=card.locator('.flip-card');flip.focus();p.keyboard.press('Enter');p.wait_for_timeout(1100);p.keyboard.press('Escape');p.wait_for_timeout(200);assert flags['views']==35
  flip.focus();p.keyboard.press('Enter');p.wait_for_timeout(100);p.keyboard.press('Escape');p.wait_for_timeout(900);assert flags['views']==35
  front=card.locator('.card-visible-brief');front.hover();p.wait_for_timeout(2900);assert flags['views']==36,logs
  like.hover();front.hover();p.wait_for_timeout(2900);assert flags['views']==37,logs
  assert p.goto(url+lang+'reports/'+slug+'/').ok;intro=p.locator('.article-intro');assert intro.locator('.keywords + [data-report-metrics]').count()==1
  articlelike=intro.locator('[data-metric-like]');p.wait_for_function("!document.querySelector('[data-metric-like]').disabled");articlelike.click();p.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='true'");p.wait_for_timeout(1900);assert flags['views']==38 and flags['likes']==8
  stamp(p);shot(intro.locator('.article-hero > div').first,'article-'+theme+'.png')
  faults['abort']=True;p.reload();p.wait_for_timeout(2600)
  assert flags['views']==39 and articlelike.get_attribute('aria-pressed')=='true' and articlelike.locator('[data-count]').inner_text()=='8'
  writes=[x for x in logs if x[0].endswith('/view')];assert writes[-1][1]==writes[-2][1] and writes[-1][2]==writes[-2][2]
  reads=[x for x in logs if x[0].endswith('/view') or x[0].endswith('/like')];assert len({x[2] for x in reads})==1 and all(x[2] for x in reads)
  c.route('https://raw.githubusercontent.com/**',lambda r:r.fulfill(status=200,content_type='application/pdf',body=b'%PDF-1.4 QA'))
  intro.locator('a[href$=".pdf" i]').first.click(modifiers=['Control'],no_wait_after=True);p.wait_for_timeout(400);assert flags['downloads']>=1,logs
  assert not errors,errors;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  c.close()
 # Confirmed zero has no visible reading label or zero digits; service unavailable above is '—'.
 for lang in ('','en/'):
  c=b.new_context(viewport={'width':1200,'height':850},reduced_motion='reduce')
  flags,logs,faults=mock(c);p=c.new_page();p.goto(url+lang)
  p.wait_for_function("!document.querySelector('[data-metric-like]').disabled")
  card=p.locator('article.card').first;eye=card.locator('[data-metric-views]');heart=card.locator('[data-metric-like]')
  assert eye.get_attribute('data-zero')=='true'
  assert eye.evaluate("e=>getComputedStyle(e).clipPath==='inset(50%)' && e.getBoundingClientRect().width<=1")
  assert not eye.locator('.report-views-empty').count() and heart.locator('[data-count]').is_hidden()
  assert '0' in eye.get_attribute('aria-label') and '0' in heart.get_attribute('aria-label')
  stamp(p);shot(card,'card-zero-'+('en' if lang else 'zh')+'.png');c.close()
 # Independent open CN catalogue and EN article, both use the same persisted
 # anonymous browser UUID. Exercise both BroadcastChannel and storage-only paths.
 for storage_only in (False,True):
  c=b.new_context(viewport={'width':1150,'height':800},reduced_motion='reduce')
  if storage_only:c.add_init_script("Object.defineProperty(window,'BroadcastChannel',{value:undefined})")
  flags,logs,faults=mock(c);catalog=c.new_page();reader=c.new_page()
  assert catalog.goto(url).ok;assert reader.goto(url+'en/reports/'+slug+'/').ok
  reader.bring_to_front()
  ck=catalog.locator('article.card').first.locator('[data-metric-like]')
  rk=reader.locator('[data-metric-like]')
  catalog.wait_for_function("!document.querySelector('[data-metric-like]').disabled")
  reader.wait_for_function("!document.querySelector('[data-metric-like]').disabled")
  assert ck.locator('[data-count]').is_hidden() and rk.locator('[data-count]').is_hidden()
  assert catalog.locator('article.card').first.locator('[data-metric-views]').get_attribute('data-zero')=='true' or flags['views']==1
  reader.wait_for_timeout(2200);assert flags['views']==1,logs
  # Existing article updates without reload after a confirmed catalogue like.
  catalog.bring_to_front();faults['abort_like']=True;ck.focus();catalog.keyboard.press('Space')
  catalog.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='true'")
  reader.bring_to_front();reader.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='true'")
  assert flags['likes']==1 and rk.locator('[data-count]').inner_text()=='1' and flags['views']==1
  retries=[x for x in logs if x[0].endswith('/like')]
  assert len(retries)==2 and retries[0][1]==retries[1][1]
  # Cancel on the very first article click; catalogue mirrors the server result.
  rk.click();reader.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='false'")
  catalog.bring_to_front();catalog.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='false'")
  assert flags['likes']==0 and ck.locator('[data-count]').inner_text()=='0' and ck.locator('[data-count]').is_hidden() and flags['views']==1
  # Hold a catalogue GET at the liked=true snapshot; cancel from reader before
  # releasing the old response. The stale response must never restore the like.
  faults['hold_get_for']=catalog;reader.bring_to_front();rk.click()
  reader.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='true'")
  catalog.bring_to_front();catalog.wait_for_timeout(350)
  assert faults['held'] is not None,logs
  reader.bring_to_front();rk.click();reader.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==='false'")
  catalog.bring_to_front();catalog.wait_for_timeout(180)
  held,val=faults['held'];assert val['reports'][slug]['liked'];held.fulfill(json=val)
  catalog.wait_for_timeout(500)
  assert not flags['likes'] and ck.get_attribute('aria-pressed')=='false' and ck.locator('[data-count]').inner_text()=='0' and ck.locator('[data-count]').is_hidden()
  # An unavailable pre-toggle revalidation must not send a mutation or fake like.
  catalog.wait_for_timeout(250);faults['fail_get_for']=catalog
  ck.click();catalog.wait_for_timeout(350)
  assert ck.get_attribute('aria-pressed')=='false' and flags['likes']==0
  assert flags['views']==1,logs
  calls=[x for x in logs if x[0].endswith('/view') or x[0].endswith('/like')]
  assert len({x[2] for x in calls})==1 and all(x[2] for x in calls)
  assert len([x for x in calls if x[0].endswith('/like')])==5,logs
  c.close()
 # DNT: anonymous read-only GET, user identity and writes absent.
 c=b.new_context();c.add_init_script("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})")
 flags,logs,_=mock(c);p=c.new_page();p.goto(url+'reports/'+slug+'/');p.wait_for_timeout(2300)
 assert flags['views']==0 and p.locator('[data-metric-like]').is_disabled() and all(not x[2] for x in logs);assert p.evaluate("localStorage.getItem('weltin.metrics.client.v1')===null");c.close()
 b.close()
srv.shutdown();print('PASS private engagement QA: fallback, bilingual placement, 10/37/15, responsive/keyboard, burst, reduced motion, totals, toggle, real repeats, retry/idempotence, privacy, PDF-click event, CN/EN cross-tab, storage fallback, stale GET rejection, unavailable revalidation. Preview:',out)
