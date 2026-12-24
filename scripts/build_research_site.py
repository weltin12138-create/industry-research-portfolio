#!/usr/bin/env python3
"""Build the GitHub Pages reading site using the approved public catalog; never glob reports."""
from pathlib import Path
from html import escape, unescape
from urllib.parse import quote, unquote, urlsplit
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT/'scripts/research_site', ROOT/'docs'
REPO = 'https://github.com/weltin12138-create/industry-research-portfolio'
RAW = 'https://raw.githubusercontent.com/weltin12138-create/industry-research-portfolio/main/'
CANON = 'https://weltin12138-create.github.io/industry-research-portfolio/'
CAT = json.loads((SRC/'catalog.json').read_text(encoding='utf-8'))
INDUSTRIES = {'semi':('半导体','Semiconductors'), 'embodied':('具身智能','Embodied AI')}
LANGS = ('zh', 'en')
SKIP = {'zh':'跳至正文','en':'Skip to content'}
def e(x): return escape(str(x), quote=True)
def t(lang, zh, en): return zh if lang=='zh' else en
def ch(lang): return 'zh-CN' if lang=='zh' else 'en'
def idx(lang): return 0 if lang=='zh' else 1
def doc(lang,slug=None): return ('en/' if lang=='en' else '')+(f'reports/{slug}/' if slug else '')
def relroot(path): return '../'*len(Path(path).parts) if path else './'
def public_file(path):
    f=(ROOT/path).resolve(); rp=f.relative_to(ROOT)
    if not f.is_file(): raise FileNotFoundError(rp)
    if rp.suffix.lower() == '.md': return REPO+'/blob/main/'+quote(rp.as_posix())
    return RAW+quote(rp.as_posix())
def write(rel, s):
    dst = OUT/rel; dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(s,encoding='utf-8')
def date_label(iso,lang):
    y,m,d=iso.split('-')
    return f'{y}年{int(m)}月{int(d)}日' if lang=='zh' else f'{int(d)} {("Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec")[int(m)-1]} {y}'
def icon(name):
    if name=='search': return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg>'
    return '<span aria-hidden="true">↗</span>'
def button(url, label, primary=False): return f'<a class="button{" primary" if primary else ""}" href="{e(url)}">{e(label)}</a>'
def header(lang,root,alt):
    home=root+doc(lang)
    return f'''<a class="skip" href="#main">{SKIP[lang]}</a>
<header class="site-header" id="top"><div class="wrap header-inner"><a class="brand" href="{home}" aria-label="{t(lang,"Guanqi Research 首页","Guanqi Research home")}"><img class="sig" src="{root}assets/mark.svg" width="40" height="40" alt="">Guanqi Research</a><nav class="header-links" aria-label="{t(lang,"主导航","Primary")}"><a class="extra-nav" href="{home}#library">{t(lang,"报告","Reports")}</a><a class="extra-nav" href="{home}#resources">{t(lang,"数据与模型","Data &amp; models")}</a><a href="{REPO}">GitHub</a><a class="lang-link" href="{alt}" lang="{t(lang,"en","zh-CN")}" hreflang="{t(lang,"en","zh-CN")}">{t(lang,"English","中文")}</a></nav></div></header>'''
def footer(lang,root):
    home=root+doc(lang)
    return f'''<footer class="site-footer"><div class="wrap footer-inner"><div class="footer-meta"><strong>Guanqi Research</strong><p>{t(lang,"邵观奇的个人行业研究。报告用于学习与交流。","Independent industry research by Guanqi Shao. Published for study and discussion.")}</p></div><nav class="footer-items" aria-label="{t(lang,"页脚","Footer")}"><a href="{home}#library">{t(lang,"报告目录","Report index")}</a><a href="{REPO}">{t(lang,"GitHub 仓库","GitHub repository")} ↗</a><a href="#top">{t(lang,"回到顶部","Back to top")} ↑</a></nav></div></footer>'''
