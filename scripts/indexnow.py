#!/usr/bin/env python3
"""Notify IndexNow only after a real, successful Pages deployment. Local dry-run is offline."""
import argparse, csv, io, json, os, re, subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib import parse, request
from xml.etree import ElementTree as ET

HOST = 'weltinresearch.cn'
ORIGIN = 'https://' + HOST
REPO = 'weltin12138-create/industry-research-portfolio'
NOTIFY_PATH = ".github/workflows/indexnow.yml"
POST_STEP = "Submit verified URLs once"
PAGES_PATH = 'dynamic/pages/pages-build-deployment'
PAGES_WORKFLOW_ID = 466517606
PAGES_NAMES = frozenset(('pages build and deployment','pages-build-deployment'))
ENDPOINT = 'https://api.indexnow.org/indexnow'
MAX_URLS = 250  # intentional: fail rather than send a whole archive after a bad release
ROUTES = re.compile(r'/(?:en/)?(?:reports|data|topics)/[a-z0-9]+(?:-[a-z0-9]+)*/')
SHA = re.compile(r'[a-f0-9]{40}')
# Inaugural, allowlisted release only. Never walk the old 41-report archive.
BOOTSTRAP_BASE = '808e5cdb96cdc5ec636737c537b329efbf7e5718'
BOOTSTRAP_SLUGS = frozenset(("""
asml-lithography-installed-base costco-membership-warehouse-economics naura-equipment-acceptance-economics
smic-foundry-capacity-returns uber-platform-order-economics us-home-security-subscriptions
singapore-commercial-rooftop-solar singapore-condominium-ev-charging amec-etch-deposition-economics
montage-server-interconnect-market jcet-packaging-capital-recovery innolight-optical-transceiver-unit-economics
catl-storage-battery-systems xiaomi-mainland-nev-deliveries-and-mix garmin-fitness-segment amd-instinct-cloud-economics
""").split())

def git(*args):
    return subprocess.check_output(['git', *args])

def blob(rev, name):
    return git('show', rev + ':' + name)

def urls(rev):
    root = ET.fromstring(blob(rev, 'docs/sitemap.xml'))
    return {e.text for e in root.findall('{*}url/{*}loc') if e.text}

def route(url):
    s = parse.urlsplit(url)
    return url == ORIGIN + s.path and bool(ROUTES.fullmatch(s.path))

class Content(HTMLParser):
    void = set('area base br col embed hr img input link meta param source track wbr'.split())
    def __init__(self, data):
        super().__init__(convert_charrefs=True)
        self.stack, self.words, self.canon, self.links = [], [], [], []
        self.noindex = False
        self.feed(data.decode('utf-8')); self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and 'canonical' in a.get('rel','').lower().split():
            self.canon.append(a.get('href'))
        if tag == 'meta' and a.get('name','').lower() in ('robots','bingbot') and any(
            s in re.split(r'[,\s]+',a.get('content','').lower()) for s in ('noindex','none')):
            self.noindex = True
        active, ignore = self.stack[-1][1:] if self.stack else (False,False)
        active = active or tag == 'main'
        ignore = ignore or tag in ('nav','footer','button','script','style','noscript','svg') or 'data-report-metrics' in a
        if active and not ignore and tag == 'a' and not a.get('href','').startswith('#'):
            self.words.append(a.get('href','')); self.links.append(a.get('href',''))
        if tag not in self.void: self.stack.append((tag,active,ignore))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void: self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in reversed(range(len(self.stack))):
            if self.stack[i][0] == tag:
                del self.stack[i:]; break

    def handle_data(self, data):
        if self.stack and self.stack[-1][1:] == (True,False): self.words.append(data)

    def content(self):
        return ' '.join(' '.join(self.words).split())

def csvs(rev, u, data):
    # Only first-party published, standardised CSVs linked by an independent dataset page.
    if '/data/' not in parse.urlsplit(u).path: return {}
    refs = {parse.urljoin(u, ref) for ref in Content(data).links}
    return {v: blob(rev,'docs'+parse.urlsplit(v).path) for v in refs
            if re.fullmatch(re.escape(ORIGIN)+r'/assets/data-files/datasets/[a-zA-Z0-9_-]+\.csv',v)}

def series(items):
    return {k:list(csv.reader(io.StringIO(b.decode('utf-8-sig'),newline=''))) for k,b in items.items()}

