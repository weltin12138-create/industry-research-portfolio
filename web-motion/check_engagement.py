"""Exercise the real engagement client on the built site, with an isolated mock transport."""
import json, os, shutil
from functools import partial
from threading import Thread
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import ROOT, DOCS, Quiet
from pathlib import Path
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)));Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'; rows=json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf-8'));slug=rows[0]['slug']; logs=[]
with sync_playwright() as pw:
 exe=os.getenv('CHROMIUM_BIN') or shutil.which('google-chrome') or next((str(x) for x in [Path(os.getenv('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe'] if x.is_file()),None)
 b=pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
 c=b.new_context(viewport={'width':1360,'height':900},reduced_motion='reduce');p=c.new_page()
 flags={'views':0,'downloads':0,'likes':0,'liked':False}
 def route(r):
  path=r.request.url.split('/qa-api/')[-1]; data=r.request.post_data_json
  if path=='reports':return r.fulfill(json={'reports':{slug:flags}})
  logs.append((path,data))
  if path.endswith('/view'): flags['views']+=1
  if path.endswith('/like'):flags['liked']=data['liked'];flags['likes']=int(flags['liked'])
  if path.endswith('/download'):flags['downloads']+=1
  return r.fulfill(json={**flags,'slug':slug})
 p.route('**/assets/engagement-config.js',lambda r:r.fulfill(content_type='application/javascript',body="window.WELTIN_METRICS_API='/qa-api';"))
 p.route('**/qa-api/**',route)
 assert p.goto(url).ok;p.wait_for_selector('[data-flip-ready=true]')
 card=p.locator('article.card').first;flip=card.locator('.flip-card');flip.scroll_into_view_if_needed()
 p.wait_for_timeout(1200);assert not logs,logs
 for _ in range(2):
  flip.focus();p.keyboard.press('Enter');p.wait_for_timeout(1100);p.keyboard.press('Escape');p.wait_for_timeout(150)
 assert len(logs)==2 and all(x[0].endswith('/view') and x[1]['surface']=='summary' for x in logs),logs
 assert logs[0][1]['event_id']!=logs[1][1]['event_id']
 flip.focus();p.keyboard.press('Enter');p.wait_for_timeout(100);p.keyboard.press('Escape');p.wait_for_timeout(950);assert len(logs)==2,logs
 like=card.locator('[data-metric-like]');like.click();p.wait_for_timeout(220);assert flags['liked']
 like.click();p.wait_for_timeout(220);assert not flags['liked']
 # Visit the real same-origin article. Suppress the PDF transfer: this is a click test only.
 assert p.goto(url+'reports/'+slug+'/').ok;p.wait_for_timeout(2200);assert any(x[1].get('surface')=='article' for x in logs)
 link=p.locator('a[href$=".pdf" i]').first
 c.route('https://raw.githubusercontent.com/**',lambda r:r.fulfill(status=200,content_type='application/pdf',body=b'%PDF-1.4 mock'))
 link.click(modifiers=['Control'],no_wait_after=True);p.wait_for_timeout(500)
 assert flags['downloads']>=1,logs
 print('pass: two deliberate summary reads; short reveal skipped; like/unlike, article read & download click isolated');b.close()
srv.shutdown()