def page(lang,path,title,desc,body,slug=None):
    root=relroot(path); alt_lang=t(lang,'en','zh'); alt=root+doc(alt_lang,slug); target=CANON+path
    image=CANON+'assets/social/'+(slug or 'library')+'.png'
    structured={'@context':'https://schema.org','@type':'Article' if slug else 'CollectionPage','name':title,'description':desc,'inLanguage':ch(lang),'url':target,'image':image,'author':{'@type':'Person','name':'Guanqi Shao'}}
    if slug: structured['headline']=title
    alternates=''.join(f'<link rel="alternate" hreflang="{code}" href="{CANON}{doc(la,slug)}">' for la,code in [('zh','zh-CN'),('en','en'),('zh','x-default')])
    source_meta=''
    if slug:
        md=ROOT/'reports'/slug/t(lang,'README.md','README.en.md')
        source_meta=f'<meta name="research-source-sha256" content="{hashlib.sha256(md.read_bytes().replace(bytes((13,10)),bytes((10,)))).hexdigest()}">'
    js = '' if slug else f'<script defer src="{root}assets/filter.js"></script>'
    return f'''<!doctype html>
<html lang="{ch(lang)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{source_meta}<title>{e(title)} | Guanqi Research</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{target}">{alternates}<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml"><meta property="og:type" content="{"article" if slug else "website"}"><meta property="og:site_name" content="Guanqi Research"><meta property="og:locale" content="{t(lang,"zh_CN","en_US")}"><meta property="og:title" content="{e(title)} | Guanqi Research"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{target}"><meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)} | Guanqi Research"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{image}"><link rel="stylesheet" href="{root}assets/site.css"><script type="application/ld+json">{json.dumps(structured,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script>{js}</head><body>{header(lang,root,alt)}{body}{footer(lang,root)}</body></html>'''
def resource_box(lang):
    cards=[('datasets/README.md','数据目录','Datasets','按报告查找可下载的 CSV 与来源日志。','Find downloadable CSV tables and source registers by report.'),
           ('models/README.md','复算模型','Models','查看公式、情景假设和工作簿的使用范围。','Find the workbooks behind the calculations and their assumptions.'),
           ('templates/research-toolkit.md','研究工具包','Research toolkit','复用从资料记录到结果复核的研究流程。','Reuse the workflow for recording evidence and checking calculations.')]
    return ''.join(f'<div class="resource-box"><a href="{REPO}/blob/main/{f}">{e(t(lang,z,n))} ↗</a><p>{e(t(lang,zc,nc))}</p></div>' for f,z,n,zc,nc in cards)
def photo(r,lang,root,lazy=False):
    cred=r['_credit'];w,h=cred['cropped_dimensions']; loading=' loading="lazy"' if lazy else ''
    return f'<img src="{root}assets/{r["slug"]}/cover-photo.jpg" width="{w}" height="{h}" alt="{e(cred["context_"+lang])}"{loading}>'
def credit(r,lang,root,compact=False,thumbnail=False):
    c=r['_credit']; work=f'<a href="{e(c["source_url"])}">{e(c["title"])}</a>'
    creator=e(c['creator'])
    if c.get('creator_url'):creator=f'<a href="{e(c["creator_url"])}">{creator}</a>'
    lic=f'<a href="{e(c["license_url"])}">{e(c.get("license_display_"+lang) or c["license"])}</a>'
    note=t(lang,'经等比裁切、缩放；原图色彩保留。','Proportionally cropped and resized; original colors retained.')
    label=t(lang,'封面照片 · ','Cover photo · ')
    if thumbnail:
        return f'<p class="photo-credit">{label}{creator} · {lic} · {t(lang,"裁切与缩放","Cropped/resized")} · <a href="{root}{doc(lang,r["slug"])}#photo-credit">{t(lang,"原作与署名","Work & attribution")}</a></p>'
    return f'<p class="photo-credit">{label}{work} · {creator} · {lic} · {note} {e(c["context_"+lang])} <a href="{root}{doc(lang,r["slug"])}#photo-credit">{t(lang,"完整图片信息","Full image credit")}</a></p>' if compact else f'<figcaption class="photo-credit" id="cover-caption">{work} · {creator} · {lic} · {note} {e(c["context_"+lang])} <a href="#photo-credit">{t(lang,"完整图片信息","Full image credit")}</a></figcaption>'
