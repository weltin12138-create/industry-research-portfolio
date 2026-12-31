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
sys.path.insert(0,str(SRC))
from site_url import site_url
CANON = site_url()
from metrics_ui import row as metric_row
import portfolio_editorial as editorial
import discovery
import geo_content
import topic_content
GUIDES=editorial.guides(SRC)
CAT = json.loads((SRC/'catalog.json').read_text(encoding='utf-8'))
FEATURED_ALBUM_SLUGS = (
    'byd-new-energy-vehicles',
    'tsmc-foundry-economics',
    'ai-smart-glasses',
    'warehouse-mobile-robots',
    'microsoft-cloud-ai',
    'meituan-local-commerce',
    'china-ai-chips',
    'popmart',
    'luckin-singapore',
    'robot-vacuum-globalization',
)
INDUSTRIES = {'semi':('半导体','Semiconductors'), 'embodied':('具身智能','Embodied AI'), 'consumer':('消费电子','Consumer electronics'), 'company':('公司研究','Company Research'), 'medtech':('医疗科技','Medical technology'), 'energy':('能源基础设施','Energy infrastructure'), 'infra':('公共基础设施','Public infrastructure')}
LANGS = ('zh', 'en')
SKIP = {'zh':'跳至正文','en':'Skip to content'}
def e(x): return escape(str(x), quote=True)
def t(lang, zh, en): return zh if lang=='zh' else en
def ch(lang): return 'zh-CN' if lang=='zh' else 'en'
def idx(lang): return 0 if lang=='zh' else 1
def doc(lang,slug=None): return ('en/' if lang=='en' else '')+(f'reports/{slug}/' if slug else '')
def catalog_path(lang): return doc(lang)+'data/'
def credits_path(lang): return doc(lang)+'photo-credits/'
def privacy_path(lang): return doc(lang)+'privacy/'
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
def cutoff_month(iso, lang):
    # A month-level display label does not change the report's exact evidence cutoff.
    year, month = iso[:7].split('-')
    names = ('January','February','March','April','May','June','July','August','September','October','November','December')
    return f'{year} 年 {int(month)} 月' if lang == 'zh' else f'{names[int(month)-1]} {year}'
def icon(name):
    if name=='search': return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg>'
    return '<span aria-hidden="true">↗</span>'
def button(url, label, primary=False): return f'<a class="button{" primary" if primary else ""}" href="{e(url)}">{e(label)}</a>'
def theme_control(lang):
    sys_lbl=t(lang,'跟随系统','Follow system')
    sys_short=t(lang,'自动','Auto')
    light_lbl=t(lang,'浅色','Light')
    dark_lbl=t(lang,'深色','Dark')
    group_lbl=t(lang,'外观主题','Appearance')
    return f"""<div class="theme-switcher" data-theme-control data-mode="system" role="radiogroup" aria-label="{group_lbl}" hidden><button type="button" class="theme-option" role="radio" aria-checked="true" data-theme-option="system" tabindex="0" title="{sys_lbl}" aria-label="{sys_lbl}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M12 17v3m-4.5 0h9"/></svg><span class="theme-option-label">{sys_short}</span></button><button type="button" class="theme-option" role="radio" aria-checked="false" data-theme-option="light" tabindex="-1" title="{light_lbl}" aria-label="{light_lbl}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2m0 15v2M2.5 12h2m15 0h2M5.3 5.3l1.4 1.4m10.6 10.6 1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4"/></svg><span class="theme-option-label">{light_lbl}</span></button><button type="button" class="theme-option" role="radio" aria-checked="false" data-theme-option="dark" tabindex="-1" title="{dark_lbl}" aria-label="{dark_lbl}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.2 15.8A8.8 8.8 0 0 1 8.2 3.8 8.9 8.9 0 1 0 20.2 15.8Z"/></svg><span class="theme-option-label">{dark_lbl}</span></button></div>"""
def header(lang,root,alt):
    home=root+doc(lang);i=idx(lang)
    chevron='<svg class="nav-chevron" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m3.5 6 4.5 4 4.5-4"/></svg>'
    groups=[]
    for sector,name in INDUSTRIES.items():
        items=''.join(f'<a class="nav-item" href="{root+doc(lang,r["slug"])}">{e(r["short"][i])}</a>' for r in CAT if r['industry']==sector)
        if items:groups.append(f'<div class="nav-cluster"><strong>{e(name[i])}</strong>{items}</div>')
    topic_items=''.join(f'<a class="nav-item" href="{root+topic_content.route(lang,key)}">{e(topic["short"][i])}</a>' for key,topic in topic_content.TOPICS.items())
    groups.insert(0,f'<div class="nav-cluster"><strong>{t(lang,"专题研究","Research themes")}</strong>{topic_items}</div>')
    research_menu=''.join(groups)
    data_items=[(home+'#data',t(lang,'数据选读','Data explorer'),t(lang,'切换市场、性能与成本情景','Explore market data, performance and cost scenarios')),(root+catalog_path(lang),t(lang,'数据目录','Data catalogue'),t(lang,'公开底表与来源','Public datasets and source registers')),(REPO+'/blob/main/models/README.md',t(lang,'复算模型','Models'),t(lang,'公式与情景工作簿','Formulas and scenario workbooks')),(home+'#resources',t(lang,'研究工具包','Research resources'),t(lang,'研究模板和方法','Research templates and methods'))]
    data=''.join(f'<a class="nav-item nav-data" href="{e(url)}"><span>{e(label)}<small>{e(desc)}</small></span></a>' for url,label,desc in data_items)
    return f"""<a class="skip" href="#main">{SKIP[lang]}</a>
<header class="site-header" id="top"><div class="wrap header-inner"><a class="brand" href="{home}" aria-label="{t(lang,'Weltin Research 首页','Weltin Research home')}"><img class="sig" src="{root}assets/mark.svg" width="40" height="40" alt="">Weltin Research</a><nav class="header-links" aria-label="{t(lang,'主导航','Primary')}">
<div class="nav-desktop">
<details class="nav-group" data-nav><summary>{t(lang,'研究报告','Research')} {chevron}</summary><div class="nav-panel nav-research">{research_menu}<a class="nav-all" href="{home}#library">{t(lang,'浏览全部研究报告','View all research')}</a></div></details>
<details class="nav-group" data-nav><summary>{t(lang,'数据与模型','Data & models')} {chevron}</summary><div class="nav-panel nav-resources">{data}</div></details>
<a class="nav-github" href="{REPO}">GitHub</a></div>
<details class="nav-group nav-mobile" data-nav><summary>{t(lang,'菜单','Menu')} {chevron}</summary><div class="nav-panel nav-mobile-panel"><a class="nav-all" href="{home}#library">{t(lang,'浏览全部研究报告','View all research')}</a>{research_menu}<div class="nav-mobile-data">{data}<a class="nav-item" href="{REPO}">GitHub</a></div></div></details>
{theme_control(lang)}<a class="lang-link" href="{alt}" lang="{t(lang,'en','zh-CN')}" hreflang="{t(lang,'en','zh-CN')}">{t(lang,'English','中文')}</a></nav></div></header>"""
def footer(lang,root):
    home=root+doc(lang)
    return f"""<footer class="site-footer"><div class="wrap footer-inner"><nav class="footer-items" aria-label="{t(lang,'页脚','Footer')}"><a href="{home}#about">{t(lang,'作者与联系','Author & contact')}</a><a href="{root+catalog_path(lang)}">{t(lang,'数据目录','Data catalogue')}</a><a href="{root+credits_path(lang)}">{t(lang,'图片来源与授权','Photo credits & licenses')}</a><a href="{REPO}">GitHub</a><a href="{root+privacy_path(lang)}">{t(lang,'隐私','Privacy')}</a><a href="#top">{t(lang,'回到顶部','Back to top')}</a></nav></div></footer>"""
ASSET_V = '20261228-cand3'
def is_external_github(url):
    host = (urlsplit(unescape(url)).hostname or '').lower()
    return host == 'github.com' or host.endswith('.github.com') or host == 'raw.githubusercontent.com'
