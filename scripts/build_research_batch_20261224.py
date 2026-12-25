#!/usr/bin/env python3
"""Build original bilingual reports. Usage: python build.py path/to/report.json [--lang zh|en|both]."""
import argparse, re, sys, os, json, csv, shutil, hashlib, textwrap
from pathlib import Path
from html import escape
from PIL import Image, ImageOps
from weasyprint import HTML
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def tr(d,l):
    if isinstance(d,dict): return d.get(l,d.get("zh",""))
    return d
def csvw(path,rows):
    with open(path,'w',encoding="utf-8-sig",newline='') as f: csv.writer(f).writerows(rows)
def clean(v): return str(v).strip()
def esc(x): return escape(str(x),quote=True)
def refs(txt):
    return re.sub(r"\[(\d+)\]",lambda m:'<a class="ref" href="#src-'+m[1]+'">['+m[1]+']</a>',esc(txt))
def tint(h,t=.88):
    h=h.lstrip("#");return '#'+''.join(f'{round((int(h[i:i+2],16)*(1-t)+255*t)):02x}' for i in (0,2,4))
COLORS={"hbm-advanced-dram":"#264F85","power-semiconductors":"#A34A24","warehouse-mobile-robots":"#176970","flexible-industrial-picking":"#674680"}
def palette(d):return COLORS.get(d["slug"],d.get("accent","#38575B"))
def slugify(name):
    name=re.sub(r'[^a-zA-Z0-9._-]+','-',name);return name.strip('-') or 'report'
def table(d,l):
    cs=tr(d["columns"],l);rw=tr(d["rows"],l)
    out='<table><thead><tr>'+''.join('<th>'+refs(c)+'</th>' for c in cs)+'</tr></thead><tbody>'
    for row in rw:
        if len(row)!=len(cs): raise ValueError(f"table shape: {d['title']} {cs!r} {row!r}")
        out+='<tr>'+''.join('<td>'+refs(c)+'</td>' for c in row)+'</tr>'
    return out+'</tbody></table>'
def bar(d,l,accent):
    v=[float(n) for n in d['values']];labs=tr(d['labels'],l);assert len(v)==len(labs)
    # Text column and a true, dimensioned zero baseline, including signed cases.
    mn=min(min(v),0);mx=max(max(v),0)
    if mx==mn:mx=mn+1
    lx,rx=212,589; x=lambda n:lx+(rx-lx)*(n-mn)/(mx-mn)
    h=31*len(v)+54; yy=h-34
    out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 704 {h}" style="width:100%; display:block" role="img"><g font-family="Noto Sans CJK SC, DejaVu Sans, sans-serif" font-size="13.5" fill="black">'
    ticks=[mn,0,mx] if mn<0 and mx>0 else [mn,mn+(mx-mn)/2,mx]
    def fmt(n):
        if isinstance(n,str): return n
        if abs(n)>=100: return f'{n:,.2f}'.rstrip('0').rstrip('.')
        return f'{n:.4f}'.rstrip('0').rstrip('.') or '0'
    for tk in sorted(set(ticks)):
        xx=x(tk);out+=f'<line x1="{xx}" x2="{xx}" y1="6" y2="{yy+3}" stroke="{("#667070" if tk==0 else "#cad1d1")}" stroke-width="{1.35 if tk==0 else .65}"/><text x="{xx}" y="{yy+24}" font-size="12" text-anchor="middle">{esc(fmt(tk))}</text>'
    for i,(n,label) in enumerate(zip(v,labs)):
        y=12+i*31;offset=min(x(n),x(0));w=abs(x(n)-x(0));fill=('#bc6a3e' if n<0 else accent)
        label=str(label);fsize=max(9,min(13.5,191/(max(1,sum(1 if ord(c)>127 else .55 for c in label)))))
        out+=f'<text x="3" y="{y+14}" font-size="{fsize}">{esc(label)}</text><rect x="{offset}" y="{y}" width="{w}" height="18" fill="{fill}"/><text x="{rx+16}" y="{y+14}" font-size="13.5">{esc(fmt(n))}</text>'
    return out+'</g></svg>'