def source_log(slug):
    for rel in ('source_log.csv','data/source_log.csv'):
        p=Path('reports')/slug/rel
        if (ROOT/p).is_file():return p
    raise FileNotFoundError(f'No source log for {slug}')
def home(lang):
    path=doc(lang); root=relroot(path); i=idx(lang); featured=CAT[0]; fslug=featured['slug']; ind=INDUSTRIES[featured['industry']][i]; z=lang=='zh'; dest=root+doc(lang,fslug)
    title=t(lang,'行业研究作品集','Industry research library')
    desc=t(lang,'邵观奇的跨行业研究作品集：在线阅读中英文报告，核对公开来源，下载数据与复算模型。','Read bilingual industry research by Guanqi Shao, trace the evidence to public disclosures, and download the data and calculation models.')
    hero=f'''<main id="main" class="wrap"><section class="hero" aria-labelledby="hero-title"><div><div class="eyebrow">{t(lang,"邵观奇 · 个人研究","GUANQI SHAO / INDEPENDENT RESEARCH")}</div><h1 id="hero-title">{t(lang,"行业研究作品集","Industry research library")}</h1><p class="hero-lede">{t(lang,"我对研究各个行业有浓厚兴趣，在这里发布自己的分析报告。每篇报告从一个具体问题出发，结合企业披露和行业数据，分析技术、需求与经营结果之间的关系。","I’m Guanqi Shao. I study how industries work, starting with a specific question and following the evidence through company filings, industry data and operating results.")}</p><div class="actions">{button('#library',t(lang,'浏览报告 ↓','Explore reports ↓'),True)}{button('#resources',t(lang,'数据与模型','Data & models'))}</div></div><div class="feature-wrap"><a class="feature" href="{dest}">{photo(featured,lang,root)}<span class="feature-caption"><span><span class="micro">{t(lang,"本期选读","FEATURED READING")} / {e(ind)}</span><strong>{e(featured['short'][i])}</strong></span><span class="arrow" aria-hidden="true">→</span></span></a>{credit(featured,lang,root,True)}</div></section>'''
    total=len(CAT); sectors=len({r['industry'] for r in CAT}); workbooks=len({r['excel'] for r in CAT})
    stats='<div class="stats">'+''.join(f'<span class="stat"><b>{n:02d}</b>{e(label)}</span>' for n,label in [(total,t(lang,'篇研究报告','studies')),(sectors,t(lang,'个行业','sectors')),(workbooks,t(lang,'份复算工作簿','workbooks'))])+'</div>'
    filters=''.join(f'<button type="button" class="chip" data-filter="{key}" aria-pressed="{"true" if key=="all" else "false"}">{e(label)}</button>' for key,label in [('all',t(lang,'全部','All'))]+[(key,val[i]) for key,val in INDUSTRIES.items()] if key=='all' or any(x['industry']==key for x in CAT))
    ctrl=f'''<div class="controls" hidden><div class="tools"><div class="filters" role="group" aria-label="{t(lang,'按行业筛选','Filter by industry')}">{filters}</div><label class="search">{icon('search')}<span class="sr-only">{t(lang,'按行业、公司或方向搜索','Search sector, company or topic')}</span><input id="q" type="search" maxlength="150" placeholder="{t(lang,'搜索行业、公司或研究方向','Search sector, company or topic')}"></label></div><p class="results" id="matches" aria-live="polite"></p></div>'''
    cards=[]
    for r in CAT:
        d=root+doc(lang,r['slug']); theme=r['_theme']['accent']
        db=' '.join([r['search'],r['_organizations'],*r['short'],*r['_titles'],*r['desc'],*r['_keywords']])
        cards.append(f'''<article class="card" style="--accent:{theme}" data-industry="{r['industry']}" data-search="{e(db)}"><div class="card-top"><div><div class="card-meta">{r['number']} / {e(INDUSTRIES[r['industry']][i])}</div><h3 class="card-title"><a href="{d}">{e(r['short'][i])}</a></h3></div>{photo(r,lang,root,True)}</div><p class="card-text">{e(r['desc'][i])}</p>{credit(r,lang,root,True,True)}<div class="card-tail"><a href="{d}" aria-label="{e(t(lang,'阅读全文：','Read: ')+r['short'][i])}">{t(lang,'阅读全文','Read report')} →</a><small>{t(lang,'数据截至 ','Data to ')}<time datetime="{r['date']}">{date_label(r['date'],lang)}</time></small></div></article>''')
    empty=f'''<div class="empty" hidden><p>{t(lang,'没有找到匹配的报告。试试其他公司名或清除筛选。','No reports match. Try a different company or clear the filters.')}</p><button type="button" id="reset" class="button">{t(lang,'清除筛选','Clear filters')}</button></div>'''
    library=f'''<section class="archive" id="library"><div class="section-head"><div><div class="eyebrow">01 / {t(lang,"研究目录","REPORT INDEX")}</div><h2>{t(lang,"研究报告","Browse the studies")}</h2></div></div>{ctrl}<div class="grid">{''.join(cards)}</div>{empty}</section>'''
    resources=f'''<section id="resources" class="resources"><div class="eyebrow">02 / {t(lang,'公开资料','OPEN RESEARCH')}</div><h2>{t(lang,"数据与模型","Behind the findings")}</h2><div class="resource-grid">{resource_box(lang)}</div></section></main>'''
    return page(lang,path,title,desc,hero+stats+library+resources)