def apply_github_targets(html):
    def patch(m):
        tag = m.group(0)
        href = re.search(r'\bhref="([^"]+)"', tag, re.I)
        if not href or not is_external_github(href.group(1)):
            return tag
        if not re.search(r'\btarget\s*=', tag, re.I):
            tag = tag[:-1] + ' target="_blank">'
        rel = re.search(r'\brel="([^"]*)"', tag, re.I)
        if rel:
            tokens = rel.group(1).split()
            for req in ('noopener', 'noreferrer'):
                if req not in tokens:
                    tokens.append(req)
            tag = tag[:rel.start()] + f'rel="{" ".join(tokens)}"' + tag[rel.end():]
        else:
            tag = tag[:-1] + ' rel="noopener noreferrer">'
        return tag
    return re.sub(r'<a\b[^>]*>', patch, html)
def page(lang,path,title,desc,body,slug=None,credits=False,datasets=False,privacy=False,dataset_detail=False,topic_slug=None):
    def route_for(la):
        return topic_content.route(la,topic_slug) if topic_slug else geo_content.dataset_path(la) if dataset_detail else privacy_path(la) if privacy else catalog_path(la) if datasets else credits_path(la) if credits else doc(la,slug)
    root=relroot(path); alt_lang=t(lang,'en','zh'); alt=root+route_for(alt_lang); target=CANON+path
    image=CANON+'assets/social/'+(slug or 'library')+'.png'
    structured={'@context':'https://schema.org','@type':'Article' if slug else 'WebPage' if privacy or dataset_detail or topic_slug else 'CollectionPage','name':title,'description':desc,'inLanguage':ch(lang),'url':target,'image':image,'isPartOf':{'@type':'WebSite','name':'Weltin Research','url':CANON}}
    structured['author']=discovery.author(CANON,lang)
    if slug:
        record=next(r for r in CAT if r['slug']==slug)
        structured.update({'@id':target+'#article','headline':title,'mainEntityOfPage':target,
                           'articleSection':INDUSTRIES[record['industry']][idx(lang)]})
        if discovery.modified(record): structured['dateModified']=record['updated_on']
    if datasets or dataset_detail:
        dc=discovery.dataset_catalog(lang,CANON,ROOT,REPO,editorial.STD)
        structured['mainEntity']=next(r for r in dc['dataset'] if r['@id']==CANON+'data/#dataset-'+geo_content.DATASET_KEY) if dataset_detail else dc
    alternates=''.join(f'<link rel="alternate" hreflang="{code}" href="{CANON}{route_for(la)}">' for la,code in [('zh','zh-CN'),('en','en'),('zh','x-default')])
    source_meta=(discovery.GSC_META+discovery.BING_META+discovery.BAIDU_META) if target==discovery.VERIFIED_HOME else ''
    if slug:
        md=ROOT/'reports'/slug/t(lang,'README.md','README.en.md')
        source_meta=f'<meta name="research-source-sha256" content="{hashlib.sha256(md.read_bytes().replace(bytes((13,10)),bytes((10,)))).hexdigest()}">'
    js = f'<script defer src="{root}assets/nav.js"></script>'
    if not credits and not privacy and not dataset_detail and not topic_slug: js+=f'<link rel="stylesheet" href="{root}assets/engagement.css?v=metrics4-polish"><script defer src="{root}assets/engagement-config.js?v=metrics4-polish"></script><script defer src="{root}assets/engagement.js?v=metrics4-polish"></script>'
    if slug:
        source_meta+=f'<meta name="research-slug" content="{e(slug)}"><meta name="citation_title" content="{e(title)}"><meta name="citation_author" content="Weltin Shao"><meta name="citation_fulltext_html_url" content="{e(target)}">'
        js+=f'<script defer src="{root}assets/citation.js?v=1"></script>'
    if datasets: js+=f'<script defer src="{root}assets/dataset-directory.js"></script>'
    if not slug and not credits and not datasets and not privacy and not dataset_detail and not topic_slug: js+=f'<link rel="stylesheet" href="{root}assets/home-drawer.css?v={ASSET_V}"><script defer src="{root}assets/home-drawer.js"></script><script defer src="{root}assets/filter.js?v={ASSET_V}"></script><link rel="stylesheet" href="{root}assets/research-motion.css?v={ASSET_V}"><script type="module" src="{root}assets/research-motion.js?v={ASSET_V}"></script><script defer src="{root}assets/data.js"></script>'
    out=f'''<!doctype html>
<html lang="{ch(lang)}"><head><meta charset="utf-8"><meta name="author" content="Weltin Shao"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><script src="{root}assets/theme.js?v={ASSET_V}"></script>{source_meta}<title>{e(title)} | Weltin Research</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{target}">{alternates}<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml"><meta property="og:type" content="{"article" if slug else "website"}"><meta property="og:site_name" content="Weltin Research"><meta property="og:locale" content="{t(lang,"zh_CN","en_US")}"><meta property="og:title" content="{e(title)} | Weltin Research"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{target}"><meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)} | Weltin Research"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{image}"><link rel="stylesheet" href="{root}assets/site.css?v={ASSET_V}"><link rel="stylesheet" href="{root}assets/theme.css?v={ASSET_V}"><script type="application/ld+json">{json.dumps(structured,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script>{js}<link rel="stylesheet" href="{root}assets/portfolio.css?v={ASSET_V}-cite1{("-summary2" if slug else "")}"></head><body>{header(lang,root,alt)}{body}{footer(lang,root)}</body></html>'''
    return apply_github_targets(out)
def privacy_page(lang):
    path=privacy_path(lang);root=relroot(path)
    title=t(lang,'隐私','Privacy')
    desc=t(lang,'阅读与喜欢统计如何运作。','How reading and like statistics work.')
    copy=t(lang,'本站记录统计启用后的主动阅读、PDF 下载点击和喜欢，重复阅读可以累计。浏览器内保存随机标识，以便记住喜欢状态，无需登录。','The site counts intentional reads, PDF download clicks and likes since statistics began. Repeat reads can count again. A random identifier stored in your browser remembers likes; no sign-in is required.')
    choices=t(lang,'计数服务由 Cloudflare 提供，服务商处理请求所需的网络信息。统计应用保存随机标识的摘要与统计记录，不保存姓名、邮箱或原始 IP。开启浏览器的 GPC 或 DNT 隐私设置，或禁用本地存储时，只显示统计，不记录互动。','Cloudflare provides the counting service and processes network information necessary for requests. The application stores a digest of the random identifier and statistics records, not names, email addresses or raw IP addresses. With GPC or DNT enabled, or local storage disabled, statistics are read-only.')
    body=f'''<main tabindex="-1" class="wrap rights-main" id="main"><nav class="bread" aria-label="{t(lang,'导航路径','Breadcrumb')}"><a href="{root+doc(lang)}">{t(lang,'首页','Home')}</a><span aria-hidden="true">/</span><span>{title}</span></nav><div class="rights-head"><h1>{title}</h1><p>{copy}</p><p>{choices}</p></div></main>'''
    return page(lang,path,title,desc,body,privacy=True)

def resource_box(lang):
    root=relroot(doc(lang)); dataurl=root+catalog_path(lang)
    cards=[('datasets/README.md','数据目录','Datasets','按报告查找可下载的 CSV 与来源日志。','Find downloadable CSV tables and source registers by report.'),
           ('models/README.md','复算模型','Models','查看公式、情景假设和工作簿的使用范围。','Find the workbooks behind the calculations and their assumptions.'),
           ('templates/research-toolkit.md','研究工具包','Research toolkit','复用从资料记录到结果复核的研究流程。','Reuse the workflow for recording evidence and checking calculations.')]
    return ''.join(f'<div class="resource-box"><a href="{dataurl if f.startswith('datasets/') else REPO+'/blob/main/'+f}">{e(t(lang,z,n))}</a><p>{e(t(lang,zc,nc))}</p></div>' for f,z,n,zc,nc in cards)
def photo(r,lang,root,lazy=False):
    cred=r['_credit'];w,h=cred['cropped_dimensions']; loading=' loading="lazy"' if lazy else ''
    return f'<img src="{root}assets/{r["slug"]}/cover-photo.jpg" width="{w}" height="{h}" alt="{e(cred["context_"+lang])}"{loading}>'
def uncropped(c):
    return 'no crop' in str(c.get('changes','')).lower()