def exp_html(d,l,accent):
    unit=re.sub('^(单位[：:]|Units?:)\\s*','',str(tr(d.get('unit',''),l)),flags=re.I)
    sx=re.sub('^(资料来源[：:]|来源[：:]|Sources?:)\\s*','',str(tr(d['source'],l)),flags=re.I)
    isbar=d.get('kind')=='bar' and isinstance(d.get('values'),list) and len(d['values'])
    return '<figure class="exhibit"><h3>'+refs(tr(d['title'],l))+'</h3><div class="unit">'+('单位：' if l=='zh' else 'Unit: ')+refs(unit)+'</div>'+(bar(d,l,accent) if isbar else table(d,l))+'<figcaption>'+('资料来源：' if l=='zh' else 'Source: ')+refs(sx)+'</figcaption></figure>'
def seq(s,l):
    ps=tr(s['paragraphs'],l);ds=s.get('exhibits',[]);by={}
    for i,d in enumerate(ds):
        after=int(d.get('after',max(1,round((i+1)*len(ps)/(len(ds)+1)))))
        by.setdefault(max(0,min(after,len(ps))),[]).append(d)
    for d in by.get(0,[]):yield 'e',d
    for i,p in enumerate(ps,1):
        yield 'p',p
        for d in by.get(i,[]):yield'e',d