def spotlight(lang):
    f=ROOT/'reports/industrial-humanoid-robots/data/chart_ifr_installations.csv'
    with f.open(encoding='utf-8-sig') as infile:
        rows={x['metric']:x for x in csv.DictReader(infile)}
    metrics=[rows['全球新增工业机器人'],rows['中国境内新增工业机器人']]
    glob=float(metrics[0]['value_10000_units'])
    bars=[]
    for label,rec in zip((t(lang,'全球','Worldwide'),t(lang,'中国','China')),metrics):
        v=float(rec['value_10000_units']); display=f'{v:.1f} 万台' if lang=='zh' else f'{v*10000:,.0f}'
        bars.append(f'<div class="barline"><span>{label}</span><span class="axis" aria-hidden="true"><i style="width:{100*v/glob:.3f}%"></i></span><strong>{display}</strong></div>')
    return f'''<section class="spotlight" aria-labelledby="spot-title"><div><div class="eyebrow">{t(lang,"数据选读","DATA IN FOCUS")}</div><h2 id="spot-title">{t(lang,"工厂自动化的需求基础","The installed demand for factory automation")}</h2><p>{t(lang,"2025 年，中国约占全球新增工业机器人安装量的 59%。这个份额描述的是全部工业机器人，并非人形机器人销量。","In 2025, China accounted for approximately 59% of new industrial robot installations worldwide. The totals cover all industrial robots, not humanoid robot sales.")}</p><a href="{relroot(doc(lang))+doc(lang,'industrial-humanoid-robots')}">{t(lang,"阅读工厂验证与交付分析","Read the factory deployment study")} →</a></div><figure><figcaption>{t(lang,"新增工业机器人安装量 · 2025 年","New industrial robot installations · 2025")}</figcaption>{''.join(bars)}<p class="chart-source">{t(lang,"资料来源：","Source: ")}<a href="{e(metrics[0]['source_url'])}">IFR, World Robotics 2026</a>{t(lang,"，工业机器人摘要，第 4–5 页。中国计入全球总数。","; Industrial Robots executive summary, pp. 4–5. China is included in the world total.")}</p></figure></section>'''