def credit(r,lang,root,compact=False,thumbnail=False):
    c=r['_credit']; work=f'<a href="{e(c["source_url"])}">{e(c["title"])}</a>'
    creator=e(c['creator'])
    if c.get('creator_url'):creator=f'<a href="{e(c["creator_url"])}">{creator}</a>'
    lic=f'<a href="{e(c["license_url"])}">{e(c.get("license_display_"+lang) or c["license"])}</a>'
    note=t(lang,'仅等比缩放；原图未裁切。','Proportionally resized; uncropped.') if uncropped(c) else t(lang,'经等比裁切、缩放；原图色彩保留。','Proportionally cropped and resized; original colors retained.')
    if (r['industry']=='company' or r.get('exact_photo_changes')) and c.get('changes_'+lang):note=e(c['changes_'+lang])
    label=t(lang,'封面照片 · ','Cover photo · ')
    if thumbnail:
        return f'<p class="photo-credit">{label}{creator} · {lic} · {(t(lang,"仅等比缩放","Resized; uncropped") if uncropped(c) else t(lang,"裁切与缩放","Cropped/resized"))} · <a href="{root}{doc(lang,r["slug"])}#photo-credit">{t(lang,"原作与署名","Work & attribution")}</a></p>'
    return f'<p class="photo-credit">{label}{work} · {creator} · {lic} · {note} {e(c["context_"+lang])} <a href="{root}{doc(lang,r["slug"])}#photo-credit">{t(lang,"完整图片信息","Full image credit")}</a></p>' if compact else f'<figcaption class="photo-credit" id="cover-caption">{work} · {creator} · {lic} · {note} {e(c["context_"+lang])} <a href="#photo-credit">{t(lang,"完整图片信息","Full image credit")}</a></figcaption>'
def source_log(slug):
    for rel in ('source_log.csv','data/source_log.csv'):
        p=Path('reports')/slug/rel
        if (ROOT/p).is_file():return p
    raise FileNotFoundError(f'No source log for {slug}')
def album(lang,root):
    i=idx(lang)
    by_slug={r['slug']:r for r in CAT}
    assert len(set(FEATURED_ALBUM_SLUGS))==len(FEATURED_ALBUM_SLUGS)==10, 'Featured album must list 10 unique slugs'
    missing=[s for s in FEATURED_ALBUM_SLUGS if s not in by_slug]
    assert not missing, f'Unknown featured album slugs: {missing}'
    ordered=[by_slug[slug] for slug in FEATURED_ALBUM_SLUGS]
    hooks=editorial.FEATURED_HOOKS
    cards=[]
    for n,r in enumerate(ordered):
        href=root+doc(lang,r['slug'])
        label=e(r['short'][i])
        sector=e(INDUSTRIES[r['industry']][i])
        cutoff=e(cutoff_month(r['date'],lang))
        brief=e(hooks[r['slug']][i] if r['slug'] in hooks else r['desc'][i])
        cards.append(f"""<div class="album-slide{' is-current' if n==0 else ''}" data-album-slide="{n}" data-album-slug="{e(r['slug'])}" data-sector="{sector}" data-date="{cutoff}" data-brief="{brief}" data-featured="true" role="group" aria-label="{n+1} / {len(ordered)}"><a class="album-photo" href="{href}" title="{label}" aria-label="{e(t(lang,'阅读全文：','Read report: ')+r['short'][i])}">{photo(r,lang,root,n>1)}<span class="album-name">{label}</span></a></div>""")
    dots=''.join(f'<button class="album-dot" data-album-go="{n}" aria-label="{e(t(lang,"切换至：","Show: ")+r["short"][i])}" aria-current="{"true" if n==0 else "false"}"></button>' for n,r in enumerate(ordered))
    first=ordered[0]; fhref=root+doc(lang,first['slug']); flabel=e(first['short'][i]); fsector=e(INDUSTRIES[first['industry']][i]); fdate=e(cutoff_month(first['date'],lang))
    fbadge=t(lang,'精选研究','Featured study')
    fbrief=e(hooks[first['slug']][i] if first['slug'] in hooks else first['desc'][i])
    spotlight_html=f"""<div class="album-spotlight" data-album-spotlight><div class="album-spotlight-copy"><p class="album-spotlight-meta"><span class="album-spotlight-badge">{fbadge}</span><span>{fsector}</span><span>{t(lang,'数据截至 ','Data as of ')}{fdate}</span><span class="album-spotlight-counter">1 / {len(ordered)}</span></p><h2 class="album-spotlight-title"><a href="{fhref}">{flabel}</a></h2><p class="album-spotlight-brief">{fbrief}</p></div><div class="album-spotlight-actions"><a class="album-spotlight-link" href="{fhref}">{t(lang,'阅读全文','Read report')}</a></div></div>"""
    return f"""<section class="album hero-showcase" id="featured" data-album aria-label="{t(lang,'精选研究与封面相册','Featured studies and cover album')}" aria-roledescription="{t(lang,'轮播相册','carousel')}">
      <div class="album-window"><div class="album-track">{''.join(cards)}</div>
      <div class="album-edges" hidden><button class="album-edge album-edge-prev" type="button" data-album-prev aria-label="{t(lang,'上一张','Previous slide')}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m14 4.5-7 7.5 7 7.5"/></svg></button>
      <button class="album-edge album-edge-next" type="button" data-album-next aria-label="{t(lang,'下一张','Next slide')}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m10 4.5 7 7.5-7 7.5"/></svg></button></div></div>
      <div class="album-controls" hidden><div class="album-dots" aria-label="{t(lang,'选择封面','Select a cover')}">{dots}</div>
      <button class="album-control album-play" type="button" data-album-play aria-label="{t(lang,'暂停自动播放','Pause automatic rotation')}" data-pause-label="{t(lang,'暂停自动播放','Pause automatic rotation')}" data-play-label="{t(lang,'播放相册','Play album')}"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path data-pause-icon d="M8 6h3v12H8zm5 0h3v12h-3z"/><path data-play-icon d="m8 5 11 7-11 7Z" hidden/></svg></button></div>
      {spotlight_html}
      <p class="sr-only" data-album-status aria-live="off"></p>
    </section>"""
def photo_credits(lang):
    root=relroot(credits_path(lang));i=idx(lang)
    title=t(lang,'图片来源与授权','Photo credits & licenses')
    pieces=[]
    for r in CAT:
        c=r['_credit'];slug=r['slug']
        creator=e(c['creator'])
        if c.get('creator_url'):creator=f'<a href="{e(c["creator_url"])}">{creator}</a>'
        dl=public_file(Path('reports')/slug/'PHOTO-CREDIT.md')
        prov=public_file(Path('reports')/slug/'assets/cover-photo-license.json')
        source=f'<a href="{e(c["source_url"])}">{e(c["title"])}</a>'
        lic=f'<a href="{e(c["license_url"])}">{e(c.get("license_display_"+lang) or c["license"])}</a>'
        exact_changes = '<dt>'+t(lang,'许可与修改说明','License and changes')+'</dt><dd>'+e(c.get('changes_'+lang,c.get('changes','')) )+'</dd>' if (r['industry']=='company' or r.get('exact_photo_changes')) else ''
        pieces.append(f"""<article class="credit-item" id="{slug}"><h2>{e(r['short'][i])}</h2><dl><dt>{t(lang,'原作','Original work')}</dt><dd>{source}</dd><dt>{t(lang,'作者','Creator')}</dt><dd>{creator}</dd><dt>{t(lang,'许可','License')}</dt><dd>{lic}</dd><dt>{t(lang,'修改','Changes')}</dt><dd>{(e(c['changes_'+lang]) if r.get('exact_photo_changes') else (t(lang,'素材仅等比缩放，未裁切。网页预览按画框显示，相册缩放并调整透明度。','Image proportionally resized without cropping. Website display frames may crop the view; the album applies CSS scaling and opacity.') if uncropped(c) else t(lang,'等比裁切与缩放；原图色彩保留。网页预览按画框显示裁切，相册缩放并调整透明度。','Proportionately cropped and resized; original colors retained. Website previews may crop to fit the display frame; the album also applies CSS scaling and opacity.')))}</dd>{exact_changes}<dt>{t(lang,'图片说明','Context')}</dt><dd>{e(c['context_'+lang])}</dd></dl><p class="resource-links"><a href="{dl}">{t(lang,'完整授权记录','Full attribution record')}</a><a href="{prov}">{t(lang,'来源元数据','Provenance metadata')}</a><a href="{root+doc(lang,slug)}">{t(lang,'阅读全文','Read report')}</a></p></article>""")
    desc=t(lang,'列示各研究封面照片的原作品、作者、许可与编辑范围。','Original work, creators, licenses and changes for each research photograph.')
    body=f"""<main tabindex="-1" class="wrap rights-main" id="main"><nav class="bread" aria-label="{t(lang,'导航路径','Breadcrumb')}"><a href="{root+doc(lang)}">{t(lang,'首页','Home')}</a><span aria-hidden="true">/</span><span>{title}</span></nav><div class="rights-head"><h1>{title}</h1><p>{desc} {t(lang,'照片仅用于主题示意，不作为报告案例或数据的证据。照片各自适用原作者公布的许可条件，不随网站代码许可而变更。','Photos illustrate the topics and are not evidence for the report cases or datasets. Each photograph retains its own license, independently of the website code license.')} {t(lang,'网站装饰素材包含经豆包等 AI 图像工具辅助编辑的图片，仅用于视觉示意。','Site decorative imagery includes images edited with Doubao and other AI-assisted tools, for illustration only.')}</p></div><div class="credit-list">{''.join(pieces)}</div></main>"""
    return page(lang,credits_path(lang),title,desc,body,credits=True)