def plan(base, head):
    if not all(SHA.fullmatch(s) for s in (base,head)): raise ValueError('Invalid Git revision')
    subprocess.run(['git', 'merge-base','--is-ancestor',base,head],check=True)
    before, now = urls(base), urls(head)
    out = {}
    for u in sorted(now):
        if not route(u): continue
        path = 'docs' + parse.urlsplit(u).path + 'index.html'
        doc = blob(head,path)
        data_change = False
        if u in before:
            prior = blob(base,path)
            if '/data/' in parse.urlsplit(u).path:
                data_change = series(csvs(base,u,prior)) != series(csvs(head,u,doc))
            if prior == doc and not data_change: continue
            prior = Content(prior)
        page = Content(doc)
        if page.noindex or page.canon != [u] or not page.content():
            raise ValueError(f'Invalid mapped canonical: {u}')
        if u not in before or data_change or prior.content() != page.content():
            out[u] = doc
    if len(out) > MAX_URLS: raise ValueError(f'Change cap exceeded: {len(out)}')
    return out

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs): return None

def fetch(url, *, body=None, auth=None, limit=8_000_000):
    headers = {'User-Agent':'WeltinResearch-IndexNow/1.0','Cache-Control':'no-cache'}
    if body is not None: headers['Content-Type'] = 'application/json; charset=utf-8'
    if auth:
        if not url.startswith(f'https://api.github.com/repos/{REPO}/actions/'): raise ValueError('Bad API host')
        headers['Authorization'] = 'Bearer ' + auth
    with request.build_opener(NoRedirect).open(request.Request(url, data=body, headers=headers),timeout=20) as r:
        data = r.read(limit+1)
        if len(data)>limit: raise ValueError('Unexpected response size')
        return r.status, data

def previous(event):
    w = event.get('workflow_run',{})
    if not (event.get('action')=='completed' and w.get('path')==PAGES_PATH
       and w.get('workflow_id')==PAGES_WORKFLOW_ID and w.get('name') in PAGES_NAMES
       and w.get('conclusion')=='success' and w.get('head_branch')=='main'
       and w.get('head_repository',{}).get('full_name')==REPO
       and event.get('repository',{}).get('full_name')==REPO):
        raise ValueError('Unexpected workflow event')
    head = w['head_sha']
    if not SHA.fullmatch(head) or git('rev-parse','HEAD').decode().strip()!=head:
        raise ValueError('Checked-out SHA is not the deployed SHA')
    token = os.environ.get('GITHUB_TOKEN')
    workflow, run, number = int(w['workflow_id']), int(w['id']), int(w['run_number'])
    found = []
    current_seen = False
    for pg in range(1,5):
        url=f'https://api.github.com/repos/{REPO}/actions/workflows/{workflow}/runs?branch=main&status=success&per_page=100&page={pg}'
        status,b=fetch(url,auth=token)
        if status!=200: raise ValueError('Cannot verify previous Pages deployment')
        runs=json.loads(b)['workflow_runs']
        for v in runs:
            if (v.get('path')!=PAGES_PATH or v.get('workflow_id')!=PAGES_WORKFLOW_ID
                or v.get('name') not in PAGES_NAMES or v.get('head_branch')!='main'
                or v.get('head_repository',{}).get('full_name')!=REPO or v.get('conclusion')!='success'):
                continue
            n=int(v['run_number'])
            if n>number: raise ValueError('A newer deployment already succeeded; skip stale run')
            if v['id']==run:
                if n!=number or v.get('head_sha')!=head or v.get('run_attempt')!=w.get('run_attempt'):
                    raise ValueError('Official Pages run differs from event deployment')
                current_seen=True
            if n<number and v['id']!=run: found.append((n,v['head_sha']))
        if (found and current_seen) or len(runs)<100: break
    if not current_seen: raise ValueError('Official current Pages deployment not found')
    if not found: raise ValueError('No verified previous successful deployment: no bulk backfill')
    return max(found)[1], head

def api(path, http=fetch):
    status,data=http(f'https://api.github.com/repos/{REPO}/actions/'+path,auth=os.environ.get('GITHUB_TOKEN'))
    if status!=200: raise ValueError('Cannot read Actions receipt ledger')
    return json.loads(data)

