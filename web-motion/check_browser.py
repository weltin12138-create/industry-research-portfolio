"""Browser smoke tests for the two enhanced homepages. Point CHROMIUM_BIN to an installed browser."""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from functools import partial
from playwright.sync_api import sync_playwright
import os,tempfile,threading,json,shutil
ROOT=Path(__file__).resolve().parents[1]; DOCS=ROOT/'docs'
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def copyfile(self,source,outputfile):
  try:super().copyfile(source,outputfile)
  except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError):pass
def run():
 count=len(json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf-8')))
 output=Path(os.environ.get('MOTION_PREVIEWS',Path(tempfile.gettempdir())/'weltin-motion-preview'));output.mkdir(exist_ok=True,parents=True)
 srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)));threading.Thread(target=srv.serve_forever,daemon=True).start()
 base='http://127.0.0.1:'+str(srv.server_port)+'/'; results=[]
 chrome=os.getenv('CHROMIUM_BIN') or shutil.which('google-chrome') or next((str(x) for x in [Path(os.getenv('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe'] if x.is_file()),None)
 with sync_playwright() as pw:
  browser=pw.chromium.launch(headless=True,**({'executable_path':chrome} if chrome else {}),args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  for width,lang,theme,rm in [(1440,'','light',False),(1440,'','dark',False),(900,'en/','light',False),(390,'','dark',True),(320,'en/','light',True)]:
   ctx=browser.new_context(viewport={'width':width,'height':850},color_scheme=theme,reduced_motion='reduce' if rm else 'no-preference')
   page=ctx.new_page();errors=[];external=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:external.append(r.url) if not r.url.startswith((base,'data:','blob:')) else None)
   print('begin',width,lang,theme,flush=True);page.set_default_timeout(25000); assert page.goto(base+lang).ok
   page.wait_for_selector('[data-accordion-mounted="true"]',state='attached');page.wait_for_timeout(1800)
   assert page.locator('h1').count()==1 and page.locator('article.card').count()==count and page.locator('article.card:visible').count()==min(15,count)
   assert page.locator('html').get_attribute('data-theme')==theme
   print('width',width,lang,theme,page.evaluate('[document.documentElement.scrollWidth,innerWidth]'),flush=True)
   page.wait_for_timeout(200)
   if not page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'):
    print(page.evaluate('Array.from(document.querySelectorAll("*")).map(e=>[e.tagName,e.className?.baseVal||String(e.className),Math.round(e.getBoundingClientRect().right)]).filter(r=>r[2]>innerWidth+1).slice(0,15)'),flush=True);page.screenshot(path=str(output/'overflow.png'));raise AssertionError('overflow')
   assert page.locator('[data-report-index]').count() == (3 if page.locator('[data-motion-album]').evaluate('e=>e.clientWidth')<510 else 5)
   featured_count=page.locator('.wr-album-progress span').count()
   assert featured_count==10, ('Featured count',featured_count)
   page.locator('.wr-accordion [data-album-next]').focus()
   before=page.locator('.wr-album-progress [data-current]').evaluate("n=>[...n.parentElement.children].indexOf(n)")
   page.locator('.wr-accordion [data-album-next]').click()
   after=page.locator('.wr-album-progress [data-current]').evaluate("n=>[...n.parentElement.children].indexOf(n)");assert after==(before+1)%featured_count,(before,after)
   if width in (1440,390):
    page.evaluate('scrollTo(0,0)');page.mouse.move(0,0);page.wait_for_timeout(1800);page.screenshot(path=str(output/f'Weltin-Research-{width}-{theme}.png'),timeout=30000,animations='allow')
   card=page.locator('article.card').first;card.scroll_into_view_if_needed();flip=card.locator('.flip-card');flip.wait_for()
   flip.focus();page.keyboard.press('Enter');assert flip.get_attribute('aria-pressed')=='true'
   assert card.locator('[data-flip-summary]').inner_text().strip()
   page.wait_for_timeout(900)
   assert card.locator('.wr-flip-read').get_attribute('href')
   if width==1440 and theme=='dark':
    card.locator('.card-media').screenshot(path=str(output/'Weltin-Research-report-reverse.png'))
   page.keyboard.press('Enter');assert flip.get_attribute('aria-pressed')=='false'
   other='dark' if theme=='light' else 'light'
   opt=page.locator(f'[data-theme-option="{other}"]')
   if opt.count():
    opt.click();assert page.locator('html').get_attribute('data-theme')==other
    page.locator('[data-theme-option="system"]').click();assert page.locator('html').get_attribute('data-theme')==theme
   else:
    selector=page.locator('[data-theme-select]')
    if selector.count() and selector.locator('option[value="system"]').count():
     selector.select_option(other);assert page.locator('html').get_attribute('data-theme')==other
     selector.select_option('system');assert page.locator('html').get_attribute('data-theme')==theme
   assert not errors,errors;assert not external,external
   results.append([width,lang or 'zh',theme,'ok']);ctx.close()
  ctx=browser.new_context(java_script_enabled=False)
  for lang in ('','en/'):
   p=ctx.new_page();assert p.goto(base+lang).ok
   assert p.locator('h1').is_visible() and p.locator('.card-title a:visible').count()==min(count,15)
   directory=p.locator('details.report-directory')
   directory.locator('summary').click()
   assert directory.locator('a:visible').count()==count
   assert set(directory.locator('a').evaluate_all('xs=>xs.map(x=>x.href)'))==set(p.locator('.card-title a').evaluate_all('xs=>xs.map(x=>x.href)'))
   covers=p.locator('[data-album-slide] a')
   assert covers.count()==10 and len(set(covers.evaluate_all('xs=>xs.map(x=>x.href)')))==10
   assert p.locator('.hero-intro .hero-lede').is_visible() and p.locator('.hero-intro .actions a:visible').count()==2
   p.close()
  ctx.close();browser.close()
 srv.shutdown(); print(json.dumps(results), 'no-JS OK',output)
if __name__=='__main__':run()