def home(lang):
    path=doc(lang); root=relroot(path); i=idx(lang); featured=CAT[0]; fslug=featured['slug']; ind=INDUSTRIES[featured['industry']][i]; z=lang=='zh'; dest=root+doc(lang,fslug)
    title=t(lang,'行业研究作品集','Industry research library')
    desc=t(lang,'在线阅读中英文行业研究报告，查阅公开数据与原始来源，下载可复算的研究模型。','Read bilingual industry reports, explore public-source data and disclosures, and download reproducible research models.')
    hero=f"""<main tabindex="-1" id="main" class="wrap home-main"><div class="home-stage"><section class="hero" aria-labelledby="hero-title"><div class="hero-backdrop" data-hero-backdrop aria-hidden="true"></div><div class="hero-copy"><h1 id="hero-title">{t(lang,'行业研究作品集','Industry research library')}</h1></div>{album(lang,root)}</section><div class="hero-intro"><p class="hero-lede">{t(lang,'面向研究行业的学生、分析人员和业务团队：从一个经营问题出发，读懂企业数据，追到原始披露，再用 Excel 检验自己的假设。中英文报告和底表均可免费下载。','For students, analysts and business teams investigating an industry: start with a business question, trace the figures to their sources and test your own assumptions in Excel. Bilingual reports and data are free to download.')}</p><div class="actions">{button('#library',t(lang,'浏览全部研究','Browse all studies'),True)}<a class="hero-secondary" href="{root+catalog_path(lang)}">{t(lang,'探索研究数据','Explore the data')}</a></div></div>"""
    filters=''.join(f'<button type="button" class="chip" data-filter="{key}" aria-pressed="{"true" if key=="all" else "false"}">{e(label)}</button>' for key,label in [('all',t(lang,'全部','All'))]+[(key,val[i]) for key,val in INDUSTRIES.items()] if key=='all' or any(x['industry']==key for x in CAT))
    ctrl=f'''<div class="controls" hidden><div class="tools"><div class="filters" role="group" aria-label="{t(lang,'按行业筛选','Filter by industry')}">{filters}</div><label class="search">{icon('search')}<span class="sr-only">{t(lang,'按行业、公司或方向搜索','Search sector, company or topic')}</span><input id="q" type="search" maxlength="150" placeholder="{t(lang,'搜索行业、公司或研究方向','Search sector, company or topic')}"></label></div><p class="results" id="matches" aria-live="polite"></p></div>'''
    cards=[]
    for r in CAT:
        d=root+doc(lang,r['slug']); theme=r['_theme']['accent']
        db=' '.join([r['search'],r['_organizations'],*r['short'],*r['_titles'],*r['desc'],*r['_keywords']])
        slug=r['slug']; preview_id='preview-'+slug; label=e(r['short'][i]); excerpt=e(r['desc'][i])
        cards.append(f"""<article class="card" style="--accent:{theme}" data-industry="{r['industry']}" data-search="{e(db)}" data-alias="{e(r['search']+' '+r['_organizations'])}">
          <figure class="card-media"><a class="card-image" href="{d}" aria-label="{e(t(lang,'阅读全文：','Read report: ')+r['short'][i])}" aria-describedby="{preview_id}">{photo(r,lang,root,True)}</a><div class="card-peek"><p id="{preview_id}">{excerpt}</p></div></figure>
          <div class="card-meta"><span class="card-sector">{e(INDUSTRIES[r['industry']][i])}</span></div><h3 class="card-title"><a href="{d}" aria-describedby="{preview_id}">{label}</a></h3>
          <p class="card-visible-brief">{excerpt}</p><div class="match-excerpt" hidden></div>{editorial.tags(r,i)}{metric_row(slug,lang)}<div class="card-tail"><a href="{d}" aria-label="{e(t(lang,'阅读全文：','Read report: ')+r['short'][i])}">{t(lang,'阅读全文','Read report')}</a><small>{t(lang,'数据截至 ','Data as of ')}<time datetime="{r['date'][:7]}">{cutoff_month(r['date'],lang)}</time></small></div>
          <details class="card-brief"><summary>{t(lang,'报告简介','Summary')} <span aria-hidden="true">+</span></summary><p>{excerpt}</p></details></article>""")
    empty=f'''<div class="empty" hidden><p>{t(lang,'没有找到匹配的报告。试试其他公司名或清除筛选。','No reports match. Try a different company or clear the filters.')}</p><button type="button" id="reset" class="button">{t(lang,'清除筛选','Clear filters')}</button></div>'''
    pagination=f'<nav class="report-pagination" data-report-pagination hidden aria-label="{t(lang,"研究报告分页","Report pages")}"></nav>'
    directory=''.join(f'<li><a href="{root+doc(lang,r["slug"])}">{e(r["short"][i])}</a></li>' for r in CAT)
    fallback=f'<noscript><style>.archive .grid>.card:nth-child(n+16){{display:none!important}}</style><details class="report-directory"><summary>{t(lang,"完整报告目录","Complete report directory")}</summary><ul>{directory}</ul></details></noscript>'
    library=f'''<section class="archive" id="library"><div class="section-head"><div><h2>{t(lang,"研究报告","Browse the studies")}</h2></div></div>{ctrl}<div class="grid">{''.join(cards)}</div>{empty}{pagination}{fallback}</section>'''
    updates=f'<p class="edition-downloads"><a href="{REPO}/releases/tag/weltin-research-2026-12-monthly">{t(lang,"行业研究月度版下载","Industry research monthly edition")}</a>'
    if any(r['industry']=='company' for r in CAT):
        updates+=f' <span aria-hidden="true">·</span> <a href="{REPO}/releases/tag/company-research-2026-12-25">{t(lang,"公司研究专题版下载","Company Research edition")}</a>'
    updates+=f' <span aria-hidden="true">·</span> <a href="{REPO}/releases">{t(lang,"历史版本","Version history")}</a></p>'
    datalink=f'<p class="catalog-cta">{button(root+catalog_path(lang),t(lang,"打开站内数据目录","Browse the data catalogue"),True)}</p>'
    resources=f'''<section id="resources" class="resources"><h2>{t(lang,"数据与模型","Behind the findings")}</h2><div class="resource-grid">{resource_box(lang)}</div>{datalink}{updates}</section>{editorial.about(lang,REPO)}</main>'''
    return page(lang,path,title,desc,hero+'</div>'+library+resources)
def read_rows(slug,name):
    path=Path('reports')/slug/'data'/name
    with (ROOT/path).open(encoding='utf-8-sig') as f: return list(csv.DictReader(f)),public_file(path)