def style(ac,header,lang):
    return '''
@page { size:A4; margin:20mm 19mm 18mm; @top-left{content:"HEADER";font:8pt "Noto Sans CJK SC",sans-serif;color:#000;} @bottom-right{content:counter(page);font:8pt "Noto Sans CJK SC",sans-serif;color:#000;}}
@page:first { margin:16mm 19mm 16mm; @top-left{content:none;}@bottom-right{content:none;} }
*{box-sizing:border-box}html{font:10.8pt/1.59 "Noto Sans CJK SC",sans-serif;color:#000; hyphens:none}html[lang=en]{font:10.3pt/1.53 "DejaVu Sans","Noto Sans CJK SC",sans-serif}body{margin:0}
a{color:#000;text-decoration:none}.cover{height:262mm;position:relative;break-after:page}.masthead{padding-bottom:4mm;border-bottom:1.1pt solid ACCENT;letter-spacing:.05em;font-size:8.8pt}
h1,h2{font-family:"Noto Serif CJK SC",serif;line-height:1.30;color:#000}
html[lang=en] h1,html[lang=en] h2{font-family:"DejaVu Serif","Noto Serif CJK SC",serif}
h1{font-size:29pt;letter-spacing:-.015em;margin:16mm 0 5mm;overflow-wrap:break-word}
html[lang=en] h1{font-size:26pt;line-height:1.2}h2{font-size:16.8pt;line-height:1.34;margin:5.7mm 0 3.7mm;break-after:avoid} html[lang=en] h2{font-size:16pt}
.author,.keywords{font-size:9.5pt;line-height:1.65;margin:0 0 1mm}.keywords .kw{white-space:nowrap}.coverpic{position:absolute;left:0;right:0;bottom:19mm;height:130mm; overflow:hidden;text-align:center;background:FILL}
.coverpic img{width:100%;height:100%;object-fit:contain}.cutoff{position:absolute;bottom:0;left:0;font-size:9pt;border-top:.6pt solid ACCENT;padding-top:2mm;width:100%}
p{margin:0 0 4.7mm;orphans:2;widows:2;overflow-wrap:break-word}section {margin:0}section:first-of-type h2{margin-top:0}
.exhibit{margin:3.2mm 0 4.6mm;break-inside:avoid;border-top:1.0pt solid ACCENT;padding-top:2.1mm}
.exhibit h3{font-size:11.5pt;line-height:1.36;margin:0 0 1.5mm}.unit{font-size:9pt;line-height:1.4;font-weight:600;margin:0 0 2.0mm}
table{width:100%;border-collapse:collapse;font-size:9.15pt;line-height:1.38; } th,td{padding:1.75mm 1.6mm;text-align:left;vertical-align:top;border-bottom:.4pt solid #c0c8c6;overflow-wrap:break-word}th{background:FILL;border-bottom:.7pt solid ACCENT}td:first-child{font-weight:550}
html[lang=en] table{font-size:9pt;line-height:1.35}figcaption{font-size:8.25pt;line-height:1.42;margin-top:1.7mm}.ref{white-space:nowrap}
.append{padding-top:2.1mm;border-top:.7pt solid ACCENT}.source{font-size:8.75pt;line-height:1.40;padding:.55mm 0 .75mm;margin:0;border-bottom:.35pt solid #cbd1cf;break-inside:avoid} .credit{font-size:9pt;line-height:1.5}.locator{font-weight:400}svg{max-height:115mm}.cover.portrait .coverpic{height:145mm;left:0;right:0;background:white}.cover.portrait .coverpic img{object-position:center} .source-tail{break-inside:avoid} .credit-head{font: bold 10.5pt/1.3 'Noto Sans CJK SC',sans-serif;margin:3.0mm 0 1mm} .credit{margin-bottom:0}
'''.replace('HEADER',header.replace('"',"'")).replace('ACCENT',ac).replace('FILL',tint(ac))
def mk_md(D,l):
    title=tr(D['title'],l);out=[f'# {title}','',('作者：Weltin Shao' if l=='zh' else 'Author: Weltin Shao'),('关键词：' if l=='zh' else 'Keywords: ')+('、' if l=='zh' else '; ').join(tr(D['keywords'],l)),('数据截止日期：2026年12月24日' if l=='zh' else 'Data cutoff: December 24, 2026'),'']
    for i,s in enumerate(D['sections'],1):
        out.extend([f"## {i:02d} {tr(s['title'],l)}",''])
        for k,v in seq(s,l):
            if k=='p':out.extend([str(v),'']);continue
            out.extend(['### '+str(tr(v['title'],l)),('单位：' if l=='zh' else 'Unit: ')+str(tr(v['unit'],l)),''])
            cs=tr(v['columns'],l);rw=tr(v['rows'],l)
            line=lambda row:'| '+' | '.join(str(z).replace('|','\\|') for z in row)+' |'
            out.extend([line(cs),line(['---']*len(cs)),*map(line,rw),'',('资料来源：' if l=='zh' else 'Source: ')+tr(v['source'],l),''])
    out+=['## '+('研究范围与说明' if l=='zh' else 'Scope and assumptions'),'',tr(D['scope'],l),'','## '+('资料来源' if l=='zh' else 'Sources'),'']
    for s in D['sources']:
        out+=[f"[{s['id']}] {s['org']}. [{tr(s['title'],l)}]({s['url']}). {s['date']}. {tr(s['locator'],l)}.",'']
    C=D['cover'];out+=['## '+('图片来源' if l=='zh' else 'Image credit'),'',f"{tr(C['description'],l)}. [{C['author']}]({C['source_url']}) · [{C['license']}]({C['license_url']}).",('封面仅等比缩放；图片沿用原许可。' if l=='zh' else 'Scaled proportionally for print; the original image licence applies.')]
    return '\n'.join(out)+'\n'
