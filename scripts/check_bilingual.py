"""Compare numbered exhibits, table shapes, numeric text and source links in the bilingual edition."""
from pathlib import Path
import re,json,subprocess,sys,csv,hashlib
from lxml import html,etree
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
NUM=re.compile(r'(?<![A-Za-z])[-−+]?\d[\d,]*(?:\.\d+)?(?:%|‰)?')
def nums(s):return [x.replace(',','').replace('−','-') for x in NUM.findall(s)]
def read(p):
    data=subprocess.check_output(['pandoc','-f','gfm+raw_html-tex_math_dollars','-t','html5','--wrap=none'],input=p.read_bytes())
    el=html.fragment_fromstring(data.decode(),create_parent='div')
    tx=lambda n:' '.join(''.join(n.itertext()).split())
    figs=[];current=None
    for e in el:
        v=tx(e)
        m=re.match(r'(?:图表|Exhibit)\s*(\d+)\s*[:：｜|]?\s*(.*)',v) if e.tag=='p' else None
        if m:
            current={'n':int(m[1]),'title':m[2],'table':None,'imgs':[]};figs.append(current)
        elif current is not None and e.tag=='table':
            current['table']=[[tx(c) for c in tr.xpath('./th|./td')] for tr in e.xpath('.//tr')]
        elif current is not None and (e.tag in ('figure','p')) and e.xpath('.//img'):
            current['imgs']=[x.get('src') for x in e.xpath('.//img')]
    urls=[a.get('href') for a in el.xpath('//a[@href]') if a.get('href').startswith('https://')]
    hrefs=[a.get('href') for a in el.xpath('//a[@href]') if a.get('href').startswith('#')]
    refs=[a.get('name') for a in el.xpath('//a[@name]') if a.get('name').startswith('user-content-ref-')]
    h=[tx(n) for n in el.xpath('./h2')]
    title=tx(el.xpath('./h1')[0])
    return dict(title=title,figs=figs,urls=urls,hrefs=hrefs,refs=refs,sections=h)
def verify(slug):
    p=ROOT/'reports'/slug;a=read(p/'README.md');b=read(p/'README.en.md')
    assert [f['n'] for f in a['figs']]==[f['n'] for f in b['figs']]==list(range(1,len(a['figs'])+1))
    assert a['refs']==b['refs'],(slug,'reference anchors')
    assert a['hrefs']==b['hrefs'],(slug,'citation anchors')
    assert Counter(a['urls'])==Counter(b['urls']),(slug,'external link mismatch',Counter(a['urls'])-Counter(b['urls']),Counter(b['urls'])-Counter(a['urls']))
    assert len(a['sections'])==len(b['sections']),(slug,a['sections'],b['sections'])
    mismatch=[];numcells=0
    for x,y in zip(a['figs'],b['figs']):
        assert [v.replace('.zh.svg','.en.svg') for v in x['imgs']]==y['imgs'],(slug,x['n'],x['imgs'],y['imgs'])
        assert (x['table'] is None)==(y['table'] is None)
        if x['table'] is None:continue
        assert list(map(len,x['table']))==list(map(len,y['table'])),(slug,x['n'],'table shape')
        for row,(xr,yr) in enumerate(zip(x['table'],y['table'])):
            for col,(xc,yc) in enumerate(zip(xr,yr)):
                v,w=nums(xc),nums(yc)
                if v or w:numcells+=1
                if v!=w:mismatch.append((x['n'],row+1,col+1,xc,yc,v,w))
    log=p/'source_log.csv'
    if not log.exists():log=p/'data/source_log.csv'
    source_entries=len(list(csv.DictReader(log.open(encoding='utf-8-sig'))))
    assert source_entries==len(a['refs'])
    info=dict(report_slug=slug,title_cn=a['title'],title_en=b['title'],exhibits=len(a['figs']),sources=source_entries,
        citation_links=len(a['hrefs']),external_urls=len(a['urls']),numerical_table_cells=numcells,numeric_text_differences=mismatch,table_rows=sum(len(f['table'] or []) for f in a['figs']))
    print(json.dumps({k:v for k,v in info.items() if k!='numeric_text_differences'},ensure_ascii=False));print('numeric text differences',len(mismatch))
    q=p/'qa';q.mkdir(exist_ok=True);(q/'bilingual.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
if __name__=='__main__':
    for slug in sys.argv[1:] or ['humanoid-components-cost','embodied-ai-model-data-software']:verify(slug)