def spotlight(lang):
    # Selection of actual published observations and explicitly marked author scenarios.
    root=relroot(doc(lang))
    g,data1=read_rows('industrial-humanoid-robots','chart_ifr_installations.csv')
    worldwide,china=int(g[0]['original_units']),int(g[1]['original_units'])
    rest=worldwide-china;share=100*china/worldwide
    dec,data2=read_rows('semiconductor-substitution','technical_decode.csv')
    model,data3=read_rows('humanoid-components-cost','make-buy-scenario.csv')
    feas=[r for r in model if r['scenario'] in ('low-demand','base','high-feasible')]
    assert len(feas)==3 and all(r['make_full_demand_feasible']=='TRUE' for r in feas)
    # Panel links use stable report IDs and published CSVs, without making new datafiles.
    def links(slug,data,source=None,rep_title=None):
        label=t(lang,'阅读对应研究报告','Read the underlying report')
        return f'<div class="insight-links"><a class="insight-report" href="{root+doc(lang,slug)}">{label}</a><a href="{e(data)}">{t(lang,"数据底表 CSV","Source table CSV")}</a>{f"<a href={chr(34)+e(source)+chr(34)}>{t(lang,'原始公开来源','Original source')}</a>" if source else ""}</div>'
    share_chart=f"""<figure class="insight-figure market-figure"><figcaption>{t(lang,'2025年新增工业机器人安装量','New industrial robot installations, 2025')} <small>{t(lang,'单位：台','Unit: robots')}</small></figcaption><div class="market-total"><strong>{worldwide:,}</strong><span>{t(lang,'全球新增安装','Global installations')}</span></div><div class="market-bar" aria-hidden="true"><i style="width:{share:.6f}%"></i><i style="width:{100-share:.6f}%"></i></div><div class="market-legend"><div><span class="legend-swatch series-a"></span><span>{t(lang,'中国','China')}<b>{china:,}</b></span></div><div><span class="legend-swatch series-b"></span><span>{t(lang,'其他市场','Other markets')}<b>{rest:,}</b></span></div></div><p class="insight-note">{t(lang,'来源：国际机器人联合会（IFR），《World Robotics 2026》工业机器人摘要，第4–5页；中国包含在全球总数中。','Source: IFR, World Robotics 2026, Industrial Robots executive summary, pp. 4–5. China is included in the world total.')}</p></figure>"""
    meta1={'key':'market','tab':t(lang,'市场需求','Market demand'),'tag':t(lang,'公开统计 · 2025','Published statistics · 2025'),'heading':t(lang,'工业自动化需求的地域结构','Where industrial automation demand sits'),'number':f'{share:.1f}%','metric':t(lang,'中国占全球新增工业机器人安装量的比例','China’s share of worldwide industrial robot installations'),'copy':t(lang,'中国是全球工业机器人安装的重要市场，为具身智能在既有自动化工位中的验证提供了现实产业背景。统计范围为全部工业机器人。','China is a major installation market, providing an existing automation base for embodied AI pilots. This statistic covers all industrial robots.'),'chart':share_chart,'links':links('industrial-humanoid-robots',data1,g[0]['source_url'])}
    def comparison(groups,maximum,legend1,legend2,caption,units,format_value,note):
        rows=[]
        for label,a,b in groups:
            pair=[]
            for val,clas,name in [(a,'series-a',legend1),(b,'series-b',legend2)]:
                pair.append(f'<div class="measure-row"><span class="sr-only">{e(name)} </span><span class="measure-track"><i class="{clas}" style="width:{100*val/maximum:.6f}%"></i></span><b>{e(format_value(val))}</b></div>')
            rows.append(f'<div class="measure-group"><span class="group-label">{e(label)}</span><div>{"".join(pair)}</div></div>')
        return f"""<figure class="insight-figure compare-figure"><figcaption>{e(caption)}<small>{e(units)}</small></figcaption><div class="compare-legend"><span><i class="legend-swatch series-a"></i>{e(legend1)}</span><span><i class="legend-swatch series-b"></i>{e(legend2)}</span></div><div class="measure-rows">{''.join(rows)}</div><div class="measure-axis" aria-hidden="true"><span></span><div><span>0</span><span>{maximum/2:,.0f}</span><span>{maximum:,.0f}</span></div><span></span></div><p class="insight-note">{e(note)}</p></figure>"""
    groups2=[(t(lang,r['requests_per_dp_rank']+' 个请求',r['requests_per_dp_rank']+' requests'),int(r['ascend950dt_output_toks_sec_device']),int(r['sm100_output_toks_sec_device'])) for r in dec]
    benchmark_src='https://github.com/deepseek-ai/DeepInfer/tree/5393484725695547dbe5e84f28688ea5b11ea762#performance-benchmarks'
    comp2=comparison(groups2,30000,t(lang,'昇腾 950DT','Ascend 950DT'),t(lang,'英伟达 SM100','NVIDIA SM100'),t(lang,'三个并发档位的离线解码吞吐','Offline decoding throughput at three concurrency levels'),t(lang,'单位：每卡每秒输出词元；近似值','Unit: output tokens/s/device; approximate'),lambda v:'≈'+f'{v:,}',t(lang,'来源：DeepSeek DeepInfer（2026-12-12 归档版本）；V4.1-Flash，64设备/组，上下文131,072词元，假定草稿词元接受率75%。请求数按每个并行副本计。','Source: DeepSeek DeepInfer (12 Dec 2026 archived version); V4.1-Flash, 64 devices/group, 131,072 context tokens, 75% assumed draft-token acceptance. Requests are per data-parallel rank.'))
    percent=100*groups2[-1][1]/groups2[-1][2]
    meta2={'key':'compute','tab':t(lang,'同任务性能','Task performance'),'tag':t(lang,'公开基准 · 离线测试','Published benchmark · Offline test'),'heading':t(lang,'并发条件改变了推理吞吐差距','Concurrency changes measured inference throughput'),'number':f'≈{percent:.0f}%','metric':t(lang,'在256请求档位，950DT的每卡吞吐相对SM100的比例','950DT throughput per device relative to SM100 at 256 requests'),'copy':t(lang,'该比例来自同一公开模型配置下的离线测试。选型时应结合实际并发分布、服务延迟、能耗与部署条件判断。','The ratio comes from a published offline test of one model configuration. Deployment decisions also depend on workload concurrency, service latency, energy and operational conditions.'),'chart':comp2,'links':links('semiconductor-substitution',data2,benchmark_src)}
    groups3=[(f"{int(r['annual_demand_good_units']):,}",float(r['make_cost_per_planned_good_cny']),float(r['buy_cost_per_good_cny'])) for r in feas]
    comp3=comparison(groups3,1800,t(lang,'自制','Make'),t(lang,'外购','Buy'),t(lang,'不同年需求下的关节模组单位成本','Joint-module unit cost at different annual demand levels'),t(lang,'单位：人民币元/合格件；左列为年需求（件）','Unit: CNY per accepted unit; rows = annual units'),lambda v:f'{v:,.2f}',t(lang,'作者情景，单位成本保留两位小数；初次合格率92%，最终95%，外购含40元验收费，三档需求均在该情景产能内。','Illustrative scenario, shown to two decimal places; 92% first-pass and 95% final yield, CNY 40 purchase inspection fee. All three demand levels fit the modeled capacity.'))
    base3=groups3[1]
    meta3={'key':'cost','tab':t(lang,'成本情景','Cost scenario'),'tag':t(lang,'作者情景 · 可复算模型','Author scenario · Reproducible model'),'heading':t(lang,'订单规模影响自制与外购的成本','Order volume shapes make-or-buy economics'),'number':f'¥{base3[1]:,.2f}','metric':t(lang,'年需求6,000个合格件时的自制单位成本','Make cost per accepted unit at 6,000 units of annual demand'),'copy':t(lang,'固定设备与工装投入由更多合格件分摊。该情景考察的是假设成本和合格产能，不是企业实际报价或预测。','Higher qualified output spreads fixed equipment and tooling expenses across more units. This model compares assumed cost and capacity, not actual quotes or company forecasts.'),'chart':comp3,'links':links('humanoid-components-cost',data3)}
    meta=[meta1,meta2,meta3]
    # Company studies report observations on distinct bases; never rank unrelated currencies or units.
    company_panels=[
        ('hworld','adr','company-mainland',('中国大陆公司','Mainland China'),('华住中国平均房价','H World China average daily rate'),
         ('华住中国全部在营酒店每售出房夜的平均房价','Average daily room rate for all operating H World China hotels'),
         ('全店房价接近高位，成熟门店每间可售房的收益仍承压，需按同店观察入住率。','Blended room rates held up, while matched-hotel RevPAR remained under pressure; assess occupancy within the same cohort.'),
         ('人民币元 / 已售房夜','RMB per room night sold'), 'RMB'),
        ('luckin-singapore','stores','company-singapore',('新加坡公司','Singapore'),
         ('瑞幸咖啡在新加坡的自营门店','Luckin Coffee self-operated stores in Singapore'),
         ('新加坡当地自营门店数','Self-operated stores in Singapore only'),
         ('当地网点扩张加快，新增门店的经济性仍需以当地订单与成本检验。','The local network expanded faster; store economics need to be evaluated using local sales and costs.'),
         ('家','stores'),'stores'),
        ('shopee','gmv','company-regional',('区域与跨市场公司','Regional & cross-market'),
         ('Shopee 跨市场商品交易总额','Shopee cross-market gross merchandise value'),
         ('Shopee 多市场平台商品交易总额（包括东南亚、台湾及巴西）','Aggregate GMV across Shopee markets, including Southeast Asia, Taiwan and Brazil'),
         ('订单增速高于商品交易额增速，履约成本是单笔经营收益的重要变量。','Order growth outpaced GMV growth, making fulfilment cost central to per-order economics.'),
         ('十亿美元','US$ billion'),'US$ billion'),
    ]
    companies={r['slug'] for r in CAT if r['industry']=='company'}
    i=idx(lang)
    for slug,key,panel,tab,heading,metric,copy,unit,expected_unit in company_panels:
        if slug not in companies:continue
        facts,data=read_rows(slug,'data.csv')
        rows=[v for v in facts if v['key']==key]
        assert rows and all(v['unit']==expected_unit for v in rows),(slug,key)
        rows.sort(key=lambda x:x['period'])
        ids={v['source'] for v in rows}
        with (ROOT/source_log(slug)).open(encoding='utf-8-sig') as handle:
            sources={r['id']:r for r in csv.DictReader(handle)}
        assert ids<=set(sources)
        current=rows[-1]
        table_rows=''.join(f'<tr><th scope="row">{e(r["period"])}</th><td>{e(r["value"])}</td><td><a href="{e(sources[r["source"]]["url"])}">[{e(r["source"])}]</a></td></tr>' for r in rows)
        note=t(lang,'各期为同一指标定义；来源编号与对应研究一致。','All periods use the same metric definition; source numbers match the underlying report.')
        figure=f'<figure class="insight-figure company-insight"><figcaption>{e(heading[i])} <small>{t(lang,"单位：","Unit: ")}{e(unit[i])}</small></figcaption><div class="table-wrap" tabindex="0" role="region" aria-label="{e(heading[i])}"><table><thead><tr><th scope="col">{t(lang,"期间","Period")}</th><th scope="col">{t(lang,"披露值","Reported value")}</th><th scope="col">{t(lang,"来源","Source")}</th></tr></thead><tbody>{table_rows}</tbody></table></div><p class="insight-note">{note}</p></figure>'
        label= t(lang,'事实披露 · ','Reported observation · ')+current['period']
        number=({'RMB':t(lang,'¥','RMB '),'stores':'','US$ billion':'US$'}[expected_unit]+current['value']+('bn' if expected_unit=='US$ billion' else ''))
        meta.append(dict(key=panel,tab=tab[i],tag=label,heading=heading[i],number=number,metric=metric[i],copy=copy[i],chart=figure,links=links(slug,data,sources[current['source']]['url'])))

    tabs=''.join(f'<button data-insight-tab="{r["key"]}" id="tab-{r["key"]}" type="button">{e(r["tab"])}</button>' for r in meta)
    panels=''.join(f"""<article class="insight-panel" data-insight-panel="{r['key']}" id="panel-{r['key']}"><div class="insight-copy"><div class="insight-kicker">{e(r['tag'])}</div><h3>{e(r['heading'])}</h3><div class="insight-number">{e(r['number'])}</div><p class="insight-metric">{e(r['metric'])}</p><p class="insight-copytext">{e(r['copy'])}</p>{r['links']}</div>{r['chart']}</article>""" for r in meta)
    return f"""<section class="insight" id="data" aria-labelledby="insight-title"><div class="insight-intro"><div><h2 id="insight-title">{t(lang,'数据选读','Data explorer')}</h2></div><p>{t(lang,'从实际行业统计到同任务基准与成本情景，选择一个指标查看完整口径和研究出处。','Choose an indicator to explore published industry statistics, company disclosures, task-level benchmarks or a reproducible cost scenario, with context and research sources.')}</p></div><div class="insight-tabs" hidden>{tabs}</div><div class="insight-panels">{panels}</div></section>"""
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
def html_citations(body,md,lang):
    if re.search(r'<a name="(?:user-content-)?ref-\d+"></a>',md):
        return body
    bibliography=re.search(r'^## (?:资料来源|Sources|References)\s*$',md,re.M)
    expected=re.findall(r'^\[(\d+)\]\s',md[bibliography.end():] if bibliography else md,re.M)
    if not expected or len(set(expected))!=len(expected):
        raise ValueError('Numbered bibliography missing or ambiguous')
    heading=re.search(r'<h2\b[^>]*>(?:资料来源|Sources|References)</h2>',body)
    if not heading:
        raise ValueError('Numbered bibliography heading missing')
    before,after=body[:heading.start()],body[heading.start():]
    # Add anchors to the existing bibliography entries; never change their content.
    after,n=re.subn(r'<p>\[(\d+)\](?=\s)',lambda m: '<p id="user-content-ref-'+m[1]+'">['+m[1]+']',after)
    if n!=len(expected): raise ValueError('Numbered bibliography entry count changed')
    # Link only text outside existing hyperlinks, preserving original plain [n] labels.
    parts=re.split(r'(<[^>]+>)',before); in_link=False
    known=set(expected)
    def cite(m):
        if m[1] not in known: raise ValueError('Unresolved citation '+m[0])
        return '<a href="#user-content-ref-'+m[1]+'">'+m[0]+'</a>'
    for i,part in enumerate(parts):
        if part.startswith('<'):
            if re.match(r'<a(?:\s|>)',part):in_link=True
            elif part.lower()=='</a>':in_link=False
        elif not in_link:
            parts[i]=re.sub(r'\[(\d+)\]',cite,part)
    return ''.join(parts)+after