def render(D,l,stem,base,output):
    zh=l=='zh';t=lambda key:tr(D[key],l)
    header=('行业研究报告 / ' if zh else 'Industry research report / ')+t('sector')
    ac=palette(D)
    if not re.fullmatch('#[a-fA-F0-9]{6}',ac):ac='#536C78'
    with Image.open(base/D['cover']['file']) as cv: portrait=cv.height>cv.width
    klass='cover portrait' if portrait else 'cover'
    kw=' · '.join('<span class="kw">'+esc(x)+'</span>' for x in t('keywords'))
    parts=['<!doctype html><html lang="'+l+'"><meta charset="UTF-8"><title>'+esc(t('title'))+'</title><meta name="author" content="Weltin Shao"><style>'+style(ac,header,l)+(' .append{break-before:page;}' if zh and stem=='power-semiconductors' else '')+'</style><body>',
           '<div class="'+klass+'"><div class="masthead">'+esc(header)+'</div><h1>'+esc(t('title'))+'</h1><div class="author">'+('作者：Weltin Shao' if zh else 'Author: Weltin Shao')+'</div><div class="keywords">'+('关键词：' if zh else 'Keywords: ')+kw+'</div><div class="coverpic"><img src="assets/cover-print.jpg"></div><div class="cutoff">'+('数据截止日期：2026年12月24日' if zh else 'Data cutoff: December 24, 2026')+'</div></div>']
    for i,s in enumerate(D['sections'],1):
        parts+=['<section><h2>'+f'{i:02d}  '+esc(tr(s['title'],l))+'</h2>']
        for k,v in seq(s,l):parts+=[('<p>'+refs(v)+'</p>') if k=='p' else exp_html(v,l,ac)]
        parts+=['</section>']
    parts+=['<section class="append"><h2>'+('研究范围与说明' if zh else 'Scope and assumptions')+'</h2><p>'+refs(t('scope'))+'</p></section><section><h2>'+('资料来源' if zh else 'Sources')+'</h2>']
    for s in D['sources']:
        split='。' if zh else '. '
        if s is D['sources'][-2]:parts+=['<div class="source-tail">']
        parts+=['<p class="source" id="src-'+str(s['id'])+'"><b>['+str(s['id'])+'] '+esc(s['org'])+'</b> · <a href="'+esc(s['url'])+'">'+esc(tr(s['title'],l))+'</a>'+split+esc(s['date'])+' · '+esc(tr(s['locator'],l))+'</p>']
    c=D['cover'];parts+=['<div class="credit-head">'+('图片来源' if zh else 'Image credit')+'</div><p class="credit">'+esc(tr(c['description'],l))+' · <a href="'+esc(c['source_url'])+'">'+esc(c['author'])+'</a> · <a href="'+esc(c['license_url'])+'">'+esc(c['license'])+'</a> · '+('封面仅作等比缩放，图片沿用原许可。' if zh else 'Scaled proportionally; the original image licence applies.')+'</p></div></section></body></html>']
    txt=''.join(parts);(base/(stem+'-'+l+'.html')).write_text(txt)
    doc=HTML(string=txt,base_url=str(base)+'/').render()
    doc.write_pdf(output/(stem+'-report-'+l+'.pdf'),pdf_tags=True)
    return len(doc.pages)
