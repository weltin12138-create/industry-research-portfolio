# -*- coding: utf-8 -*-
"""Printable, single-column V4 report, based on the accepted TSMC company-study typography.
This script reads Excel nowhere. The supplied frozen workbook is passed through byte for byte.
Usage: python build.py [--data report.json] [--out ../reports] [--langs zh en]
"""
from pathlib import Path
from html import escape
import sys, os, json, re, argparse, shutil 
from playwright.sync_api import sync_playwright
import pymupdf as fitz
BASE=Path(__file__).resolve().parent
LANG=("zh","en")
from chart_svg import render as render_chart
ANALYSIS=json.loads((BASE/"charts.json").read_text(encoding="utf-8-sig")) if (BASE/"charts.json").exists() else []
def plot_figure(c,l):
    zh=l=='zh'
    return '<figure class="standalone-chart" id="fig-'+c['id']+'"><h3>'+h(c['title'][l])+'</h3><div class="unit">'+('单位：' if zh else 'Units: ')+h(c['unit'][l])+'</div>'+render_chart(c,l)+'<figcaption class="source">'+format_source(c['source'][l],zh)+'</figcaption></figure>'

def local(o,l):
    if isinstance(o,dict):return o.get(l,"")
    return o
def h(x):return escape(str(x),quote=True)
def ref(s):
    return re.sub(r"\[(\d+)\]",lambda m:f'<a href="#s{m[1]}">[{m[1]}]</a>',h(s)).replace("\n","<br>")
def as_list(v):
    return [] if v in (None,"") else v if isinstance(v,list) else [v]
def is_num(s):
    return re.match(r"^(?:[$€£¥≈<>≤≥~＋－−+\-]|US\$|USD\s*)?\s*\d[\d,.\s]*(?:%|％|x|×|年|台|例|亿|万|k|m|bn|pp)?(?:\s*[\(（][^()（）]*[)）])?$",str(s).strip(),re.I) is not None or str(s).strip() in {"—","–","-"}
def to_table(e,l):
    cols=local(e["columns"],l); rows=local(e["rows"],l)
    if not cols or not rows: raise ValueError(f"Missing tabular data in {e['title']}")
    if any(len(r)!=len(cols) for r in rows):raise ValueError(f"Non-rectangular table: {e['title']}")
    numeric=[i>0 and sum(is_num(r[i]) for r in rows)/len(rows)>=0.67 for i in range(len(cols))]
    def cells(typ,row):
        result=[]
        for i,v in enumerate(row):
            klass="numeric" if numeric[i] else "text"
            result.append(f'<{typ} class="{klass}"'+(' scope="col"' if typ=='th' else '')+'>'+ref(v)+f'</{typ}>')
        return ''.join(result)
    return '<table><thead><tr>'+cells("th",cols)+'</tr></thead><tbody>'+''.join('<tr>'+cells("td",row)+'</tr>' for row in rows)+'</tbody></table>'

def format_source(s,zh):
    return ("资料来源：" if zh else "Source: ")+ref(re.sub(r"^(?:资料来源|来源|Sources?)\s*[：:]\s*","",str(s),flags=re.I))
def credit(l):
    title='New Da Vinci Xi.jpg'
    img='<a href="https://commons.wikimedia.org/wiki/File:New_Da_Vinci_Xi.jpg">'+title+'</a>'
    lic='<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>'
    return ('封面照片：Alvarogarciamd，'+img+'，2018年9月29日。'+lic+' 授权；图片等比缩小、压缩保存，未裁剪，沿用原许可。' if l=="zh" else f'Cover photograph: Alvarogarciamd, {img}, 29 September 2018. Licensed under {lic}; proportionally resized and JPEG-compressed, without cropping. The image retains its original license.')