def report(r,lang):
    i=idx(lang); root=relroot(doc(lang,r['slug'])); slug=r['slug']
    mdpath=ROOT/'reports'/slug/t(lang,'README.md','README.en.md')
    md_bytes=mdpath.read_bytes().replace(b'\r\n',b'\n')
    md_sha=hashlib.sha256(md_bytes).hexdigest()
    md=mdpath.read_text(encoding='utf-8-sig')
    pandoc_bin=shutil.which('pandoc')
    if pandoc_bin and os.environ.get('WELTIN_REUSE_VERIFIED_ARTICLES')!='1':
        # Pandoc combines adjacent Markdown source-register lines into one paragraph. Keep reusable
        # source files immutable; separate only genuine numbered bibliography records for rendering.
        rendered_md=re.sub(r'(?m)(?<=\S)\n(?=\[\d+\]\s)', '\n\n', md)
        for photo_url in (r['_credit']['license_url'],r['_credit']['source_url']):
            rendered_md=re.sub(r'(?<![<(])'+re.escape(photo_url)+r'(?=[。，；]|$)',lambda m: '<'+m[0]+'>',rendered_md,flags=re.M)
        reader='gfm-tex_math_dollars' if r.get('literal_dollars') else 'gfm'
        converted=subprocess.run([pandoc_bin,'--from='+reader,'--to=html5','--wrap=none'],input=rendered_md,encoding='utf-8',capture_output=True,check=True).stdout
        if re.search(r'<(?:script|iframe|object|embed|style)\b|\son\w+=',converted,re.I): raise ValueError(f'Active content in {mdpath}')
        # Use original h2/h3 and individual source anchors. Header/byline/resource links are presented in the reading header.
        start=re.search(r'(?:<p>(?:<a name="(?:user-content-)?section-\d+"></a>)+</p>\s*)*<h2\b',converted)
        if not start: raise ValueError(f'No report sections: {mdpath}')
        pre=converted[:start.start()]; body=converted[start.start():]
        extras=[(unescape(label),scoped_link(slug,lang,url)) for url,label in re.findall(r'<a href="([^"]+)">([^<]+)</a>',pre) if not url.startswith(('README.md','README.en.md'))]
        body=html_citations(body,md,lang)
        body=re.sub(r'<a name="([^"]+)"></a>',r'<a id="\1"></a>',body)
        body=re.sub(r'<p>((?:<a id="[^"]+"></a>\s*)+)</p>',r'<p class="anchors">\1</p>',body)
        body=re.sub(r'href="([^"]+)"',lambda m:'href="'+e(scoped_link(slug,lang,m.group(1)))+'"',body)
        def image(match):
            tag=match.group(0); src=re.search(r'src="([^"]+)"',tag)
            if not src: raise ValueError(tag)
            given=src.group(1); p=Path(given)
            if p.parent.as_posix()!='assets' or p.suffix.lower() not in ('.svg','.png'): raise ValueError(given)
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
        if credit_headers[0]!='photo-credit':
            body=body.replace(f'<h2 id="{credit_headers[0]}">',f'<a id="photo-credit"></a><h2 id="{credit_headers[0]}">',1)
    else:
        existing=OUT/doc(lang,slug)/'index.html'
        if not existing.is_file():
            raise FileNotFoundError(f'Pandoc is unavailable and no pre-rendered report exists for {existing}')
        old_html=existing.read_text(encoding='utf-8')
        sha_match=re.search(r'<meta name="research-source-sha256" content="([0-9a-f]{64})">',old_html)
        if not sha_match or sha_match.group(1)!=md_sha:
            raise ValueError(f'SHA-256 mismatch for pre-rendered {existing}; pandoc is required to rebuild changed Markdown')
        art_match=re.search(r'<article class="prose"[^>]*>(.*?)</article>',old_html,re.S)
        if not art_match:
            raise ValueError(f'Missing <article class="prose"> in {existing}')
        body=art_match.group(1)
        sec_match=re.search(r'^## ',md,re.M)
        preamble=md[:sec_match.start()] if sec_match else ''
        extras=[(unescape(label),scoped_link(slug,lang,url)) for label,url in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',preamble) if not url.startswith(('README.md','README.en.md'))]
        for svg_rel in re.findall(r'!\[.+?\]\((assets/[^)]+?\.(?:svg|png))\)',md):
            p=Path(svg_rel)
            if p.parent.as_posix()!='assets' or p.suffix.lower() not in ('.svg','.png'): raise ValueError(svg_rel)
            srcfile=ROOT/'reports'/slug/p
            if not srcfile.is_file(): raise FileNotFoundError(srcfile)
            shutil.copyfile(srcfile,OUT/'assets'/slug/p.name)
        heads=re.findall(r'<h2 id="([^"]+)">(.+?)</h2>',body)
        credit_headers=[anchor for anchor,label in heads if re.search(r'图片来源|image credit|photo credit',label,re.I)]
        if len(credit_headers)!=1:raise ValueError(f'Expected one photo attribution section in {mdpath}, got {credit_headers}')
        if 'id="photo-credit"' not in body:
            body=body.replace(f'<h2 id="{credit_headers[0]}">',f'<a id="photo-credit"></a><h2 id="{credit_headers[0]}">',1)
    if len(heads)!=len(re.findall('^## ',md,re.M)): raise ValueError('Missing sections in '+str(mdpath))
    sections=''.join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor,label in heads); toc=f'<ul class="toc-list">{sections}</ul>'
    title=r['_titles'][i]; sector=INDUSTRIES[r['industry']][i]; alt=t(lang,'en','zh')
    pdf=public_file(Path('output')/(slug+'-report-'+lang+'.pdf')); xls=public_file(Path('output')/r['excel']); log=public_file(source_log(slug))
    actions=button(pdf,t(lang,'下载中文 PDF','Download English PDF'),True)+button(xls,t(lang,'Excel 工作簿','Excel workbook'))+button('#reader-resources',t(lang,'数据与出处','Data & sources'))
    base=[(t(lang,'图片来源与许可','Photo source and license'),public_file(Path('reports')/slug/'PHOTO-CREDIT.md')),(t(lang,'图片元数据','Photo provenance'),public_file(Path('reports')/slug/'assets/cover-photo-license.json')),(t(lang,'全部数据文件','All data files'),REPO+'/tree/main/reports/'+slug+'/data'),(t(lang,'来源日志 CSV','Source log CSV'),log),(t(lang,'可编辑正文','Editable Markdown'),public_file(mdpath)),(t(lang,'另一语言 PDF','Chinese PDF'),public_file(Path('output')/(slug+'-report-'+alt+'.pdf')))]
    seen={pdf,xls,base[-1][1]}
    links=[]
    for label,url in base+extras:
        if url in seen and (label,url) not in base: continue
        seen.add(url);links.append(f'<a href="{e(url)}">{e(label)}</a>')
    guide=editorial.report_guide(r,lang,heads,GUIDES,body)
    cite=discovery.cite_block(lang,title,cutoff_month(r['date'],lang),CANON+doc(lang,slug))
    table_style = ' data-table-style="fine-grid"' if r.get('table_style') == 'fine-grid' else ''
    payload=f'''<main tabindex="-1" class="wrap" id="main" style="--accent:{r['_theme']['accent']}"><nav class="bread" aria-label="{t(lang,'导航路径','Breadcrumb')}"><a href="{root}{doc(lang)}#library">{t(lang,'研究目录','Library')}</a><span aria-hidden="true">/</span><span>{sector}</span></nav><header class="article-intro"><div class="article-hero"><div><h1>{e(title)}</h1><div class="article-meta"><strong>{t(lang,'Weltin Shao','Weltin Shao')}</strong><span>{t(lang,'数据截至 ','Data as of ')}<time datetime="{r['date'][:7]}">{cutoff_month(r['date'],lang)}</time></span></div><p class="keywords">{e(r['_keywords'][i])}</p><a class="cite-jump" href="#cite">{t(lang,'引用本报告','Cite this report')}</a>{metric_row(r['slug'],lang)}</div><figure class="cover-figure">{photo(r,lang,root)}<figcaption class="photo-credit" id="cover-caption"><a href="#photo-credit">{t(lang,"图片署名与授权","Photo attribution & license")}</a></figcaption></figure></div><div class="actions">{actions}</div>{guide}</header><div class="doc-layout"><aside class="contents" aria-label="{t(lang,'报告目录','Report contents')}"><h2>{t(lang,'本篇目录','In this report')}</h2>{toc}</aside><div><details class="mobile-toc"><summary>{t(lang,'展开本篇目录','Show report contents')}</summary>{toc}</details><article class="prose" id="article"{table_style} aria-label="{e(title)}">{body}</article><section class="reading-res" id="reader-resources"><h2>{t(lang,'数据与出处','Data and sources')}</h2><div class="resource-links">{''.join(links)}</div></section>{cite}<div class="end-links"><a href="{root}{doc(lang)}#library">{t(lang,'返回报告目录','Return to report index')}</a></div></div></div></main>'''
    return page(lang,doc(lang,slug),title,r['desc'][i],payload,slug)
