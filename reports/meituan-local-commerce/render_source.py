import argparse,html,json,pathlib,re,subprocess,os,sys,urllib.parse
from PIL import Image
# Install the pinned rendering dependencies locally; no global package changes.
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/'.python-deps'))

from xml.sax.saxutils import escape
BASE=pathlib.Path(__file__).resolve().parent

def e(s): return html.escape(str(s),quote=True)
def field(obj,key,lang): return obj.get(key+'_'+lang,obj.get(key,''))
def cite(s,ids):
    out=e(s)
    return re.sub(r'\[(\d+)\]',lambda m:f'<a class="cit" href="#src-{m.group(1)}">[{m.group(1)}]</a>' if int(m.group(1)) in ids else m.group(0),out)
def safe_link(u):
    if urllib.parse.urlsplit(u).scheme not in ('https','http'):raise ValueError('non-http source: '+u)
    return e(u)
def chart_label(value):
    # Use the precision present in the published data; a small nonzero margin must not display as zero.
    from decimal import Decimal
    label = format(Decimal(str(value)), ',f')
    return label.rstrip('0').rstrip('.') if '.' in label else label
def render(d,root,lang):
    zh=lang=='zh'; ids={int(s['id']) for s in d['sources']}; color=d['color']; pale=d.get('pale','#e5e9ed')
    assert re.fullmatch(r'#[\da-fA-F]{6}',color) and re.fullmatch(r'#[\da-fA-F]{6}',pale)
    assert len(d[f'keywords_{lang}'])==6
    title=field(d,'title',lang); industry=field(d,'industry',lang)
    header=('行业研究报告 / ' if zh else 'Industry Research / ')+industry
    date='数据截止日期：2026年12月' if zh else 'Data as of: December 2026'
    author='作者：Weltin Shao' if zh else 'Author: Weltin Shao'
    cover=d.get('cover','');assert cover, 'Missing cover'
    coverpath=(root/cover).resolve();assert coverpath.is_relative_to(root.resolve()) and coverpath.exists(), 'Missing or invalid cover file'
    with Image.open(coverpath) as im: assert min(im.size)>=800, 'Cover resolution too low'
    css=f'''@page {{size:A4; margin:20mm 19mm 17mm 19mm; @top-left {{content:"{header}"; font:8.5pt "Microsoft YaHei", sans-serif; color:#000; vertical-align:middle;}} @bottom-right {{content:counter(page);font:8.5pt "Microsoft YaHei",sans-serif;color:#000;vertical-align:middle;}}}}\n@page cover {{size:A4;margin:16mm 19mm 17mm 19mm;@top-left {{content:none;}}@bottom-right {{content:none;}}}}\n*{{box-sizing:border-box}} html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}} body{{font-family:{'"Microsoft YaHei"' if zh else '"Arial"'},sans-serif;font-size:10.8pt;color:#000;line-height:1.61;margin:0;overflow-wrap:anywhere}}\n.cover{{page:cover;break-after:page;height:262mm;position:relative}}.cover-top{{height:9mm;border-bottom:.4mm solid {color};font-size:10pt}} .cover h1{{font-family:{'"SimSun"' if zh else '"Georgia"'},serif;font-size:{d.get('cover_title_pt_zh',32) if zh else d.get('cover_title_pt_en',34)}pt;line-height:1.25;margin:16mm 0 6mm;letter-spacing:0;break-after:avoid}} .author,.keywords{{font-size:10.2pt;line-height:1.5;margin:0 0 1.5mm;}} .cover-photo{{position:absolute;top:112mm;height:130mm;left:0;right:0;background:{pale};border-top:7mm solid {pale};border-bottom:7mm solid {pale};overflow:hidden}} .cover-photo img{{width:100%;height:100%;object-fit:cover;object-position:center;display:block;}} .cover-date{{position:absolute;bottom:0;left:0;right:0;border-top:.3mm solid {color};padding-top:2.2mm;font-size:9.5pt}}\nh2{{font-family:{'"SimSun"' if zh else '"Georgia"'},serif;font-size:17pt;line-height:1.32;margin:6mm 0 3mm;break-after:avoid}}h2:first-child{{margin-top:0}} p{{margin:0 0 3.7mm;orphans:3;widows:3}}a{{color:#000;text-decoration:none}} .cit{{white-space:nowrap}}\n.exhibit{{border-top:.35mm solid {color};padding-top:2mm;margin:4mm 0 3.6mm;break-inside:avoid;page-break-inside:avoid;}}.exhibit h3{{font-size:11.3pt;line-height:1.42;margin:0 0 1.6mm;}}.unit{{font-size:9pt;font-weight:600;margin:0 0 1mm;}}.source{{font-size:8pt;line-height:1.4;margin:1.5mm 0 0}}table{{border-collapse:collapse;width:100%;font-size:9.3pt;line-height:1.38;table-layout:auto}}th,td{{padding:2.0mm 1.6mm;text-align:left;border-bottom:.18mm solid #a9b0b4;vertical-align:top}}th{{background:{pale};border-bottom:.3mm solid {color};font-weight:bold}}tr{{break-inside:avoid}}thead{{display:table-header-group}}.src{{font-size:9pt;line-height:1.48;margin-bottom:2.1mm;overflow-wrap:anywhere;}} .refs{{break-before:auto;}} .src{{break-inside:avoid;}} .ref-end{{break-inside:avoid;}}.credit{{font-size:8.6pt}}svg{{display:block;width:100%;height:auto;max-height:85mm}} .bar-row{{height:auto;}} .bars{{width:100%;display:grid;gap:2.5mm;padding:2mm 0}}\n'''
    if field(d,'preserve_table_words',lang):css += '.exhibit th,.exhibit td {overflow-wrap:normal;word-break:normal;hyphens:manual}'
    title_lines=field(d,'cover_title_lines',lang)
    if title_lines:
        assert isinstance(title_lines,list) and ''.join(title_lines)==title
        cover_heading='<br>'.join(e(line) for line in title_lines)
    else:cover_heading=e(title)
    cover_html=f'<section class="cover"><div class="cover-top">{e(header)}</div><h1>{cover_heading}</h1><div class="author">{author}</div><div class="keywords">{"关键词：" if zh else "Keywords: "}{e(" · ".join(d[f"keywords_{lang}"]))}</div><div class="cover-photo"><img alt="" src="{e('../'+coverpath.relative_to(root.resolve()).as_posix())}"></div><div class="cover-date">{date}</div></section>'
    body=[cover_html]
    for i,sec in enumerate(d['sections'],1):
        heading=field(sec,'heading',lang)
        body.append(f'<h2>{i:02d} {e(heading)}</h2>')
        for b in sec['blocks']:
            typ=b['type']
            if typ=='p':body.append('<p>'+cite(b[lang],ids)+'</p>');continue
            body.append(f'<div class="exhibit"><h3>{e(field(b,"title",lang))}</h3><div class="unit">{"单位：" if zh else "Unit: "}{e(field(b,"unit",lang))}</div>')
            if typ=='table':
                heads=field(b,'headers',lang);rows=field(b,'rows',lang)
                assert heads and rows and all(len(row)==len(heads) for row in rows), f'Bad table: {b}'
                body.append('<table><thead><tr>'+''.join('<th>'+e(x)+'</th>' for x in heads)+'</tr></thead><tbody>')
                for row in rows:body.append('<tr>'+''.join('<td>'+cite(x,ids)+'</td>' for x in row)+'</tr>')
                body.append('</tbody></table>')
            elif typ=='bars':
                labels=field(b,'labels',lang);vals=b['values'];assert len(labels)==len(vals)>0 and all(isinstance(x,(int,float)) for x in vals)
                vlabels=field(b,'formatted_values',lang) or [chart_label(v) for v in vals]
                # Common scale from zero. Opposite signs stay on opposite sides; values are directly labeled.
                w=720; l=213; r=75; h=32*len(vals)+23; maxv=max([0]+vals);minv=min([0]+vals);span=maxv-minv or 1; minv-=0.05*span if minv<0 else 0; maxv+=0.07*span if maxv>0 else 0;span=maxv-minv or 1; conv=lambda v:l+(v-minv)/span*(w-l-r);zero=conv(0)
                body.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><line x1="{zero}" x2="{zero}" y1="3" y2="{h-17}" stroke="#70777a" stroke-width="1"/>')
                for j,(name,v,val) in enumerate(zip(labels,vals,vlabels)):
                    y=8+j*32;x=conv(v);label_x=max(x,zero)+5 if v>=0 else min(x,zero)-5; anchor='start' if v>=0 else 'end';fill=color if min(vals)>=0 else ('#2d5d92' if v>=0 else '#c87638')
                    body.append(f'<text x="0" y="{y+14}" font-size="13" fill="#000">{e(name)}</text><rect x="{min(x,zero):.2f}" y="{y}" width="{abs(x-zero):.2f}" height="19" fill="{fill}"/><text x="{label_x:.2f}" y="{y+14}" text-anchor="{anchor}" fill="#000" font-size="13">{e(val)}</text>')
                body.append(f'<text x="{zero}" y="{h-2}" text-anchor="middle" font-size="10" fill="#000">0</text></svg>')
            elif typ=='image':
                # Data chart, not decorative graphic. Source required and dimensions bounded.
                ip=(root/b[f'path_{lang}']).resolve();assert str(ip).startswith(str(root.resolve())+'/') and ip.exists();body.append(f'<img src="{e('../'+ip.relative_to(root.resolve()).as_posix())}" style="width:100%;height:auto;max-height:100mm;object-fit:contain">')
            else: raise ValueError('Unknown block type '+typ)
            body.append(f'<p class="source">{"资料来源：" if zh else "Source: "}{cite(field(b,"source",lang),ids)}</p></div>')
    body.append(f'<h2>{"研究范围与说明" if zh else "Scope and methodology"}</h2><p>{cite(field(d,"scope",lang),ids)}</p>')
    body.append(f'<section class="refs"><h2>{"资料来源" if zh else "Sources"}</h2>')
    for idx,src in enumerate(d['sources']):
        if idx==max(0,len(d['sources'])-int(field(d,'keep_trailing_sources',lang) or 1)):body.append('<div class="ref-end">')
        label=f'[{src["id"]}] {src["organization"]}. {src["title"]}. {src["published_date"]}. {src.get("page_or_section","")}';body.append(f'<p class="src" id="src-{src["id"]}">{e(label)}<br/><a href="{safe_link(src["url"])}">{e(src["url"])}</a></p>')
    body.append(f'<h2>{"图片来源" if zh else "Image credit"}</h2><p class="credit">{e(field(d,"cover_credit",lang))}</p></div></section>')
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{e(title)}</title><meta name="author" content="Weltin Shao"><style>{css}</style></head><body>{"".join(body)}</body></html>'