def html(d,l,style):
    zh=l=="zh"; lang="zh-CN" if zh else "en"; hd="行业研究报告 / 医疗科技" if zh else "Industry research report / Medical technology"
    title=local(d["title"],l); keys=local(d["keywords"],l)
    if len(keys)!=6:raise ValueError(f'Expected six keywords ({l}): {keys}')
    A=[f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="author" content="Weltin Shao"><title>{h(title)}</title><style>{style.replace("__HEADER__",hd)}</style></head><body><main>']
    A.append(f'<section class="cover"><div class="coverhead">{hd}</div><h1>{h(title)}</h1><div class="author">'+('作者：' if zh else 'Author: ')+'Weltin Shao</div><div class="keywords">'+('关键词：' if zh else 'Keywords: ')+(' · '.join('<span class="key">'+h(k)+'</span>' for k in keys))+'</div><img class="photo" src="assets/da-vinci-xi-cover.jpg" alt="'+('达芬奇 Xi 手术机器人' if zh else 'A da Vinci Xi surgical system')+'"><div class="cutoff">'+('数据截至 2026 年 12 月' if zh else 'Data as of December 2026')+'</div></section>')
    for n,s in enumerate(d["sections"],1):
        A += [f'<section class="paper {("flow" if n==9 else "")}" id="chapter-{n}"><h2><span class="chno">{n:02}</span>{h(local(s["title"],l))}</h2>']
        paragraphs=local(s["paragraphs"],l);exhibits=s.get("exhibits",[])
        for e in exhibits:
            if e["after"] not in range(1,len(paragraphs)+1): raise ValueError(f"Invalid exhibit placement: {e}")
        for ix,p in enumerate(paragraphs,1):
            A.append('<p>'+ref(p)+'</p>')
            for e in (x for x in exhibits if x["after"]==ix):
                un=re.sub(r"^(?:单位|Units?)\s*[：:]\s*","",str(local(e["unit"],l)),flags=re.I)
                A.append('<figure><h3>'+h(local(e["title"],l))+'</h3><div class="unit">'+('单位：' if zh else 'Units: ')+h(un)+'</div>'+to_table(e,l)+'<figcaption class="source">'+format_source(local(e['source'],l),zh)+'</figcaption></figure>')
        for c in (x for x in ANALYSIS if x['section']==n):A.append(plot_figure(c,l))
        A.append('</section>')
        if n==7:
            A.append('<section class="paper analysis-page"><h2>'+('设备需求的情景与敏感性' if zh else 'Demand scenarios and sensitivity')+'</h2>')
            for c in (x for x in ANALYSIS if x['section']=='analysis'):A.append(plot_figure(c,l))
            A.append('</section>')
    A.append('<section class="paper scope"><h2>'+('研究范围与说明' if zh else 'Scope and assumptions')+'</h2>')
    for p in as_list(local(d["scope"],l)):A.append('<p>'+ref(p)+'</p>')
    A+=['<h2>'+('资料来源' if zh else 'Sources')+'</h2>']
    for s in d["sources"]:
        k=s["id"]; title=local(s["title"],l); date=local(s.get("date",""),l);loc=local(s.get("locator",""),l);url=s["url"]
        meta=" · ".join(h(v) for v in [date,loc] if v)
        A.append(f'<p class="src" id="s{k}"><span class="refid">[{k}]</span><b><a href="{h(url)}">{h(title)}</a></b>'+(" · "+meta if meta else "")+'</p>')
    A += ['<h2>'+('图片来源' if zh else 'Image credit')+'</h2><p class="credit">'+credit(l)+'</p></section></main></body></html>']
    return ''.join(A)
def main():
    a=argparse.ArgumentParser();a.add_argument("--data",type=Path,default=BASE/"report.json");a.add_argument("--out",type=Path,default=BASE.parent/"reports");a.add_argument("--langs",nargs="+",choices=LANG,default=LANG);args=a.parse_args()
    d=json.loads(args.data.read_text(encoding="utf-8-sig"));style=(BASE/"layout.css").read_text(encoding="utf-8-sig")
    if 'zh' in args.langs:
        from prepare_font import prepare
        prepare(d,BASE)
    args.out.mkdir(exist_ok=True,parents=True)
    with sync_playwright() as pw:
        chrome=next((x for x in (os.environ.get("CHROME_EXECUTABLE"),r"C:\Program Files\Google\Chrome\Application\chrome.exe",shutil.which("chromium"),shutil.which("google-chrome")) if x and Path(x).is_file()),None)
        br=pw.chromium.launch(headless=True,**({"executable_path":chrome} if chrome else {}))
        for l in args.langs:
            f=BASE/("report-"+l+".html");f.write_text(html(d,l,style),encoding="utf-8")
            p=br.new_page(); p.goto(f.as_uri(),wait_until="load");p.evaluate("document.fonts.ready");p.evaluate("Promise.all(Array.from(document.images).map(i=>i.decode()))")
            assert p.locator("table").count()==sum(len(s.get("exhibits",[])) for s in d["sections"])
            assert p.locator("figure.standalone-chart").count()==len(ANALYSIS)
            bad=p.evaluate("Array.from(document.querySelectorAll('a[href^=\"#\"]')).filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)")
            if bad:raise ValueError(f"Missing source IDs {bad}")
            dest=args.out/("intuitive-da-vinci-us-report-"+l+".pdf");p.emulate_media(media="print");p.pdf(path=str(dest),print_background=True,prefer_css_page_size=True,tagged=True,outline=True); p.close()
            with fitz.open(dest) as doc:
                mt=doc.metadata;mt.update(title=local(d['title'],l),author="Weltin Shao",subject="Independent industry research",keywords="; ".join(local(d["keywords"],l)));doc.set_metadata(mt);doc.saveIncr()
                print(l,len(doc),"pages",dest.stat().st_size,"bytes")
        br.close()
if __name__=="__main__":main()