def social(r=None):
    slug = r['slug'] if r else 'library'
    title = r['short'][1] if r else 'Industry research library'
    color = r['_theme']['accent'] if r else '#193d35'
    industry=INDUSTRIES[r['industry']][1] if r else 'Cross-industry research'
    # Use report-independent graphic marks and type only. No external licensed photos in OG images.
    lines=[]; rest=""
    for word in title.split():
        proposed=(rest+" "+word).strip()
        if len(proposed)>34 and rest:lines.append(rest);rest=word
        else:rest=proposed
    if rest:lines.append(rest)
    text_nodes=''.join(f'<text x="75" y="{198+i*69}" font-family="DejaVu Serif,serif" font-size="51" fill="#fcfbf7">{e(line)}</text>' for i,line in enumerate(lines))
    code=f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#182520"/><rect x="0" width="12" height="630" fill="{color}"/><rect x="936" y="102" width="194" height="428" fill="{color}" opacity=".35"/><path d="M940 430L1040 205 1100 310M955 462h164M960 478h112" stroke="#fcfbf7" stroke-width="3" fill="none" opacity=".85"/><circle cx="1040" cy="205" r="8" fill="#eac787"/><text x="75" y="69" fill="#bcd0c6" font-size="25" font-family="DejaVu Sans,sans-serif">Weltin Research   /   Industry research</text><rect x="75" y="95" width="820" height="2" fill="#bcd0c6" opacity=".7"/>{text_nodes}<text x="75" y="467" fill="#bcd0c6" font-size="27" font-family="DejaVu Sans,sans-serif">{e(industry)}</text><rect x="75" y="526" width="1050" height="2" fill="#bcd0c6" opacity=".6"/><text x="75" y="578" fill="#fcfbf7" font-size="23" font-family="DejaVu Sans,sans-serif">REPORTS   /   DATA   /   MODELS</text></svg>"""
    dest=OUT/'assets/social'/(slug+'.png')
    with tempfile.TemporaryDirectory() as stage:
        f=Path(stage)/'card.svg';f.write_text(code,encoding='utf-8')
        inkscape=shutil.which('inkscape')
        if inkscape:
            subprocess.run([inkscape,str(f),'--export-type=png','--export-filename='+str(dest)],capture_output=True,check=True)
        else:
            # The existing SVG is report-independent artwork; render it with the local browser
            # when Inkscape is unavailable (e.g. a Windows checkout).
            from playwright.sync_api import sync_playwright
            browser_path=os.environ.get('CHROMIUM_BIN') or shutil.which('google-chrome')
            if not browser_path and os.name=='nt':
                default=Path(os.environ.get('ProgramFiles','C:/Program Files'))/'Google/Chrome/Application/chrome.exe'
                if default.is_file(): browser_path=str(default)
            with sync_playwright() as pw:
                browser=pw.chromium.launch(headless=True,**({'executable_path':browser_path} if browser_path else {}))
                tab=browser.new_page(viewport={'width':1200,'height':630},device_scale_factor=1)
                tab.goto(f.resolve().as_uri())
                tab.screenshot(path=str(dest),clip={'x':0,'y':0,'width':1200,'height':630})
                browser.close()