def make_xlsx(D,base,stem):
    wb=Workbook();ws=wb.active;ws.title='Guide';ac=palette(D).lstrip('#');light=tint('#'+ac).lstrip('#')
    ws.append(['Weltin Research | 研究工作簿',tr(D['title'],'zh')]);ws.append(['研究日期','2026-12-24']);ws.append(['阅读顺序','先查 Sources 中的文书和页码，再看 Exhibits 对照报告；各模型表的数值可编辑。']);ws.append(['范围',tr(D['scope'],'zh')]);ws.append(['Guide','Public sources and author scenarios are separately labelled. Recalculate after editing inputs.'])
    for sh in D['workbook']:
        nm=sh['name'];assert len(nm)<=31 and nm not in wb.sheetnames
        tab=wb.create_sheet(nm)
        for row in sh['rows']:tab.append(row)
    tab=wb.create_sheet('Sources');tab.append(['编号 ID','披露机构','资料名称','公开日期','原始链接 URL','页码/章节','English title','Page or section'])
    for s in D['sources']:
        tab.append([s['id'],s['org'],tr(s['title'],'zh'),s['date'],s['url'],tr(s['locator'],'zh'),tr(s['title'],'en'),tr(s['locator'],'en')]);tab.cell(tab.max_row,5).hyperlink=s['url']
    tab=wb.create_sheet('Exhibits');tab.append(['章节','展品标题','资料来源','单位','数据行','标签/列与值'])
    for k,s in enumerate(D['sections'],1):
        for e in s['exhibits']:
            cs=tr(e['columns'],'zh')
            for i,row in enumerate(tr(e['rows'],'zh'),1):tab.append([k,tr(e['title'],'zh'),tr(e['source'],'zh'),tr(e['unit'],'zh'),i,'；'.join(f'{c}：{v}' for c,v in zip(cs,row))])
    lenv=lambda s:sum(2 if ord(j)>255 else 1 for j in str(s))
    for w in wb:
        w.sheet_view.showGridLines=False; w.freeze_panes='B2';w.sheet_properties.pageSetUpPr.fitToPage=True;w.page_setup.orientation='landscape';w.page_setup.fitToWidth=1;w.page_setup.fitToHeight=0;w.print_title_rows='1:1';w.sheet_properties.tabColor=ac
        for j in range(1,w.max_column+1):
            sizes=[lenv(w.cell(i,j).value or '') for i in range(1,min(w.max_row,100)+1) if w.cell(i,j).data_type!='f']
            ww=min(70,max(13, max(sizes or [12])+1));w.column_dimensions[get_column_letter(j)].width=ww
        for i,row in enumerate(w.iter_rows(),1):
            height=1
            for c in row:
                text=c.value or '';wid=w.column_dimensions[c.column_letter].width
                height=max(height,1+(lenv(text)//max(10,wid-2)) if c.data_type!='f' else 1)
                c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='left' if isinstance(text,str) and c.data_type!='f' else 'right')
                c.font=Font(name="Noto Sans CJK SC",size=10,color=('FFFFFF' if i==1 else '174D76' if isinstance(text,(float,int)) else '000000'),bold=i==1)
                c.fill=PatternFill('solid',fgColor=ac if i==1 else (light if i%2==0 else 'FFFFFF')); c.border=Border(bottom=Side(style='hair',color='BAC6C2'))
                if c.data_type=='f':c.number_format='#,##0.0000;[Red](#,##0.0000);0'
                if c.hyperlink:c.font=Font(name="Noto Sans CJK SC",size=10,color="134E7A",underline='single')
            w.row_dimensions[i].height=min(210,max(25,int(height)*14+6))
    wb.save(base/'output'/(stem+'-model.xlsx'))
def build(src,lang):
    D=json.loads(src.read_text());stem=slugify(D['slug']);base=src.parent;out=base/'output';out.mkdir(exist_ok=True);(base/'assets').mkdir(exist_ok=True);(base/'data').mkdir(exist_ok=True)
    imgpath=base/D['cover']['file']
    im=ImageOps.exif_transpose(Image.open(imgpath)).convert('RGB');im.thumbnail((1750,1400));im.save(base/'assets'/'cover-print.jpg',quality=88,optimize=True)
    for l in (['zh','en'] if lang=='both' else [lang]):
        (base/('README.md' if l=='zh' else 'README.en.md')).write_text(mk_md(D,l))
        n=render(D,l,stem,base,out);print(stem,l,n,flush=True)
    make_xlsx(D,base,stem)
    csvw(base/'source_log.csv',[['id','organization','title','date','link','locator']]+[[s['id'],s['org'],tr(s['title'],'zh'),s['date'],s['url'],tr(s['locator'],'zh')] for s in D['sources']])
    for sh in D['workbook']:csvw(base/'data'/(sh['name']+'.csv'),sh['rows'])
    c=D['cover'];csvw(base/'image_attribution.csv',[['placement','original','creator','description','source_page','original_url','licence','licence_url','changes','original_sha256','print_sha256'],['cover',c['file'],c['author'],tr(c['description'],'zh'),c['source_url'],c.get('original_url',c.get('download_url','')),c['license'],c['license_url'],'Proportional resizing, no crop; original licence retained',hashlib.sha256(imgpath.read_bytes()).hexdigest(),hashlib.sha256((base/'assets'/'cover-print.jpg').read_bytes()).hexdigest()]])
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('json',type=Path);a.add_argument('--lang',choices=['zh','en','both'],default='both');p=a.parse_args();build(p.json.resolve(),p.lang)

