"""Render the bilingual revised Markdown reports as independent editorial PDFs.
Requires Python 3.10+, WeasyPrint, lxml, Pandoc (on PATH), and CJK fonts such as Noto.
The revised README.md and README.en.md are now the editorial source of truth.
"""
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

def text(el):return ' '.join(el.text_content().split())
def render(report,lang):
    canonical={'packaging':'advanced-packaging-materials','ai-chips':'china-ai-chips'}.get(report.name,report.name)
    en=lang=='en'; inp=report/('README.en.md' if en else 'README.md')
    md=strip_credit(inp.read_text(encoding='utf-8'));v6=True;v11=en or canonical!='china-ai-chips';keywords=''
    # Pandoc leaves explicit named anchors and builds stable HTML for existing tables and vector charts.
    raw=subprocess.check_output(['pandoc','-f','gfm+raw_html-tex_math_dollars','-t','html5','--wrap=none'],input=md.encode()).decode()
    doc=html.fragment_fromstring(raw,create_parent='div'); nodes=list(doc)
    title=text(next(e for e in nodes if e.tag=='h1'))
    intros=[];sections=[];section=None;chapter_started=False;pending=[]
    for e in nodes:
        t=text(e)
        if e.tag=='h1':continue
        if e.tag=='p' and t.startswith(('关键词：','关键词:','Keywords:','Keywords：')):
            assert len(list(e.iter('a')))==0,'Industry keywords are not navigation'
            rawterms=re.split(r'[、；;,，]',re.sub(r'^(关键词|Keywords)[：:]','',t)) if v11 else re.split(r'[、；;]',re.sub(r'^关键词[：:]','',t))
            terms=[v.strip() for v in rawterms if v.strip()]
            assert len(terms)==6,'Expected six industry keywords'
            label='Keywords: ' if en else '关键词：'
            sep=', ' if en else '、'
            keywords='<p class="cover-keywords">'+label+sep.join('<span class="term">'+escape(v)+'</span>' for v in terms)+'</p>'
            continue
        if e.tag=='p' and any(x in t for x in ['中文 PDF','English PDF','Original PDF','原版 PDF']) and ('Excel' in t or '来源日志' in t):continue
        if not chapter_started and e.tag=='p' and ('中文' in t and 'English' in t and len(t)<45):continue
        if not chapter_started and e.tag=='p' and (any(k in t for k in ('数据截至','数据截止','Data as of','Data cutoff'))):continue
        # Anchor paragraphs precede their heading; keep pending anchors until the next chapter.
        anchors=[a for a in e.iter('a') if a.get('name')]
        for a in anchors:a.set('id',a.get('name'))
        if e.tag=='h2':
            chapter_started=True; section=etree.Element('section',{'class':'chapter'+(' sources' if (t=='资料来源' or t.startswith('资料来源与') or t=='Sources' or t=='References' or t.startswith('Sources and')) else '')})
            if v6:
                # Content-led restructuring: headings are dynamic; the specific '资料来源'
                # and '相关交易所披露' blocks retain their reference styling.
                if t.startswith('附录') or (v11 and t.startswith('Appendix')):
                    classadd(section,'appendix')
                    if not any('appendix' in o.get('class','') for o in sections):classadd(section,'appendix-start')
                    if any(a in t for a in ('资料来源','参考文献','来源索引','References','Sources')):classadd(section,'sources')
                if t.startswith('相关交易所披露') or (t.startswith('附录') and '交易所披露' in t) or (v11 and ('exchange disclosures' in t.lower() or 'exchange filings' in t.lower()) and not re.match(r'^\d',t)):
                    section.set('class','chapter appendix exchange-disclosures')
            if sections and pending:
                for x in pending:section.append(x)
            elif pending:
                for x in pending:section.append(x)
            pending=[];section.append(e);sections.append(section);
            if t.startswith('14 '):classadd(section,'final')
            continue
        if anchors and any(a.get('name','').startswith('section-') or a.get('name','').startswith('user-content-section-') for a in anchors):
            pending=[e];continue
        if not chapter_started:
            intros.append(e);continue
        if section is not None:section.append(e)
    for s in sections:
        if 'sources' in s.get('class',''):
            for node in s:
                if node.tag=='p' and not text(node) and list(node.iter('a')):
                    node.set('class','ref-anchor')
        for a in s.iter('a'):
            href=a.get('href','')
            if v6 and href and not href.startswith(('#','https://','http://','mailto:')):
                # Superseded or unpublished source paths are text, never local PDF links.
                # Citation anchors and public evidence URLs remain clickable.
                a.attrib.pop('href',None)
            elif href in ('source_log.csv','data/company_financials.csv','company_comparison.csv'):
                a.set('href',f'https://github.com/weltin12138-create/industry-research-portfolio/blob/cfe75236e4f8bfd8940f03042369106de8dffde1/reports/{canonical}/{href}')
        cur=None
        for e in list(s):
            t=text(e)
            is_title=e.tag=='p' and re.match(r'^(图表|Exhibit)\s+\d+',t) and len(e)>0 and e[0].tag=='strong'
            if is_title:
                cur=etree.Element('div',{'class':'exhibit'});idx=s.index(e);s.insert(idx,cur);e.set('class','exhibit-title');cur.append(e);continue
            is_note=e.tag=='p' and (t.startswith(('资料来源：','Sources:','Source:','资料来源:')) or t.startswith('图表来源') or t.startswith('Exhibit source') or t.startswith('Exhibit notes') or t.startswith('Source and basis') or t.startswith('来源与说明') or t.startswith('Source and note'))
            if v6 and e.tag=='p' and t.startswith(('说明：','注：','注:','说明:')):is_note=True
            if is_note:
                e.set('class','note' if cur is not None else 'note section-note');
                if cur is not None:
                    cur.append(e)
                    if not v6:cur=None
                continue
            if cur is not None and (e.tag in ('table','figure') or (e.tag=='p' and e.find('img') is not None)):
                cur.append(e);continue
            cur=None
            if e.tag=='p' and (t.startswith('资料与口径') or t.startswith('Sources and notes')):e.set('class','note section-note')
            if e.tag=='p' and len(list(e.iter('a')))>5 and ('#user-content-section-' in etree.tostring(e,encoding='unicode')):e.set('class','navlist')
    for sec in sections:
        if 'sources' in sec.get('class',''):continue
        for ex in sec.xpath('./div[contains(@class,"exhibit")]'):
            head=ex.find('p');v=text(head);m=re.match(r'^(图表|Exhibit) *([0-9]+) *[|｜]? *(.*)',v)
            if not m:continue
            label,num,take=m.groups();ex.set('data-exhibit',num)
            if not v6:
                label_el=etree.Element('div',{'class':'exhibit-num'});label_el.text=label+' '+num;ex.insert(0,label_el)
            # Split a unit/period subtitle only when the Markdown explicitly separates it.
            take_sub=re.split(r' [|｜] |｜',take,maxsplit=1)
            head.clear();head.set('class','exhibit-title');head.text=take_sub[0]
            if len(take_sub)>1:
                sub=etree.Element('p',{'class':'exhibit-meta'});sub.text=take_sub[1];ex.insert(1 if v6 else 2,sub)
            if (not v11 and num in ('03','04','05','07','08','09','12','13','19','24')) or v11:
                # Keep the newly combined explanation of the data bridge with its real exhibit.
                follow=ex.getnext()
                if follow is not None and follow.tag=='p' and text(follow) and not text(follow).startswith(('资料来源：','Sources:','Source:')) and ((not v11 and (num in ('04','13') or len(text(follow))<=330)) or (v11 and ((en and canonical=='china-ai-chips' and num in ('03','04','05','06','07','10')) or (canonical=='advanced-packaging-materials' and num=='07') or len(text(follow))<=(480 if en else 300) or (canonical=='china-ai-chips' and num=='04')))):
                    follow.set('class','readout');ex.append(follow)

        first=sec.find('h2');nxt=first.getnext() if first is not None else None
        if nxt is not None and nxt.tag=='p' and text(nxt):classadd(nxt,'lead')
    if v6:
        for sec in sections:
            if any(k in sec.get('class','') for k in ['sources','exchange-disclosures']):continue
            for el in list(sec):
                if el.tag=='h3' and text(el)=='从利润到经营现金流':classadd(el,'bridge-lead')
                if el.tag!='p':continue
                if not text(el) and list(el.iter('a')):
                    classadd(el,'anchorstub');continue
                if text(el) and not any(k in el.get('class','') for k in ('note','navlist')):
                    classadd(el,'narrative')
                    nxt=el.getnext()
                    if nxt is not None and 'note' in nxt.get('class',''):classadd(el,'before-note')
        for sec in sections:
            for el in list(sec):
                if el.tag!='p' or 'narrative' not in el.get('class',''):continue
                oldhtml=etree.tostring(el,encoding='unicode',method='html')
                # Prevent a trailing money or quantity unit becoming the first word on
                # the next PDF page, without changing any characters of the source.
                newhtml=re.sub(r'(13\.57\s*亿元|3\.72\s*亿元|4,800\s*张验收量)',r'<span class="numbound">\1</span>',oldhtml)
                if newhtml!=oldhtml:sec.replace(el,html.fragment_fromstring(newhtml))
        for sec in sections:
            h=sec.find('h2')
            if h is None or not re.match(r'^(03|04|05|06|07|08)\s+' if en and canonical=='china-ai-chips' else r'^(03|04|05)\s+' if canonical!='china-ai-chips' else r'^(04|05|07)\s+',text(h)):continue
            if v11 and canonical!='china-ai-chips' and not re.match(r'^(03|04|05)\s+',text(h)):continue
            children=list(sec);pos=children.index(h)
            end=next((i for i,x in enumerate(children[pos:],pos) if 'exhibit' in x.get('class','').split()),None)
            if end is None:continue
            opening=etree.Element('div',{'class':'chapter-opening'});sec.insert(pos,opening)
            for x in children[pos:end+1]:opening.append(x)
        assert keywords and keywords.count('class="term"')==6 and 'href=' not in keywords
        for sec in sections:
            for h in list(sec):
                if h.tag!='h3' or (text(h)!='研究范围与说明' and (not v11 or not re.search(r'^(Research scope|Scope and|Scope,|研究范围)',text(h),re.I))):continue
                children=list(sec);pos=children.index(h)
                group=etree.Element('section',{'class':'methods'});sec.insert(pos,group)
                for q in children[pos:]:
                    if q is not h and q.tag in ('h2','h3'):break
                    group.append(q)
        # Source records may be one of multiple appendices, and may exceed a page.
        # Keep contiguous references in order. Never move across intervening appendices.
        batch=[]
        def flush_backmatter():
            if not batch:return
            i=sections.index(batch[0]);wrapper=etree.Element('aside',{'class':'backmatter'})
            for el in batch:sections.remove(el);wrapper.append(el)
            sections.insert(i,wrapper);batch.clear()
        for el in list(sections):
            if any(x in el.get('class','').split() for x in ('sources','exchange-disclosures')):batch.append(el)
            else:flush_backmatter()
        flush_backmatter()
    if intros:
        bdy=etree.Element('div',{'class':'article-intro'});
        for el in intros:bdy.append(el)
    else:bdy=None
    is_chip=canonical=='china-ai-chips';short=(('China’s AI chips and accelerators' if en else '国产 AI 芯片与加速器') if is_chip else ('Advanced packaging materials' if en else '先进封装材料'))
    # Set deliberate headline breaks at clause boundaries, rather than splitting a Chinese word.
    headline=escape(title)
    if not en:
        headline=headline.replace('：','：<br>',1)
        if v6 and title=='国产 AI 加速器商业化质量研究':
            headline='国产 AI 加速器<br>商业化质量研究'
        elif v6 and title=='国产 AI 加速器的商业化质量研究':
            headline=escape(title)
    elif ': ' in headline:
        headline=headline.replace(': ',':<br>',1)
    if en and is_chip and 'From the first order to investor returns' in headline:
        headline=headline.replace('From the first order to investor returns','From the first order<br>to investor returns')
    title_style='font-size:25pt' if (en and (is_chip or len(title)>75)) or (not en and v11 and len(title)>16) else ''
    masthead='Industry Research Report / Semiconductors' if en else '行业研究报告/半导体'
    date='Data cutoff: 1 December 2026' if en else '数据截止日期：2026年12月1日'
    byline='Weltin Shao' if en else '作者：Weltin Shao'
    art,theme_css=load_theme(report)
    cover=f'<section class="cover"><span class="folio">{escape(short)}</span><div class="maker">{masthead}</div><h1 style="{title_style}">{headline}</h1><p class="byline">{byline}</p>{keywords}<div class="coverart">{art}</div><p class="pubdate">{date}</p></section>'
    if bdy is not None:cover+=etree.tostring(bdy,encoding='unicode',method='html')
    bodyclass=' class="v6-preview v8-preview v11-preview"' if v11 else ' class="v6-preview v8-preview"'
    htmltext=f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><title>{escape(title)}</title><meta name="author" content="Weltin Shao"><meta name="description" content="Independent industry research; data as of 1 December 2026"></head><body{bodyclass}>'+cover+''.join(etree.tostring(s,encoding='unicode',method='html') for s in sections)+'</body></html>'
    out=report/'output'/f'{canonical}-report-{lang}.pdf';out.parent.mkdir(exist_ok=True)
    HTML(string=htmltext,base_url=report.as_uri()+'/').write_pdf(out,stylesheets=[CSS(string=CSS_BASE+CSS_V6+CSS_V8+(CSS_V11 if v11 else '')+theme_css)])
    finish_render(out,report,lang)
    (ROOT/'output').mkdir(exist_ok=True)
    shutil.copy2(out, ROOT/'output'/out.name)
    print(out)
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description='Render independent industry research reports')
    ap.add_argument('--report',choices=('advanced-packaging-materials', 'china-ai-chips', 'semiconductor-substitution', 'industrial-humanoid-robots', 'humanoid-components-cost', 'embodied-ai-model-data-software', 'smartphone-premiumization', 'ai-pc-commercialization','ai-smart-glasses','foldable-smartphones','smart-home-aiot-commercialization','robot-vacuum-globalization','smart-wearables-health-services','wireless-earbuds-brand-premium','gaming-consoles-platform-economics','consumer-electronics-supply-chain'))
    ap.add_argument('--lang',choices=('zh','en'))
    args=ap.parse_args()
    for report in sorted((ROOT/'reports').iterdir()):
        if report.name not in ('advanced-packaging-materials', 'china-ai-chips', 'semiconductor-substitution', 'industrial-humanoid-robots', 'humanoid-components-cost', 'embodied-ai-model-data-software', 'smartphone-premiumization', 'ai-pc-commercialization','ai-smart-glasses','foldable-smartphones','smart-home-aiot-commercialization','robot-vacuum-globalization','smart-wearables-health-services','wireless-earbuds-brand-premium','gaming-consoles-platform-economics','consumer-electronics-supply-chain') or not report.is_dir() or not (report/'README.md').exists() or (args.report and report.name!=args.report):continue
        for lang in ([args.lang] if args.lang else ['zh','en']):
            if report.name in ('substitution','semiconductor-substitution'):
                import sys
                subprocess.run([sys.executable,str(report/'scripts/render.py'),'--lang',lang],check=True)
                f=report/'output'/f'semiconductor-substitution-report-{lang}.pdf'
                (ROOT/'output').mkdir(exist_ok=True)
                shutil.copy2(f,ROOT/'output'/f.name)
            elif report.name in ('industrial-humanoid-robots','humanoid-components-cost','embodied-ai-model-data-software','smartphone-premiumization','ai-pc-commercialization','ai-smart-glasses','foldable-smartphones','smart-home-aiot-commercialization','robot-vacuum-globalization','smart-wearables-health-services','wireless-earbuds-brand-premium','gaming-consoles-platform-economics','consumer-electronics-supply-chain'):
                import sys,json
                subprocess.run([sys.executable,str(report/'scripts/render.py'),'--lang',lang],check=True)
                cfg=json.loads((report/'report.json').read_text(encoding='utf-8'))
                f=report/'output'/cfg['output_'+lang]
                (ROOT/'output').mkdir(exist_ok=True)
                shutil.copy2(f,ROOT/'output'/f'{report.name}-report-{lang}.pdf')
            else:render(report,lang)
