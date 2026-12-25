"""Independent report renderer. Python 3, Pandoc, WeasyPrint, lxml, Noto CJK. Run from any directory."""
import re, subprocess, shutil
from pathlib import Path
from html import escape
from lxml import html, etree
from weasyprint import HTML, CSS
from theme import load_theme
from cover_photo import strip_credit, finish_render
ROOT=Path(__file__).resolve().parents[1]
CSS_BASE=r'''
@page {size:A4;margin:20mm 19mm 18mm;
 @top-left{content:string(masthead);font:7.9pt "Noto Sans CJK SC",sans-serif;color:#000;vertical-align:middle;}
 @bottom-right{content:string(folio) "     " counter(page);font:8pt "Noto Sans CJK SC",sans-serif;color:#000;vertical-align:middle;text-align:right;}
}
@page:first{margin:15.5mm 19mm 16mm; @top-left{content:none;} @bottom-right{content:none;}}
*{box-sizing:border-box}html{font-family:"Noto Sans CJK SC",sans-serif;font-size:10.8pt;line-height:1.55;color:#000;}html[lang=en]{font-family:"DejaVu Sans","Noto Sans CJK SC",sans-serif;font-size:10.1pt;line-height:1.50;} body{margin:0;}a{color:#000;text-decoration:none;}strong{font-weight:700;}p{margin:0 0 2.6mm;orphans:2;widows:2;overflow-wrap:break-word;}ul,ol{margin:0 0 2.7mm;padding-left:5mm;}li{margin-bottom:1mm;}
.cover{height:258mm;position:relative;break-after:page;} .maker{string-set:masthead content();margin-bottom:18mm;font-family:"DejaVu Sans","Noto Sans CJK SC",sans-serif;font-size:8.7pt;color:#000;letter-spacing:.05em;border-bottom:.65pt solid #1d2b2b;padding:0 0 4mm;}
.cover h1{font-family:"Noto Serif CJK SC",serif;font-size:30pt;line-height:1.18;letter-spacing:-.02em;color:#000;margin:0 0 5mm;font-weight:700;}.cover:lang(en) h1{font-family:"DejaVu Serif",serif;font-size:28.5pt;line-height:1.12;}.byline{font-size:9pt;line-height:1.5;color:#000;}.coverart{position:absolute;left:0;right:0;bottom:22mm;height:93mm;}.coverart svg{display:block;width:100%;height:93mm;}  .pubdate{position:absolute;bottom:0;left:0;font-size:8.6pt;line-height:1.55;color:#000;}.folio{string-set:folio content();display:block;font-size:0;line-height:0;}
.article-intro{margin-bottom:5mm;}.chapter{margin:5mm 0 0;}.chapter.sources{break-before:auto;break-inside:avoid;border-top:1.05pt solid #263c41;padding-top:4.3mm;margin-top:6mm;}.chapter.sources h2{break-after:avoid;}.chapter h2{color:#000;font-family:"Noto Serif CJK SC",serif;font-size:17pt;line-height:1.25;letter-spacing:-.015em;margin:0 0 3.3mm;break-after:avoid;}.chapter:lang(en) h2{font-family:"DejaVu Serif",serif;font-size:16pt;}.chapter h3{font-family:"Noto Serif CJK SC",serif;font-size:11.7pt;line-height:1.31;margin:3mm 0 1.3mm;break-after:avoid;color:#000;}.chapter:lang(en) h3{font-family:"DejaVu Serif",serif;font-size:10.9pt;}
.lead{font-weight:500;margin:0 0 3.0mm;}.lead strong{font-weight:500;}
blockquote{margin:3.5mm 0;padding:2.1mm 3.4mm;border-left:1.2pt solid #49848a;color:#000;break-inside:avoid;}blockquote p{margin:0;}
.exhibit{margin:4mm 0 3mm;break-inside:avoid;border-top:.65pt solid #1f3235;padding-top:2.1mm;}.exhibit-num{font:8.0pt "DejaVu Sans","Noto Sans CJK SC",sans-serif;color:#000;margin-bottom:1.1mm;}.exhibit-title{color:#000;font-weight:700;font-size:12.4pt;line-height:1.27;break-after:avoid;margin-bottom:2mm;}.exhibit-meta{font-weight:600;color:#000;font-size:9.2pt;margin:0 0 2mm;}
.exhibit img,figure img{width:100%;height:auto;max-height:100mm;object-fit:contain;display:block;margin:1mm auto;}figure{margin:1mm 0;}figcaption{display:none;}
table{border-collapse:collapse;width:100%;font-size:8.4pt;line-height:1.30;table-layout:auto;margin:0 0 1.2mm;}html[lang=en] table{font-size:8.15pt;line-height:1.32;}th{color:#000;background:#e9f0ef;text-align:left;font-weight:700;border-bottom:.75pt solid #749393;padding:1.5mm 1.6mm;}td{vertical-align:top;border-bottom:.45pt solid #cedbda;padding:1.45mm 1.6mm;}td:first-child{font-weight:600;}tr{break-inside:avoid;}
.note{font-size:8.05pt;line-height:1.33;color:#000;margin:1.2mm 0 2.1mm;}.note em{font-style:normal;}.section-note{break-before:avoid;color:#000;margin-top:2mm;}.navlist{font-size:7.7pt;line-height:1.45;color:#000;border-top:.4pt solid #bacbca;padding-top:1.5mm;}.sources h2{margin:0 0 5mm;}.sources p{font-size:8.7pt;line-height:1.34;margin:0 0 1mm;padding:1mm 0;border-bottom:.4pt solid #d8e0e1;}.sources p.note{border:0;}.sources a{word-break:break-word;}.sources p.ref-anchor{height:0;line-height:0;margin:0;padding:0;border:0;break-after:avoid;}
'''
CSS_V6=r"""
.v6-preview .byline{margin-bottom:2mm;}
.v6-preview .cover-keywords{font-size:9.5pt;line-height:1.8;color:#000;max-width:100%;margin:0;text-align:left;word-break:normal;}
.v6-preview .cover-keywords .term{white-space:nowrap;display:inline-block;color:#000;}
.v6-preview .methods{margin:5mm 0 3mm;padding-top:3.1mm;border-top:.6pt solid #859696;}
.v6-preview .methods h3{font-size:13pt;margin:0 0 2.9mm;break-after:avoid;}
.v6-preview .methods p{font-size:10.2pt;line-height:1.55;margin:0 0 3.7mm;orphans:2;widows:2;}
.v6-preview .methods p:last-child{margin-bottom:0;}
.v6-preview .methods strong{color:#000;}

.v6-preview .coverart,.v6-preview .coverart svg{overflow:hidden;}
.v6-preview .chapter>p.narrative,.v6-preview .article-intro>p.narrative{margin:0 0 5.8mm;orphans:2;widows:2;}
.v6-preview .chapter>p.narrative.before-note{margin-bottom:2.0mm;}
.v6-preview .chapter p.anchorstub{height:0;line-height:0;padding:0;margin:0;border:0;break-after:avoid;}
.v6-preview .note{font-size:8.05pt;line-height:1.40;margin:1.25mm 0;color:#000;}
.v6-preview .exhibit .note+.note{margin-top:.6mm;}
.v6-preview .backmatter{break-inside:avoid;}
.v6-preview .backmatter section.sources{break-inside:auto;margin-top:5mm;padding-top:3.2mm;}
.v6-preview .backmatter .sources p:not(.ref-anchor){padding:.7mm 0;}
.v6-preview .backmatter .exchange-disclosures{margin-top:6.3mm;}
.v6-preview .backmatter h2{display:block;font-size:17pt;line-height:1.25;font-family:"Noto Serif CJK SC",serif;margin:0 0 4mm;break-after:avoid;}
.v6-preview .exchange-disclosures li{font-size:8.7pt;line-height:1.45;margin-bottom:2mm;}
"""
CSS_V8=r"""
.v8-preview .coverart{left:8mm;right:8mm;bottom:28mm;height:78mm;}
.v8-preview .coverart svg{height:78mm;}
.v8-preview .chapter>p.narrative{margin-bottom:5.1mm;}
.v8-preview .chapter>p.narrative.before-note{margin-bottom:2mm;}
.v8-preview .chapter table{font-size:9.2pt;line-height:1.4;}
.v8-preview .appendix table{font-size:9pt;line-height:1.4;}
.v8-preview .chapter th,.v8-preview .chapter td{padding:1.6mm 1.7mm;}
.v8-preview .chapter.case{break-before:page;margin-top:0;}
.v8-preview .chapter.case h2{break-after:avoid;}
.v8-preview .appendix-start{break-before:auto;margin-top:8mm;}
.v8-preview .chapter h2{margin-bottom:3.7mm;}
.v8-preview .case .exhibit{margin-top:4.8mm;}
.v8-preview .exhibit img,.v8-preview .exhibit figure img{max-height:107mm;}
.v8-preview .appendix-exhibit table{font-size:9pt;}
.v8-preview .chapter.appendix h2{margin-top:2mm;}
.v8-preview .appendix p.narrative{margin-bottom:3.8mm;}
.v8-preview .backmatter{break-inside:avoid;}
.v8-preview .backmatter section.sources{break-inside:avoid;}
.v8-preview .source-block{break-inside:avoid;}
.v8-preview .chapter-opening{break-inside:avoid;}
.v8-preview .chapter-opening>p.narrative{margin:0 0 5.1mm;orphans:2;widows:2;}
.v8-preview .chapter-opening>p.narrative.before-note{margin-bottom:2mm;}
.v8-preview .exhibit .readout{font-size:10.8pt;font-weight:400;line-height:1.55;margin:4.6mm 0 0;orphans:2;widows:2;}
.v8-preview .exhibit .readout p{margin:0 0 4.5mm;}
.v8-preview .bridge-lead{break-before:page;}
.v8-preview .methods{break-before:auto;break-inside:auto;margin-top:3.4mm;padding-top:2.0mm;border-top:.6pt solid #859696;}
.v8-preview .numbound{white-space:nowrap;display:inline-block;}
.v8-preview .chapter p.ref-anchor{height:0;line-height:0;margin:0;padding:0;border:0;break-after:avoid;}
"""
CSS_V11=r'''
html[lang=en] .v8-preview .exhibit .readout{font-size:10.1pt;line-height:1.5;}
html[lang=en] .v8-preview .chapter table{font-size:9.2pt;line-height:1.36;}
html[lang=en] .v8-preview .appendix table{font-size:9pt;line-height:1.36;}
html[lang=en] .v8-preview .chapter h2{font-size:16pt;line-height:1.25;}
html[lang=en] .v8-preview .cover-keywords{font-size:9.5pt;line-height:1.55;}
html[lang=en] .v8-preview .methods p{font-size:9.8pt;}
.v11-preview .backmatter .sources p:not(.ref-anchor){padding:.65mm 0;}
'''
def artwork(is_chip,guard=False):
    # Original editorial illustration, not a scale diagram or sourced micrograph.
    from math import cos, sin, pi
    b=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" preserveAspectRatio="none"><rect width="900" height="400" fill="#112d39"/>']
    if guard:
        # Clip SVG content as well as its HTML frame. The coordinate clamp below also
        # prevents long strokes bleeding on PDF readers that only partly support SVG clips.
        b[0]=b[0].replace('preserveAspectRatio="none"','preserveAspectRatio="none" overflow="hidden"')
        b.append('<defs><clipPath id="art-bounds" clipPathUnits="userSpaceOnUse"><rect x="3.5" y="3.5" width="893" height="393"/></clipPath></defs><g clip-path="url(#art-bounds)">')
    proj=lambda x,y,z:(450+8*(x-y),225+3.65*(x+y)-z)
    def pts(points): return ' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    def pg(x,y,a,b1,z,depth,top,side,front):
        cs=[(x,y),(a,y),(a,b1),(x,b1)];t=[proj(i,j,z) for i,j in cs];d=[proj(i,j,z-depth) for i,j in cs]
        for ix,col in [([t[1],t[2],d[2],d[1]],side),([t[2],t[3],d[3],d[2]],front),(t,top)]:b.append(f'<polygon points="{pts(ix)}" fill="{col}" stroke="#72a3a4" stroke-width=".7"/>')
    def trace(i,j,k,l,z,col,sw):
        u,v=proj(i,j,z);w,h=proj(k,l,z)
        if guard:
            dx,dy=w-u,h-v;t0,t1=0.,1.
            for den,dist in [(-dx,u-4.),(dx,896.-u),(-dy,v-4.),(dy,396.-v)]:
                if abs(den)<1.e-10:
                    if dist<0:return
                    continue
                rr=dist/den
                if den<0:t0=max(t0,rr)
                else:t1=min(t1,rr)
                if t0>t1:return
            ox,oy=u,v;u,v=ox+t0*dx,oy+t0*dy;w,h=ox+t1*dx,oy+t1*dy
        b.append(f'<path d="M{u:.2f} {v:.2f} L{w:.2f} {h:.2f}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
    for n in range(-56,57,3):
        trace(n,-55,n,55,-80,'#26424a',.6);trace(-55,n,55,n,-80,'#26424a',.6)
    if not is_chip:
        for z in [0,34,68]:
            pg(-16,-16,16,16,z,6,'#31545d','#193f49','#1f4751')
            for j in range(-14,16,3):
                trace(-15,j,15,j,z+.2,'#749593',.8);trace(j,-15,j,15,z+.2,'#5c7e7f',.6)
            for x in range(-13,14,4):
                for y in range(-13,14,4):
                    u,v=proj(x,y,z+.5);b.append(f'<circle cx="{u:.2f}" cy="{v:.2f}" r="1.4" fill="#c5b684"/>')
        pg(-7,-7,7,7,81,9,'#afd3ca','#608c8e','#4d7579')
        for j in range(-6,7,2):trace(j,-6,j,6,82,'#5d8a89',.55)
    else:
        pg(-19,-15,19,15,17,7,'#305259','#133a42','#21464c')
        for n in range(-16,18,2):
            trace(n,-14,n,-9,18,'#6d9290',.8);trace(n,9,n,14,18,'#6d9290',.8)
        for x,y in [(-10,-7),(0,-7),(-10,1),(0,1)]:
            pg(x,y,x+8,y+6,32,7,'#8fb4b1','#41696a','#587779')
            for a in range(1,8):trace(x+a,y+.6,x+a,y+5.5,32.3,'#527e80',.55)
        for x in [-16,12]:
            for y in [-10,-3,4]:pg(x,y,x+3.5,y+5,27,5,'#749191','#344f56','#3f676d')
    if guard:b.append('</g>')
    b.append('</svg>');return ''.join(b)
def classadd(e,c):e.set('class',((e.get('class') or '')+' '+c).strip())

def text(el):return ' '.join(''.join(el.itertext()).split())
import json, os
DOC=ROOT/'README.md'
OUT=ROOT/'output'/'具身智能模型与数据软件研究_中文版.pdf'
XCSS=r"""
.cover h1{line-height:1.33;letter-spacing:0}
.v8-preview .chapter h2{line-height:1.37}.chapter h2,.chapter h3,.exhibit-title{hyphens:none}
.v8-preview .backmatter,.v8-preview .backmatter section.sources{break-inside:auto}
.v8-preview .backmatter .sources p,.v8-preview .backmatter .sources li,.backmatter .exchange-disclosures li{break-inside:avoid}
.exhibit figure,.exhibit p:has(img){margin-bottom:0}
.v8-preview .exhibit .readout{margin:3.7mm 0 0}
.v8-preview .backmatter .sources p:not(.ref-anchor){padding:1.95mm 0;margin:0 0 .9mm;font-size:9.05pt;line-height:1.43}
.v8-preview .chapter .note a {text-decoration:none}
.coverart{background:#112d39}
.sources li,.exchange-disclosures p{font-size:8.75pt;line-height:1.45}



html[lang="zh"] .v8-preview .backmatter .sources p:not(.ref-anchor){padding:.45mm 0;margin:0 0 .35mm;line-height:1.38;}
html[lang="zh"] .backmatter{break-before:auto;}
html[lang="zh"] .ref-anchor:has(a[name="ref-12"]){break-before:page;}
html[lang="en"] .backmatter{break-before:page;}
html[lang="zh"] .v8-preview .backmatter .exchange-disclosures{margin-top:3mm;}
html[lang="en"] .v8-preview .backmatter .sources p:not(.ref-anchor){padding:.08mm 0;margin:0 0 .08mm;line-height:1.25;}
html[lang="en"] .v8-preview .backmatter .exchange-disclosures{margin-top:3.5mm;}
.nowrap-value{white-space:nowrap}.v8-preview .chapter>p.narrative{widows:3;orphans:3;}
html[lang="en"] .flow-table,html[lang="en"] .flow-table table{break-inside:auto;}
html[lang="en"] .flow-table .note{break-before:avoid;}
html[lang="en"] .flow-table tr:last-child{break-after:avoid;}
html[lang="en"] .flow-table thead{display:table-header-group;}
"""
def render(lang="zh"):
    en=lang=="en"
    DOC=ROOT/("README.en.md" if en else "README.md")
    cfg=json.loads((ROOT/'report.json').read_text())
    OUT=ROOT/"output"/cfg.get("output_"+lang,"embodied-ai-software-report-en.pdf" if en else "具身智能模型与数据软件研究_中文版.pdf")
    md=strip_credit(DOC.read_text())
    raw=subprocess.check_output(['pandoc','-f','gfm+raw_html-tex_math_dollars','-t','html5','--wrap=none'],input=md.encode()).decode()
    doc=html.fragment_fromstring(raw,create_parent='div')
    title=text(next(e for e in doc if e.tag=='h1'))
    kw=None; sections=[]; sec=None; loose=etree.Element('div',{'class':'article-intro'})
    for e in list(doc):
        val=text(e)
        if e.tag=='h1':continue
        if e.tag=='p' and val.startswith(('关键词：','关键词:','Keywords:','Keywords：')):
            kw=[x.strip() for x in re.split('[、，,;；]', re.sub(r'^(关键词|Keywords)[：:]','',val)) if x.strip()]
            assert len(kw)==6 and not list(e.iter('a')), kw
            continue
        if sec is None and e.tag=='p' and any(x in val for x in ('作者：','数据截止','数据截至','Data cutoff','Data as of','Weltin Shao')):continue
        if e.tag=='h2':
            classes=['chapter']
            if '研究范围' in val or re.match(r'^Research scope|^Scope and|^Scope,',val,re.I): classes+=['methods']
            elif val in ('资料来源','参考文献','Sources','References') or val.startswith('资料来源与'):classes+=['sources']
            elif (val.startswith('相关') and any(s in val for s in ('披露','监管','法规'))) or (val.startswith('Related') and any(q in val.lower() for q in ('regulatory','disclosures','filings'))):classes+=['exchange-disclosures']
            elif val.startswith(('附录','Appendix')):classes+=['appendix']
            sec=etree.Element('section',{'class':' '.join(classes)});sections.append(sec)
        for a in e.iter('a'):
            if a.get('name'):a.set('id',a.get('name'))
            if a.get('href') and not a.get('href').startswith(('http://','https://','#')):a.attrib.pop('href')
        (sec if sec is not None else loose).append(e)
    assert kw and len(sections)>1,'Missing cover keywords or report sections'
    ids=[];units=[];titles=[];srcs=[]
    for sec in sections:
        cur=None
        for e in list(sec):
            val=text(e)
            anchoronly=e.tag=='p' and not val and list(e.iter('a'))
            if anchoronly:classadd(e,'ref-anchor' if 'sources' in sec.get('class') else 'anchorstub');continue
            m=re.match(r'^(?:图表|Exhibit)\s*(\d+)\s*[:：｜|]?\s*(.*?)$',val) if e.tag in ('p','h3','h4') else None
            if m:
                num,txt=m.groups(); parts=re.split(r'\s*[｜|]\s*',txt,maxsplit=1)
                idx=sec.index(e);cur=etree.Element('div',{'class':'exhibit','data-id':num});sec.insert(idx,cur);sec.remove(e)
                h=etree.SubElement(cur,'p',{'class':'exhibit-title'});h.text=parts[0]
                if len(parts)>1: h=etree.SubElement(cur,'p',{'class':'exhibit-meta'});h.text=parts[1]
                ids.append(int(num));titles.append(parts[0]);units.append(parts[1] if len(parts)>1 else '');continue
            if cur is not None and (e.tag in ('table','figure') or (e.tag=='p' and e.xpath('.//img'))):cur.append(e);continue
            if e.tag=='p' and val.startswith(('资料来源：','资料来源:','Sources:','Source:')):
                e.set('class','note')
                if cur is not None:cur.append(e);srcs.append((cur.get('data-id'),val))
                else:classadd(e,'section-note')
                continue
            cur=None
            if e.tag=='p' and val and not any(i in sec.get('class') for i in ('sources','exchange-disclosures')):classadd(e,'narrative')
        for ex in sec.xpath('./div[@class="exhibit"]'):
            fol=ex.getnext()
            if fol is not None and fol.tag=='p' and 'narrative' in fol.get('class','') and (ex.get('data-id') in cfg.get('keep_readout',[]) or (len(text(fol))<(cfg.get('keep_shorter_than_en',350) if en else cfg.get('keep_shorter_than',0)) and ex.get('data-id') not in cfg.get('release_readout',[]))):
                fol.set('class','readout');ex.append(fol)
        if any(text(sec.find('h2')).startswith(b) for b in (cfg.get('break_before_section_en',[]) if en else cfg.get('break_before_section',[]))):classadd(sec,'case')
    if en:
        for sec in sections:
            for ex in sec.xpath('./div[@data-id="01"]'):classadd(ex,'flow-table')
    assert ids==list(range(1,len(ids)+1)),ids
    art,theme_css=load_theme(ROOT)
    short=cfg.get('short_title_en','Industrial humanoids') if en else cfg['short_title']
    masthead=cfg.get('masthead_en','Industry Research Report / Embodied Intelligence') if en else cfg.get('masthead','行业研究报告/具身智能')
    headline=escape(title).replace(': ',':<br>',1) if en else escape(title).replace('：','：<br>',1)
    if not en and cfg.get('cover_break_after'):
        headline=headline.replace(escape(cfg['cover_break_after']),escape(cfg['cover_break_after'])+'<br>',1)
    if en and cfg.get('cover_break_after_en'):
        marks=cfg['cover_break_after_en']
        for mark in (marks if isinstance(marks,list) else [marks]):
            headline=headline.replace(escape(mark),escape(mark)+'<br>',1)
    author='Weltin Shao' if en else '作者：Weltin Shao'
    cutoff=cfg.get('cutoff_en','Data cutoff: 24 December 2026') if en else '数据截止日期：'+cfg['cutoff_cn']
    kw_prefix='Keywords: ' if en else '关键词：';sep=', ' if en else '、'
    kw_html=sep.join('<span class="term">'+escape(v)+'</span>' for v in kw)
    cover=f'<section class="cover"><span class="folio">{escape(short)}</span><div class="maker">{masthead}</div><h1 style="font-size:{cfg.get("cover_font_en",25) if en else cfg.get("cover_font",27)}pt">{headline}</h1><p class="byline">{author}</p><p class="cover-keywords">{kw_prefix}{kw_html}</p><div class="coverart">{art}</div><p class="pubdate">{cutoff}</p></section>'
    body=cover+etree.tostring(loose,encoding='unicode',method='html')
    ref_started=False
    for s in sections:
        if not ref_started and any(k in s.get('class','') for k in ('sources','exchange-disclosures')):ref_started=True;body+='<aside class="backmatter">'
        body+=etree.tostring(s,encoding='unicode',method='html')
    if ref_started:body+='</aside>'
    full=f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><meta name="author" content="{escape(author)}"><meta name="description" content="{escape(cutoff)}"><title>{escape(title)}</title></head><body class="v6-preview v8-preview v11-preview">'+body+'</body></html>'
    if not en:
        # Keep short quantities with their Chinese units (avoid a value at the bottom
        # of one page and the unit at the top of the next). Only visible text nodes.
        quantity=r'(?:[−+\-]?\d[\d,]*(?:\.\d+)?[ \u00a0]*(?:(?:万|亿|千|百)?(?:元|美元|台|个|件|小时|分钟)|%))(?![\d/])'
        parts=re.split(r'(<[^>]+>)',full)
        for i in range(0,len(parts),2):
            parts[i]=re.sub(quantity+r'|进一步核验',lambda m:'<span class="nowrap-value">'+m.group(0)+'</span>',parts[i])
        full=''.join(parts)
    qa=ROOT/'qa'/lang;qa.mkdir(exist_ok=True,parents=True);(qa/'print.html').write_text(full)
    (qa/'render-metadata.json').write_text(json.dumps(dict(lang=lang,title=title,keywords=kw,titles=titles,units=units,figure_sources=srcs),ensure_ascii=False,indent=2))
    OUT.parent.mkdir(exist_ok=True)
    HTML(string=full,base_url=ROOT.as_uri()+'/').write_pdf(OUT,stylesheets=[CSS(string=CSS_BASE+CSS_V6+CSS_V8+CSS_V11+XCSS+theme_css)])
    finish_render(OUT,ROOT,lang)
    print(OUT,OUT.stat().st_size)
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('--lang',choices=['zh','en'],default='zh');render(a.parse_args().lang)