def generate_pdf(language):
 import pymupdf
 from playwright.sync_api import sync_playwright
 r=pathlib.Path(__file__).resolve().parent
 d=json.loads((r/'report.json').read_text(encoding='utf-8-sig'))
 (r/'output').mkdir(exist_ok=True)
 for lang in (['zh','en'] if language=='both' else [language]):
  out=r/'output';f=out/(r.name+'-report-'+lang+'.html');pdf=f.with_suffix('.pdf');doc=render(d,r,lang)
  doc=doc.replace('</style>','h2{break-after:avoid-page} h2+p{break-before:avoid-page} .cover{height:259mm} .exhibit td:first-child,.exhibit th:first-child{max-width:62mm} body{overflow-wrap:break-word} .src,.credit{overflow-wrap:anywhere} </style>')
  # Keep each section as a stable editorial page; references use the same grid.
  doc=doc.replace('</style>','h2:not(:first-child){break-before:page} .refs h2,.ref-end h2{break-before:auto} h2{margin:0 0 4mm} </style>')
  f.write_text(doc,encoding='utf8');pw=sync_playwright().start(); b=pw.chromium.launch(channel='chrome',headless=True,args=['--disable-gpu']);page=b.new_page();page.goto(f.as_uri(),wait_until='load');page.evaluate('document.fonts.ready');page.pdf(path=str(pdf),prefer_css_page_size=True,print_background=True,tagged=True,outline=True);page.close();b.close();pw.stop()
  tmp=out/(r.name+'-tmp.pdf');pd=pymupdf.open(pdf);meta=pd.metadata;meta.update(author='Weltin Shao',title=d['title_'+lang],subject='Weltin Research',keywords='; '.join(d['keywords_'+lang]));pd.set_metadata(meta);pd.save(tmp,deflate=True,garbage=3);pd.close();tmp.replace(pdf)
  chk=pymupdf.open(pdf);print(r.name,lang,len(chk),pdf.stat().st_size,[len(p.get_text().strip()) for p in chk]);print('maxY',max(b[3] for p in chk for b in p.get_text('blocks')))
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--language',choices=['zh','en','both'],default='both')
 generate_pdf(a.parse_args().language)