def job_receipt(jobs):
    """Only the exact POST step's server-recorded success advances delivery state.
    No step started => safe to recover. A started but inconclusive POST holds all retry.
    """
    if len(jobs)>1: raise ValueError('Unexpected notifier job count')
    if not jobs: return None
    job=jobs[0]
    name=job.get('name','')
    if not re.fullmatch(r'IndexNow [a-f0-9]{40}',name): raise ValueError('Unrecognised notification job, no safe retry')
    posts=[step for step in job.get('steps',[]) if step.get('name')==POST_STEP]
    if len(posts)>1: raise ValueError('Unexpected duplicate POST steps')
    if not posts:
        # Missing receipt is not proof of zero POST: a successful job MUST record
        # the named step. A renamed/truncated step history otherwise causes a replay.
        status, outcome = job.get('status'), job.get('conclusion')
        steps = job.get('steps',[])
        if status in ('queued','pending','waiting','requested') and not job.get('started_at'):
            return None
        if status=='completed' and outcome in ('skipped','cancelled') and not steps and not job.get('started_at'):
            return None
        preflights=[step for step in steps if step.get('name')=='Verify notification cursor and live public bytes (zero POST)']
        if (status=='completed' and outcome in ('failure','cancelled','timed_out','skipped')
            and len(preflights)==1 and preflights[0].get('status')=='completed'
            and preflights[0].get('conclusion') in ('failure','cancelled','timed_out','skipped')):
            return None
        raise ValueError('Missing named POST receipt without proven preflight stop. HOLD; no safe replay.')
    post=posts[0]
    if post.get('status')=='completed' and post.get('conclusion')=='success':
        return name.split()[1]
    if post.get('conclusion')=='skipped' or (not post.get('started_at') and post.get('status') in ('queued','pending','waiting','requested')):
        return None
    raise ValueError('Prior POST may have been received. HOLD; inspect that attempt, never auto-resubmit.')

def cursor(run_id, attempt, current_head, get=api):
    """Read contiguous workflow run/attempt metadata with existing actions:read.
    Protect against gaps/deletion or ambiguous sends; pending jobs never advanced state.
    """
    own=get(f'runs/{run_id}')
    if own.get('path')!=NOTIFY_PATH or own.get('event')!='workflow_run':
        raise ValueError('Not the authorised notification workflow')
    workflow=int(own['workflow_id'])
    expected=None
    own_seen=False
    for pg in range(1,11):
        runs=get(f'workflows/{workflow}/runs?event=workflow_run&per_page=100&page={pg}')['workflow_runs']
        for r in runs:
            if r.get('path')!=NOTIFY_PATH or r.get('event')!='workflow_run':
                raise ValueError('Unrecognised receipt ledger')
            number=int(r['run_number'])
            if expected is None:
                if number<int(own['run_number']): raise ValueError('Current notification run missing from ledger')
                expected=number
            if number!=expected: raise ValueError('Missing or unordered prior notification run; no safe retry')
            expected-=1
            max_attempt=int(r['run_attempt'])
            if int(r['id'])==run_id:
                own_seen=True
                if max_attempt!=attempt: raise ValueError('Current notification attempt not current')
                max_attempt=attempt-1
            elif r.get('status') in ('queued','pending','requested','waiting'):
                # Earlier attempts may have an accepted receipt even if a rerun is queued.
                max_attempt-=1

            for att in range(max_attempt,0,-1):
                jobs=get(f'runs/{r["id"]}/attempts/{att}/jobs?per_page=100')
                if jobs.get('total_count')!=len(jobs['jobs']): raise ValueError('Incomplete receipt job list')
                if not jobs['jobs']:
                    detail=get(f'runs/{r["id"]}/attempts/{att}')
                    if detail.get('conclusion') not in ('cancelled','skipped') and detail.get('status') not in ('queued','pending','requested','waiting'):
                        raise ValueError('Missing prior job receipt; no safe retry')
                accepted=job_receipt(jobs['jobs'])
                if accepted is not None:
                    # A stale event must never send an older revision.
                    subprocess.run(['git','merge-base','--is-ancestor',accepted,current_head],check=True)
                    if not own_seen: raise ValueError('Newer notification already has a receipt; skip old event')
                    return accepted
        if len(runs)<100:
            if expected!=0 or not own_seen or int(own['run_number'])==0:
                raise ValueError('Incomplete first notification ledger; no historical resend')
            # All previous attempts safely stopped before POST, including failed bootstrap.
            return None
    raise ValueError('Receipt history exceeds review limit')

def first_base(head):
    installs=git('log','--format=%H','--diff-filter=A','--reverse',BOOTSTRAP_BASE+'..'+head,
                 '--',NOTIFY_PATH).decode().splitlines()
    if not installs: raise ValueError('No known workflow installation')
    return git('rev-parse',installs[0]+'^').decode().strip()

def bootstrap_plan(base, head):
    # Once any POST was accepted the cursor is used instead; this is only the first
    # authorised batch plus actual material changes since workflow installation.
    changed=plan(base,head)
    allowed={ORIGIN+prefix+slug+'/' for prefix in ('/reports/','/en/reports/') for slug in BOOTSTRAP_SLUGS}
    eligible=allowed & (urls(head)-urls(BOOTSTRAP_BASE))
    additions={u:data for u,data in plan(BOOTSTRAP_BASE,head).items() if u in eligible}
    result=dict(sorted((changed | additions).items()))
    if len(result)>MAX_URLS: raise ValueError('Initial change cap exceeded')
    return result