def scoped_link(slug,lang,url):
    url=unescape(url)
    if url.startswith('#'): return url
    p=urlsplit(url)
    if p.scheme:
        if p.scheme not in ('https','http','mailto'): raise ValueError(f'Unexpected scheme: {url}')
        return url
    if p.netloc or url.startswith('/'): raise ValueError('Unexpected absolute path: '+url)
    if p.path in ('README.md','README.en.md'):
        target='en' if '.en.' in p.path else 'zh'; return relroot(doc(lang,slug))+doc(target,slug)+('#'+p.fragment if p.fragment else '')
    rp=Path('reports')/slug/unquote(p.path)
    return public_file(rp) + ('?'+p.query if p.query else '') + ('#'+p.fragment if p.fragment else '')
def report(r,lang):
    i=idx(lang); root=relroot(doc(lang,r['slug'])); slug=r['slug']
    mdpath=ROOT/'reports'/slug/t(lang,'README.md','README.en.md')
    md=mdpath.read_text(encoding='utf-8-sig')
    converted=subprocess.run(['pandoc','--from=gfm','--to=html5','--wrap=none'],input=md,encoding='utf-8',capture_output=True,check=True).stdout
    if re.search(r'<(?:script|iframe|object|embed|style)\b|\son\w+=',converted,re.I): raise ValueError(f'Active content in {mdpath}')
    # Use original h2/h3 and individual source anchors. Header/byline/resource links are presented in the reading header.
    start=re.search(r'(?:<p>(?:<a name="(?:user-content-)?section-\d+"></a>)+</p>\s*)*<h2\b',converted)
    if not start: raise ValueError(f'No report sections: {mdpath}')
    pre=converted[:start.start()]; body=converted[start.start():]
    extras=[(unescape(label),scoped_link(slug,lang,url)) for url,label in re.findall(r'<a href="([^"]+)">([^<]+)</a>',pre) if not url.startswith(('README.md','README.en.md'))]
    body=re.sub(r'<a name="([^"]+)"></a>',r'<a id="\1"></a>',body)
    body=re.sub(r'<p>((?:<a id="[^"]+"></a>\s*)+)</p>',r'<p class="anchors">\1</p>',body)
    body=re.sub(r'href="([^"]+)"',lambda m:'href="'+e(scoped_link(slug,lang,m.group(1)))+'"',body)
    def image(match):
        tag=match.group(0); src=re.search(r'src="([^"]+)"',tag)
        if not src: raise ValueError(tag)
        given=src.group(1); p=Path(given)
        if p.parent.as_posix()!='assets' or p.suffix.lower()!='.svg': raise ValueError(given)
        local=root+'assets/'+slug+'/'+p.name
        srcfile=ROOT/'reports'/slug/p
        if not srcfile.is_file(): raise FileNotFoundError(srcfile)
        shutil.copyfile(srcfile,OUT/'assets'/slug/p.name)
        tag=tag.replace(src.group(0),'src="'+e(local)+'" loading="lazy"')
        return f'<a class="chart-link" href="{e(local)}" title="{t(lang,"打开原图","Open full-size chart")}">{tag}</a>'
    body=re.sub(r'<img\b[^>]+>',image,body)
    body=body.replace('<table>','<div class="table-wrap" role="region" tabindex="0" aria-label="'+t(lang,'数据表，可横向滚动','Data table; scroll horizontally if needed')+'"><table>').replace('</table>','</table></div>').replace('<th>','<th scope="col">')
    body=re.sub(r'<p>(?=(?:资料来源：|资料来源:|Sources?:))','<p class="source">',body)
    body=re.sub(r'<p>(?=<strong>(?:图表|Exhibit)\s*\d)','<p class="exhibit">',body)
    heads=re.findall(r'<h2 id="([^"]+)">(.+?)</h2>',body)
    credit_headers=[anchor for anchor,label in heads if re.search(r'图片来源|image credit|photo credit',label,re.I)]
    if len(credit_headers)!=1:raise ValueError(f'Expected one photo attribution section in {mdpath}, got {credit_headers}')
    body=body.replace(f'<h2 id="{credit_headers[0]}">',f'<a id="photo-credit"></a><h2 id="{credit_headers[0]}">',1)
    if len(heads)!=len(re.findall('^## ',md,re.M)): raise ValueError('Missing sections in '+str(mdpath))
    sections=''.join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor,label in heads); toc=f'<ul class="toc-list">{sections}</ul>'
    title=r['_titles'][i]; sector=INDUSTRIES[r['industry']][i]; alt=t(lang,'en','zh')
    pdf=public_file(Path('output')/(slug+'-report-'+lang+'.pdf')); xls=public_file(Path('output')/r['excel']); log=public_file(source_log(slug))
    actions=button(pdf,t(lang,'下载中文 PDF','Download English PDF'),True)+button(xls,t(lang,'Excel 工作簿','Excel workbook'))+button('#reader-resources',t(lang,'数据与出处 ↓','Data & sources ↓'))
    base=[(t(lang,'图片来源与许可','Photo source and license'),public_file(Path('reports')/slug/'PHOTO-CREDIT.md')),(t(lang,'图片元数据','Photo provenance'),public_file(Path('reports')/slug/'assets/cover-photo-license.json')),(t(lang,'全部数据文件','All data files'),REPO+'/tree/main/reports/'+slug+'/data'),(t(lang,'来源日志 CSV','Source log CSV'),log),(t(lang,'可编辑正文','Editable Markdown'),public_file(mdpath)),(t(lang,'另一语言 PDF','Chinese PDF'),public_file(Path('output')/(slug+'-report-'+alt+'.pdf')))]
    seen={pdf,xls,base[-1][1]}
    links=[]
    for label,url in base+extras:
        if url in seen and (label,url) not in base: continue
        seen.add(url);links.append(f'<a href="{e(url)}">{e(label)} ↗</a>')
    payload=f'''<main class="wrap" id="main" style="--accent:{r['_theme']['accent']}"><nav class="bread" aria-label="{t(lang,'导航路径','Breadcrumb')}"><a href="{root}{doc(lang)}#library">{t(lang,'研究目录','Library')}</a><span aria-hidden="true">/</span><span>{sector}</span></nav><header class="article-intro"><div class="article-hero"><div><div class="eyebrow">{sector} / {t(lang,'研究报告','RESEARCH REPORT')}</div><h1>{e(title)}</h1><div class="article-meta"><strong>{t(lang,'邵观奇','Guanqi Shao')}</strong><span aria-hidden="true">·</span><span>{t(lang,'数据截至 ','Data as of ')}<time datetime="{r['date']}">{date_label(r['date'],lang)}</time></span></div><p class="keywords">{e(r['_keywords'][i])}</p></div><figure class="cover-figure">{photo(r,lang,root)}{credit(r,lang,root)}</figure></div><div class="actions">{actions}</div></header><div class="doc-layout"><aside class="contents" aria-label="{t(lang,'报告目录','Report contents')}"><h2>{t(lang,'本篇目录','In this report')}</h2>{toc}</aside><div><details class="mobile-toc"><summary>{t(lang,'展开本篇目录','Show report contents')}</summary>{toc}</details><article class="prose" aria-label="{e(title)}">{body}</article><section class="reading-res" id="reader-resources"><h2>{t(lang,'数据与出处','Data and sources')}</h2><div class="resource-links">{''.join(links)}</div></section><div class="end-links"><a href="{root}{doc(lang)}#library">← {t(lang,'返回报告目录','Return to report index')}</a></div></div></div></main>'''
    return page(lang,doc(lang,slug),title,r['desc'][i],payload,slug)