def build():
    OUT.mkdir(exist_ok=True);(OUT/'assets/social').mkdir(parents=True,exist_ok=True)
    for f in ('home-drawer.css','home-drawer.js','citation.js','portfolio.css','dataset-directory.js','site.css','theme.css','theme.js','engagement.css','engagement-config.js','engagement.js','filter.js','album.js','nav.js','data.js','mark.svg','hero-background.webp','hero-background-dark.webp'): shutil.copyfile(SRC/f,OUT/'assets'/f)
    for r in CAT:
        srcdir=ROOT/'reports'/r['slug']; dest=OUT/'assets'/r['slug'];dest.mkdir(exist_ok=True)
        r['_theme']=json.loads((srcdir/'theme.json').read_text(encoding='utf-8'))
        r['_titles']=[];r['_keywords']=[];r['_searchtexts']=[]
        with (ROOT/source_log(r['slug'])).open(encoding='utf-8-sig') as evidence:
            r['_organizations']=' '.join(sorted({str(rec.get('organization_or_company') or rec.get('organization') or rec.get('发行者') or '') for rec in csv.DictReader(evidence)}))
        for lang in LANGS:
            md=(srcdir/t(lang,'README.md','README.en.md')).read_text(encoding='utf-8-sig')
            r['_titles'].append(re.search(r'^# (.+)$',md,re.M).group(1))
            corpus=re.sub(r'https?://[^\s)>]+',' ',md)
            if r.get('literal_dollars'): corpus=corpus.replace(r'\$', '$')
            r['_searchtexts'].append(' '.join(corpus.split()))
            r['_keywords'].append(re.search(r'^(?:关键词[:：]|Keywords:).+$',md,re.M).group(0))
        cred=json.loads((srcdir/'assets/cover-photo-license.json').read_text(encoding='utf-8-sig'))
        source=srcdir/'assets/cover-photo.jpg'
        assert hashlib.sha256(source.read_bytes()).hexdigest()==cred['cropped_sha256'],r['slug']
        r['_credit']=cred
        shutil.copyfile(source,dest/'cover-photo.jpg')
        # Retain existing public asset URLs for old bookmarked images, when present.
        if (srcdir/'assets/cover.svg').is_file():shutil.copyfile(srcdir/'assets/cover.svg',dest/'cover.svg')
    assert {r['slug'] for r in CAT} == set(GUIDES), 'Every public report must have an evidence-linked reading guide'
    for r in CAT:
        for lang in LANGS: write(doc(lang,r['slug'])+'index.html',report(r,lang))
    write(discovery.CSV_LICENSE_PATH,(ROOT/'datasets'/Path(discovery.CSV_LICENSE_PATH).name).read_text(encoding='utf-8'))
    for lang in LANGS:
        html=home(lang)
        html=html.replace('<section id="resources"',spotlight(lang)+'<section id="resources"',1)
        write(doc(lang)+'index.html',apply_github_targets(html))
        write(credits_path(lang)+'index.html',photo_credits(lang))
        write(privacy_path(lang)+'index.html',privacy_page(lang))
        path=catalog_path(lang);dr=relroot(path); name=t(lang,'数据目录','Data catalogue')
        directory=editorial.data_catalog(lang,dr,ROOT,OUT,CAT,INDUSTRIES,doc,source_log,public_file).replace('<main id="main"','<main tabindex="-1" id="main"')
        write(path+'index.html',page(lang,path,name,t(lang,'可筛选下载的研究底表、来源记录与可复算模型。','Filter and download research data, source registers and formula workbooks.'),directory,datasets=True))
        dataset_path=geo_content.dataset_path(lang)
        title,desc,content=geo_content.dataset_content(lang,ROOT,relroot(dataset_path),CAT,doc,e,discovery.CSV_LICENSE_PATH,discovery.CC_BY_40,discovery.DATA_DESCRIPTIONS[geo_content.DATASET_KEY][idx(lang)])
        write(dataset_path+'index.html',page(lang,dataset_path,title,desc,content,dataset_detail=True))
        for key in topic_content.TOPICS:
            topic_path=topic_content.route(lang,key)
            title,desc,content=topic_content.content(lang,key,relroot(topic_path),CAT,doc,OUT,geo_content.dataset_path)
            write(topic_path+'index.html',page(lang,topic_path,title,desc,content,topic_slug=key))
    write('assets/search-index.json',json.dumps({r['slug']:' '.join(r['_searchtexts']) for r in CAT},ensure_ascii=False,separators=(',',':')))
    urls=[CANON+catalog_path(la) for la in LANGS]+[CANON+doc(lang,slug) for slug in [None]+[r['slug'] for r in CAT] for lang in LANGS]+[CANON+credits_path(lang) for lang in LANGS]+[CANON+privacy_path(lang) for lang in LANGS]
    urls.extend(CANON+geo_content.dataset_path(lang) for lang in LANGS)
    urls.extend(CANON+topic_content.route(lang,key) for lang in LANGS for key in topic_content.TOPICS)
    lastmods={CANON+doc(lang,r['slug']):discovery.modified(r) for r in CAT for lang in LANGS if discovery.modified(r)}
    def sitemap_entry(url):
        stamp=f'<lastmod>{lastmods[url]}</lastmod>' if url in lastmods else ''
        return f'  <url><loc>{e(url)}</loc>{stamp}</url>\n'
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(map(sitemap_entry,urls))+'</urlset>\n')
    write('robots.txt','User-agent: *\nAllow: /\n\nSitemap: '+CANON+'sitemap.xml\n');write('.nojekyll','')
    for r in [None]+CAT:
        target=OUT/'assets/social'/((r['slug'] if r else 'library')+'.png')
        if not (os.environ.get('WELTIN_KEEP_EXISTING_SOCIAL')=='1' and target.is_file()):
            social(r)
    print(f'{len(urls)} public reading pages built into docs/.')
if __name__=='__main__': build()
