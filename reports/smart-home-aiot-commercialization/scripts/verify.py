"""Read back final PDF, verify bounds/links and create contact sheets for visual review."""
from pathlib import Path
import re, json, hashlib,sys,csv,unicodedata
import pymupdf as fitz
from PIL import Image,ImageDraw
from lxml import html
r=Path(__file__).resolve().parents[1]
lang='en' if '--en' in sys.argv else 'zh';en=lang=='en'
q=r/'qa'/lang
m=json.loads((q/'render-metadata.json').read_text())
pdf=r/'output'/json.loads((r/'report.json').read_text()).get('output_'+lang,'embodied-ai-software-report-en.pdf' if en else '具身智能模型与数据软件研究_中文版.pdf');f=fitz.open(pdf);pages=[];pl=[];cols=3;thumbwidth=300
normalize=lambda s:re.sub(r'\s+','',s)
bad=[];warn=[];lnc=[0,0];toc=f.resolve_names();doc=html.parse(str(q/'print.html'))
ids={t.get('id') for t in doc.xpath('//*[@id]') if t.get('id')};hrefs=[x.get('href') for x in doc.xpath('//a[@href]')];errs=[v for v in hrefs if v.startswith('#') and v[1:] not in ids]
if errs:bad.append(('missing_source_anchors',sorted(set(errs))))
meta=[]
for k,page in enumerate(f):
 pd=page.get_text('dict');tx=page.get_text();n=normalize(tx);pl.append(n)
 if re.search(r'(?m)^(?:图表|Exhibit)\s*[0-9０-９]+|本次编辑修订|/workspace/scratch|file://|写作结构与图表表达',tx):bad.append((k+1,'unexpected internal labels'))
 spans=[s for b in pd['blocks'] if 'lines' in b for li in b['lines'] for s in li['spans'] if s['text'].strip()]
 for s in spans:
  x0,y0,x1,y1=s['bbox']
  if s['color']!=0:bad.append((k+1,'nonblack',s['text']))
  if x0<10 or y0<5 or x1>page.rect.width-8 or y1>page.rect.height-5:bad.append((k+1,'outside',s['text'],s['bbox']))
  if chr(65533) in s['text']:bad.append((k+1,'replacement',s['text']))
 if k and not any(s['bbox'][2]>530 and s['bbox'][1]>775 and re.search(str(k+1)+r'\s*$',s['text']) for s in spans):bad.append((k+1,'right_footer_missing'))
 if k and normalize(json.loads((r/'report.json').read_text())['masthead_en' if en else 'masthead']) not in n:bad.append((k+1,'masthead'))
 for l in page.get_links():
  if l['kind']==fitz.LINK_GOTO and (l.get('page',-1)<0 or l['page']>=len(f)):bad.append((k+1,'internal_page',l))
  if l['kind']==fitz.LINK_NAMED and (l.get('page',-1)<0 or l.get('page',len(f))>=len(f) or l.get('nameddest') not in ids):bad.append((k+1,'dead named jump',l))
  if l['kind']==fitz.LINK_URI:
   lnc[0]+=1
   if not l['uri'].startswith(('https://','http://')):bad.append((k+1,'external_path',l['uri']))
  else:lnc[1]+=1
 body=[s for s in spans if 48 < s['bbox'][1] < 780]
 if k and (len(n)<125 or (body and max(s['bbox'][3] for s in body)<345)):warn.append((k+1,'sparse page'))
 p=page.get_pixmap(matrix=fitz.Matrix(thumbwidth/page.rect.width,thumbwidth/page.rect.width),alpha=False)
 img=Image.frombytes('RGB',(p.width,p.height),p.samples);pages.append(img)
 meta.append({'page':k+1,'chars':len(n),'spans':len(spans),'bottom_body_pt':round(max((s['bbox'][3] for s in body),default=0),1),'start':tx.replace('\n',' ')[:100]})
src_file=r/'source_log.csv' if (r/'source_log.csv').is_file() else r/'data/source_log.csv'
with src_file.open(encoding='utf-8-sig') as fp: refrows=list(csv.DictReader(fp))
for idx,rec in enumerate(refrows,1):
 if not re.fullmatch(r'S?0*'+str(idx),str(rec.get('source_id') or rec.get('reference_no'))) or f'user-content-ref-{idx}' not in ids:bad.append((idx,'source log mismatch'))
 urls={u.split('#')[0].rstrip('/') for u in hrefs if u.startswith('http')}
 url=rec.get('url') or rec.get('原始公开URL')
 if url.split('#')[0].rstrip('/') not in urls:bad.append((idx,'public URL missing',url))
 if (rec.get('accessed_date') or rec.get('资料截止日') or '')>'2026-12-24' or (re.match('^2[0-9]{3}-[0-9]{2}-[0-9]{2}$',rec.get('publication_date_or_access','')) and rec['publication_date_or_access']>'2026-12-24'):bad.append((idx,'post-cutoff source'))
if 'evidence_id' in refrows[0] and len({r['evidence_id'] for r in refrows})!=len(refrows):bad.append('duplicate evidence identifiers')
kw=('Keywords: ' if en else '关键词：')+(', ' if en else '、').join(m['keywords'])
if normalize(kw) not in pl[0]:bad.append((1,'six keywords'))
if not all(normalize(v) in pl[0] for v in (m['title'],'Weltin Shao' if en else '作者：Weltin Shao','Data cutoff: 24 December 2026' if en else '数据截止日期：2026年12月24日')):bad.append((1,'cover metadata'))
exp=[]
for i,(ti,un) in enumerate(zip(m['titles'],m['units']),1):
 pg=[j+1 for j,page in enumerate(f) if normalize(ti) in normalize(' '.join(s['text'] for b in page.get_text('dict')['blocks'] if 'lines' in b for li in b['lines'] for s in li['spans'] if 12.1<s['size']<12.7))]
 if len(pg)!=1:bad.append((i,'title count',ti,pg));continue
 j=pg[0]
 if un and normalize(un) not in pl[j-1]:bad.append((i,'unit missing',un,j))
 source=[s for num,s in m['figure_sources'] if int(num)==i]
 if len(source)>1:bad.append((i,'multiple sources',source))
 if source and not all(any(normalize(s) in n for n in (pl[j-1:j+1] if en and i==1 else [pl[j-1]])) for s in source):bad.append((i,'source absent from figure pages',source,j))
 exp.append((i,j,ti))
for a in range(0,len(pages),9):
 group=pages[a:a+9];h=pages[0].height+29;out=Image.new('RGB',(cols*(thumbwidth+12),((len(group)+cols-1)//cols)*h),'#E3E6E5')
 d=ImageDraw.Draw(out)
 for off,p in enumerate(group):
  x=(off%cols)*(thumbwidth+12)+6;y=(off//cols)*h+4;out.paste(p,(x,y));d.text((x+5,y+p.height+2),f'{a+off+1:02d} / {len(f):02d}',fill='#151A1C')
 out.save(q/f'pages-{a+1:02d}.jpg',quality=88)
rpt={'file':pdf.name,'pages':len(f),'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'size':pdf.stat().st_size,'pdf_links':lnc,'public_urls':len(set(i for i in hrefs if i.startswith('http'))),'source_entries':len(refrows),'internal_anchor_ids':len(ids),'exhibits':exp,'metadata':meta,'errors':bad,'warnings':warn}
(q/'verification.json').write_text(json.dumps(rpt,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in rpt.items() if k not in ('metadata','exhibits')},ensure_ascii=False));print([(a['page'],a['bottom_body_pt'],a['chars']) for a in meta])
if bad:sys.exit(1)