def social(r=None):
    slug = r['slug'] if r else 'library'
    title = r['short'][1] if r else 'Industry research library'
    color = r['_theme']['accent'] if r else '#193d35'
    industry=INDUSTRIES[r['industry']][1] if r else 'Semiconductors & embodied AI'
    # Use report-independent graphic marks and type only. No external licensed photos in OG images.
    lines=[]; rest=""
    for word in title.split():
        proposed=(rest+" "+word).strip()
        if len(proposed)>34 and rest:lines.append(rest);rest=word
        else:rest=proposed
    if rest:lines.append(rest)
    text_nodes=''.join(f'<text x="75" y="{198+i*69}" font-family="DejaVu Serif,serif" font-size="51" fill="#fcfbf7">{e(line)}</text>' for i,line in enumerate(lines))
    code=f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#182520"/><rect x="0" width="12" height="630" fill="{color}"/><rect x="936" y="102" width="194" height="428" fill="{color}" opacity=".35"/><path d="M940 430L1040 205 1100 310M955 462h164M960 478h112" stroke="#fcfbf7" stroke-width="3" fill="none" opacity=".85"/><circle cx="1040" cy="205" r="8" fill="#eac787"/><text x="75" y="69" fill="#bcd0c6" font-size="25" font-family="DejaVu Sans,sans-serif">GUANQI RESEARCH   /   INDUSTRY RESEARCH</text><rect x="75" y="95" width="820" height="2" fill="#bcd0c6" opacity=".7"/>{text_nodes}<text x="75" y="467" fill="#bcd0c6" font-size="27" font-family="DejaVu Sans,sans-serif">{e(industry)}</text><rect x="75" y="526" width="1050" height="2" fill="#bcd0c6" opacity=".6"/><text x="75" y="578" fill="#fcfbf7" font-size="23" font-family="DejaVu Sans,sans-serif">GUANQI SHAO    •    REPORTS / DATA / MODELS</text></svg>"""
    dest=OUT/'assets/social'/(slug+'.png')
    with tempfile.TemporaryDirectory() as stage:
        f=Path(stage)/'card.svg';f.write_text(code,encoding='utf-8')
        subprocess.run(['inkscape',str(f),'--export-type=png','--export-filename='+str(dest)],capture_output=True,check=True)