def release_plan(base,head,accepted=None):
    return plan(accepted,head) if accepted is not None else bootstrap_plan(base,head)

def ownership(head):
    names=git('ls-tree','--name-only',head+':docs').decode().splitlines()
    keys=[n[:-4] for n in names if re.fullmatch(r'[a-f0-9]{32}\.txt',n)]
    if len(keys)!=1: raise ValueError('Expected exactly one public IndexNow ownership marker')
    k=keys[0]
    if blob(head,'docs/'+k+'.txt').decode('ascii').strip()!=k: raise ValueError('Mismatched local key')
    return k

def prepare(docs,k,http=fetch,dependencies=None):
    if len(docs)>MAX_URLS or any(not route(u) for u in docs): raise ValueError('Invalid URL batch')
    ku=ORIGIN+'/'+k+'.txt'
    if docs:
        code,raw=http(ku)
        if code!=200 or raw.decode('ascii').strip()!=k: raise ValueError('Live ownership not verified')
        for u,expected in (docs | (dependencies or {})).items():
            code,raw=http(u)
            if code!=200 or raw!=expected: raise ValueError(f'Live page differs from deployed revision: {u}')
    return dict(host=HOST,key=k,keyLocation=ku,urlList=list(docs))

def send(payload,http=fetch):
    k=payload.get('key','')
    if not re.fullmatch(r'[a-f0-9]{32}',k) or set(payload)!={'host','key','keyLocation','urlList'} or payload['host']!=HOST or payload['keyLocation']!=ORIGIN+'/'+k+'.txt':
        raise ValueError('Invalid preverified payload')
    batch=payload['urlList']
    if not isinstance(batch,list) or len(set(batch))!=len(batch) or len(batch)>MAX_URLS or any(not route(u) for u in batch):
        raise ValueError('Invalid preverified URL batch')
    if not batch: return {'count':0,'status':'no-material-changes'}
    # Never retry a POST automatically (the remote party may already have received it).
    code,_=http(ENDPOINT,body=json.dumps(payload).encode())
    if code not in (200,202): raise ValueError(f'IndexNow returned {code}')
    return {'count':len(batch),'status':('received' if code==200 else 'received-pending-verification'),'http':code}

def notify(docs,k,http=fetch,dependencies=None):
    # Offline fixture helper: production always separates preflight and POST steps.
    return send(prepare(docs,k,http,dependencies),http)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--from-sha'); ap.add_argument('--to-sha')
    ap.add_argument('--event');ap.add_argument('--preflight');ap.add_argument('--submit')
    ap.add_argument('--bootstrap',action='store_true',help='Include inaugural allowlisted batch (offline only)')
    a=ap.parse_args()
    if a.event:
        if a.from_sha or a.to_sha or a.bootstrap or os.environ.get('GITHUB_EVENT_NAME')!='workflow_run' or bool(a.preflight)==bool(a.submit):
            raise ValueError('Live sends require separate official Pages workflow preflight and POST steps')
        event=json.loads(Path(a.event).read_text())
        if a.preflight:
            _,head=previous(event)
            accepted=cursor(int(os.environ['GITHUB_RUN_ID']),int(os.environ['GITHUB_RUN_ATTEMPT']),head)
            base=accepted or first_base(head)
            docs=release_plan(base,head,accepted)
            print(json.dumps({'cursor':accepted,'base':base,'deployed':head,'count':len(docs),'urls':list(docs)},indent=2),flush=True)
            deps={v:b for u,html in docs.items() for v,b in csvs(head,u,html).items()}
            payload=prepare(docs,ownership(head),dependencies=deps)
            # Re-check the latest successful Pages deployment immediately after all live byte checks.
            _,latest=previous(event)
            if latest!=head: raise ValueError('Deployment changed during preflight')
            Path(a.preflight).write_text(json.dumps({'head':head,'payload':payload}),encoding='utf-8')
            print('Preflight complete. Zero POST attempted.',flush=True)
        else:
            prepared=json.loads(Path(a.submit).read_text(encoding='utf-8'))
            head=event['workflow_run']['head_sha']
            if prepared['head']!=head or git('rev-parse','HEAD').decode().strip()!=head:
                raise ValueError('Incorrect preverified deployment')
            print(json.dumps(send(prepared['payload'])),flush=True)
    else:
        if a.preflight or a.submit or not(a.from_sha and a.to_sha): ap.error('Dry run requires --from-sha and --to-sha')
        docs=bootstrap_plan(a.from_sha,a.to_sha) if a.bootstrap else plan(a.from_sha,a.to_sha)
        print(json.dumps({'base':a.from_sha,'deployed':a.to_sha,'count':len(docs),'urls':list(docs)},indent=2))
        print('Dry run: no HTTP requests sent.')

if __name__=='__main__': main()