def build():
    OUT.mkdir(exist_ok=True);(OUT/'assets/social').mkdir(parents=True,exist_ok=True)
    for f in ('site.css','filter.js','mark.svg'): shutil.copyfile(SRC/f,OUT/'assets'/f)
    for r in CAT:
        srcdir=ROOT/'reports'/r['slug']; dest=OUT/'assets'/r['slug'];dest.mkdir(exist_ok=True)
        r['_theme']=json.loads((srcdir/'theme.json').read_text(encoding='utf-8'))
        r['_titles']=[];r['_keywords']=[]
        with (ROOT/source_log(r['slug'])).open(encoding='utf-8-sig') as evidence:
            r['_organizations']=' '.join(sorted({str(rec.get('organization_or_company') or rec.get('organization') or rec.get('发行者') or '') for rec in csv.DictReader(evidence)}))
        for lang in LANGS:
            md=(srcdir/t(lang,'README.md','README.en.md')).read_text(encoding='utf-8-sig')
            r['_titles'].append(re.search(r'^# (.+)$',md,re.M).group(1))
            r['_keywords'].append(re.search(r'^(?:关键词[:：]|Keywords:).+$',md,re.M).group(0))
        cred=json.loads((srcdir/'assets/cover-photo-license.json').read_text(encoding='utf-8-sig'))
        source=srcdir/'assets/cover-photo.jpg'
        assert hashlib.sha256(source.read_bytes()).hexdigest()==cred['cropped_sha256'],r['slug']
        r['_credit']=cred
        shutil.copyfile(source,dest/'cover-photo.jpg')
        # Retain existing public asset URLs for old bookmarked images, when present.
        if (srcdir/'assets/cover.svg').is_file():shutil.copyfile(srcdir/'assets/cover.svg',dest/'cover.svg')
    for r in CAT:
        for lang in LANGS: write(doc(lang,r['slug'])+'index.html',report(r,lang))
    for lang in LANGS:
        html=home(lang)
        html=html.replace('<section id="resources"',spotlight(lang)+'<section id="resources"',1)
        write(doc(lang)+'index.html',html)
    urls=[CANON+doc(lang,slug) for slug in [None]+[r['slug'] for r in CAT] for lang in LANGS]
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{e(u)}</loc></url>\n' for u in urls)+'</urlset>\n')
    write('robots.txt','User-agent: *\nAllow: /\n\nSitemap: '+CANON+'sitemap.xml\n');write('.nojekyll','')
    for r in [None]+CAT: social(r)
    print(f'{len(urls)} public reading pages built into docs/.')
if __name__=='__main__': build()
