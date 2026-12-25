from pathlib import Path
import json,csv,os,shutil,hashlib,subprocess,re
import xlsxwriter
from PIL import Image,ImageOps
from playwright.sync_api import sync_playwright
from html import escape
from datetime import datetime
import pymupdf as fitz
P=Path(__file__).parent; D=json.loads((P/'report.json').read_text(encoding='utf-8'));slug=D['slug'];out=P/'output';out.mkdir(exist_ok=True)
def h(x):return escape(str(x),quote=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(f,x):f.write_text(x,encoding='utf-8')
def dump(f,x):write(f,json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def csvout(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f).writerows(rows)
def ref(x):return re.sub(r'\[(\d+)\]',lambda m:'<a href="#src-'+m[1]+'">['+m[1]+']</a>',h(x))
c=D['cover']
def make_md(l):
    zh=l=='zh';m=['# '+D['title'][l],'',('作者：' if zh else 'Author: ')+'Weltin Shao','',('关键词：' if zh else 'Keywords: ')+(' · '.join(D['keywords'][l])),'','数据截至 2026 年 12 月' if zh else 'Data as of December 2026','']
    for n,s in enumerate(D['sections'],1):
        m+=['## '+str(n).zfill(2)+' '+s['title'][l],'']
        for i,p in enumerate(s['paragraphs'][l],1):
            m += [p,'']
            for e in [x for x in s['exhibits'] if x['after']==i]:
                cc=e['columns'][l];m+=['### '+e['title'][l],'',('单位：' if zh else 'Unit: ')+e['unit'][l],'', '| '+' | '.join(cc)+' |','| '+' | '.join(['---']*len(cc))+' |',*['| '+' | '.join(map(str,r))+' |' for r in e['rows'][l]],'',('资料来源：' if zh else 'Source: ')+e['source'][l],'']
    m+=['## '+('研究范围与说明' if zh else 'Scope and assumptions'),'',D['scope'][l],'','## '+('资料来源' if zh else 'Sources'),'']
    for a in D['sources']:m+=['['+str(a['id'])+'] TSMC. ['+a['title'][l]+']('+a['url']+'). '+a['date']+'. '+a['locator'][l]+'.','']
    m+=['## '+('图片来源' if zh else 'Image credit'),'',c['description'][l]+'. [4300streetcar]('+c['source_url']+') · [CC BY 4.0]('+c['license_url']+'). '+('等比缩放，无裁剪。' if zh else 'Proportionally resized; no crop.'),'']
    write(P/('README.md' if zh else 'README.en.md'),'\n'.join(m))
def bar(e,l):
    rows=e['rows'][l];vals=e['values'];mx=e['scale'];sz=32*len(rows)+28
    parts=[f'<svg viewBox="0 0 650 {sz}" role="img" aria-label="{h(e["title"][l])}" style="display:block;width:100%;height:auto">']
    for i,(row,num) in enumerate(zip(rows,vals)):
        y=32*i+4; k=f'{num:g}'+e.get('suffix','')
        parts.append(f'<text x="0" y="{y+15}" font-size="13">{h(row[0])}</text><rect x="176" y="{y}" width="{410*num/mx:.3f}" height="18" fill="{D["accent"]}"/><text x="{183+410*num/mx:.1f}" y="{y+14}" font-size="13">{h(k)}</text>')
    for t in [0,mx/2,mx]:
        x=176+t/mx*410;parts.append(f'<text x="{x}" y="{sz-4}" text-anchor="middle" font-size="11">{t:g}</text>')
    return ''.join(parts)+'</svg>'
def html(l):
    zh=l=='zh';lang='zh-CN' if zh else 'en';head=('行业研究报告 / 半导体' if zh else 'Industry research report / Semiconductors')
    css='''@page{size:A4;margin:18mm 19mm 17mm;@top-left{content:"HEADER";font:8.4pt Arial,"Microsoft YaHei",sans-serif;color:black}@bottom-right{content:counter(page);font:8.4pt Arial,sans-serif;color:black}}@page:first{@top-left{content:none}@bottom-right{content:none}}*{box-sizing:border-box}html{font:10.6pt/1.62 "Microsoft YaHei",Arial,sans-serif;color:#000;-webkit-print-color-adjust:exact;print-color-adjust:exact}html:lang(en){font:10.8pt/1.55 Arial,sans-serif}body{margin:0}a{color:#000;text-decoration:none}h1,h2{font-family:"Noto Serif CJK SC","SimSun","Source Han Serif SC",Georgia,serif}html:lang(en) h1,html:lang(en) h2{font-family:Georgia,serif}h1{font-size:30pt;line-height:1.22;margin:15mm 0 5mm}h2{font-size:20pt;line-height:1.28;margin:0 0 6mm}h3{font-size:11.4pt;line-height:1.45;margin:0 0 1.1mm}p{margin:0 0 4mm;widows:2;orphans:2}.cover{height:250mm;position:relative;break-after:page}.coverhead{font-size:9pt;letter-spacing:.06em;border-bottom:1.1pt solid ACC;padding-bottom:3mm}.author,.keywords{font-size:9.5pt}.keywords{margin-top:2mm}.photo{position:absolute;bottom:14mm;width:100%;height:125mm;display:block;object-fit:contain;background:#f2ebe4}.cutoff{position:absolute;bottom:0;border-top:1pt solid ACC;width:100%;font-size:9.5pt;padding-top:2mm}.paper{break-before:page}figure{margin:3.5mm 0 5mm;break-inside:avoid;border-top:1.2pt solid ACC;padding-top:2mm}.unit,.source{font-size:9pt;line-height:1.45}.unit{margin-bottom:2mm}.source{margin-top:2mm}table{border-collapse:collapse;width:100%;font-size:9.6pt;line-height:1.36}th,td{padding:2mm 1.5mm;border-bottom:.45pt solid #c6b8a9;text-align:left;vertical-align:top}th{background:#efe8e0}table.data th:not(:first-child),table.data td:not(:first-child){text-align:right;font-variant-numeric:tabular-nums}tbody tr:last-child td{border-bottom:.8pt solid ACC}svg text{fill:black;font-family:Arial,"Microsoft YaHei",sans-serif}.src{font-size:9.2pt;line-height:1.5;margin-bottom:2.2mm}.scope h2:not(:first-child){margin-top:5mm}'''.replace('ACC',D['accent']).replace('HEADER',head)
    outp=[f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="author" content="Weltin Shao"><title>{h(D["title"][l])}</title><style>{css}</style><body>']
    outp+=[f'<div class="cover"><div class="coverhead">{head}</div><h1>{h(D["title"][l])}</h1><div class="author">'+('作者：' if zh else 'Author: ')+'Weltin Shao</div><div class="keywords">'+('关键词：' if zh else 'Keywords: ')+' · '.join(map(h,D['keywords'][l]))+'</div><img class="photo" src="assets/cover-photo.jpg" alt="'+h(c['description'][l])+'"><div class="cutoff">'+('数据截至 2026 年 12 月' if zh else 'Data as of December 2026')+'</div></div>']
    for n,s in enumerate(D['sections'],1):
        outp+=['<section class="paper"><h2>'+str(n).zfill(2)+'　'+h(s['title'][l])+'</h2>']
        for ix,pa in enumerate(s['paragraphs'][l],1):
            outp+=['<p>'+ref(pa)+'</p>']
            for e in [x for x in s['exhibits'] if x['after']==ix]:
                outp+=['<figure><h3>'+h(e['title'][l])+'</h3><div class="unit">'+('单位：' if zh else 'Unit: ')+h(e['unit'][l])+'</div>']
                if e.get('kind')=='bar':outp+=[bar(e,l)]
                else:outp+=['<table class="'+('' if n==4 else 'data')+'"><thead><tr>'+''.join('<th>'+h(x)+'</th>' for x in e['columns'][l])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+h(x)+'</td>' for x in row)+'</tr>' for row in e['rows'][l])+'</tbody></table>']
                outp+=['<div class="source">'+('资料来源：' if zh else 'Source: ')+ref(e['source'][l])+'</div></figure>']
        outp+=['</section>']
    outp+=['<section class="paper scope"><h2>'+('研究范围与说明' if zh else 'Scope and assumptions')+'</h2><p>'+ref(D['scope'][l])+'</p><h2>'+('资料来源' if zh else 'Sources')+'</h2>']
    for s in D['sources']:outp+=['<p class="src" id="src-'+str(s['id'])+'"><a href="'+h(s['url'])+'"><b>['+str(s['id'])+'] TSMC · '+h(s['title'][l])+'</b></a> · '+s['date']+' · '+h(s['locator'][l])+'</p>']
    outp+=['<h2>'+('图片来源' if zh else 'Image credit')+'</h2><p class="src">'+h(c['description'][l])+'. <a href="'+h(c['source_url'])+'">4300streetcar</a> · <a href="'+c['license_url']+'">CC BY 4.0</a>. '+('等比缩放，无裁剪。' if zh else 'Proportionally resized; no crop.')+'</p></section></body></html>']
    return ''.join(outp)
def build_pdfs():
    with sync_playwright() as pw:
        chrome=next((s for s in (os.environ.get('CHROME_EXECUTABLE'),r'C:\Program Files\Google\Chrome\Application\chrome.exe',shutil.which('google-chrome'),shutil.which('chromium')) if s and Path(s).is_file()),None)
        br=pw.chromium.launch(headless=True,**({'executable_path':chrome} if chrome else {}))
        for l in ['zh','en']:
            page=br.new_page();f=P/(slug+'-'+l+'.html');write(f,html(l));page.goto(f.as_uri(),wait_until='load');page.evaluate('document.fonts.ready');p=out/(slug+'-report-'+l+'.pdf');page.pdf(path=str(p),prefer_css_page_size=True,print_background=True,tagged=True);page.close()
            with fitz.open(p) as doc:
                mt=doc.metadata;mt.update(author='Weltin Shao',title=D['title'][l],subject='Independent industry research');doc.set_metadata(mt);doc.saveIncr()
        br.close()
def build_workbook():
    X=xlsxwriter.Workbook(out/(slug+'-model.xlsx'));X.set_properties({'title':D['title']['en'],'author':'Weltin Shao','subject':'Data as of December 2026'})
    top=X.add_format({'bold':True,'bg_color':'#EDDFCC','text_wrap':True,'border':1,'border_color':'#BAA894','valign':'vcenter'})
    tx=X.add_format({'text_wrap':True,'valign':'vcenter'});fnum=X.add_format({'num_format':'#,##0.000;[Red](#,##0.000);0','valign':'vcenter','font_color':'#245979'});fval=X.add_format({'num_format':'#,##0.000;[Red](#,##0.000);0','valign':'vcenter','bold':True})
    sheets={}
    def ws(n,headers,widths):
        sh=X.add_worksheet(n);sh.hide_gridlines(2);sh.freeze_panes(1,1);sh.set_tab_color('#83532C')
        for j,v in enumerate(headers):sh.write(0,j,v,top);sh.set_column(j,j,widths[j])
        sh.set_row(0,32);sheets[n]=sh;return sh
    def put(sh,row):
        i=sh.dim_rowmax+1
        for j,x in enumerate(row):
            if isinstance(x,tuple):sh.write_formula(i,j,x[0],fval,x[1])
            elif isinstance(x,(int,float)):sh.write_number(i,j,x,fnum)
            else:sh.write(i,j,x,tx)
        sh.set_row(i,27)
    w=ws('Guide',['Weltin Research','阅读指引 / Reader guide'],[30,100])
    for row in [('作者 / Author','Weltin Shao'),('数据截至 / Data as of','2026 年 12 月 / December 2026'),('研究范围 / Scope','台积电合并经营 / TSMC consolidated operations'),('使用方法 / How to use','蓝色数字为披露输入；粗体为公式。情景可编辑。Inputs are blue; formulas are bold. Scenario assumptions can be edited.'),('币种 / Currencies','合并账目用新台币；预算和营收指引用原报美元。Guidance converts at its stated NT$/US$ assumption, not a spot quote.'),('资料 / Sources','每张表指向编号来源。Source numbers link model inputs to public records on the Sources tab.'),('实际资料核查 / Evidence checked','2026-12-25; latest quarterly results 2026-09-30; monthly revenue through 2026-11.')]:put(w,row)
    def calc(form,val):return ('='+form,val)
    w=ws('Operations',['项目 / Metric','2025 Q3','2026 Q2','2026 Q3','QoQ %','YoY %','Unit / source'],[39,17,17,17,16,16,37])
    for i,(title,ns,unit) in enumerate([
      ('合并营收 / Net revenue',[989.92,1270.38,1494.24],'NT$ bn [1] p.1'),('出货 / Shipment',[4085,4336,4476],'000 12-inch equiv. wafers [1] p.1'),('毛利 / Gross profit',[588.54,860.31,992.38],'NT$ bn [1] p.1'),('经营利润 / Operating profit',[500.69,766.60,876.45],'NT$ bn [1] p.1'),('经营现金 / Operating cash',[426.83,783.36,919.77],'NT$ bn [1] p.5'),('资本开支 / Capex outflow',[287.45,496.00,443.21],'NT$ bn [1] p.5')],2):
        put(w,[title,*ns,calc(f'(D{i}/C{i}-1)*100',(ns[2]/ns[1]-1)*100),calc(f'(D{i}/B{i}-1)*100',(ns[2]/ns[0]-1)*100),unit])
    for n,title,rule,vals,unit in [(8,'自由现金流 / FCF','{c}6-{c}7',[139.38,287.36,476.56],'NT$ bn'),(9,'毛利率 / Gross margin','{c}4/{c}2*100',[588.54/989.92*100,860.31/1270.38*100,992.38/1494.24*100],'%'),(10,'经营利润率 / Operating margin','{c}5/{c}2*100',[500.69/989.92*100,766.60/1270.38*100,876.45/1494.24*100],'%'),(11,'自由现金流率 / FCF margin','{c}8/{c}2*100',[139.38/989.92*100,287.36/1270.38*100,476.56/1494.24*100],'%')]:put(w,[title,*[calc(rule.format(c=cc),vv) for cc,vv in zip('BCD',vals)],'','',unit+' | calculated'])
    w=ws('Mix',['制程 / Node','2025 Q3','2026 Q2','2026 Q3','QoQ (pp)','YoY (pp)','分母 / Denominator'],[37,16,16,16,16,16,42])
    mix=[[0,3,8],[23,30,33],[37,33,28],[14,11,10]]; 
    for i,(lab,ns) in enumerate(zip(['2nm','3nm','5nm','7nm'],mix),2):put(w,[lab,*ns,calc(f'D{i}-C{i}',ns[2]-ns[1]),calc(f'D{i}-B{i}',ns[2]-ns[0]),'Share of wafer revenue, % [1] p.2'])
    for i,lab,form,vals in [(6,'≤7nm','SUM({c}2:{c}5)',[74,77,79]),(7,'2nm + 3nm','{c}2+{c}3',[23,33,41]),(8,'5nm + 7nm','{c}4+{c}5',[51,44,38]),(9,'其他 / Other','100-{c}6',[26,23,21])]:put(w,[lab,*[calc(form.format(c=cc),v) for cc,v in zip('BCD',vals)],calc(f'D{i}-C{i}',vals[2]-vals[1]),calc(f'D{i}-B{i}',vals[2]-vals[0]),'Share of wafer revenue, %; calculated'])
    for i,(lab,vals) in enumerate([('高性能计算 / HPC',[57,66,68]),('智能手机 / Smartphone',[30,22,21]),('物联网 / IoT',[5,5,4]),('汽车 / Automotive',[5,4,4]),('消费电子 / DCE',[1,1,1]),('其他平台 / Other platforms',[2,2,2]),('北美客户 / North America',[76,78,79])],10):put(w,[lab,*vals,calc(f'D{i}-C{i}',vals[2]-vals[1]),calc(f'D{i}-B{i}',vals[2]-vals[0]),'Share of consolidated revenue, % [1] p.2'])
    w=ws('Cash_bridge',['项目 / Driver','NT$ bn','占增量 / %','来源或定义 / Basis'],[50,19,19,68])
    for row in [('经营现金增加 / Operating cash increase',calc('Operations!D6-Operations!C6',136.41),calc('B2/B4*100',136.41/189.2*100),'Change in cash from operations'),('投资现金节省 / Lower capex cash outlay',calc('Operations!C7-Operations!D7',52.79),calc('B3/B4*100',52.79/189.2*100),'Q2 capex minus Q3 capex'),('自由现金流增量 / FCF increase',calc('SUM(B2:B3)',189.2),calc('SUM(C2:C3)',100),'Sum of operating cash change and investment cash saving'),('核对差异 / Difference',calc('B4-(Operations!D8-Operations!C8)',0),'','Should equal zero, apart from machine precision')]:put(w,row)
    w=ws('Capital_budget',['项目 / Measure','金额 / US$ bn','来源及性质 / Basis'],[45,23,88])
    for lab,val,desc in [('2026 Q1',11.10,'Actual [1] p.5'),('2026 Q2',15.70,'Actual [1] p.5'),('2026 Q3',13.84,'Actual [1] p.5'),('1–9月 / Nine months',calc('SUM(B2:B4)',40.64),'Sum of three quarters; ties to disclosed YTD'),('全年预算下限 / FY low',60,'Management budget [2] p.4, 15 Oct'),('全年预算上限 / FY high',64,'Management budget [2] p.4, 15 Oct'),('Q4所需下限 / Implied Q4 low',calc('B6-B5',19.36),'Budget less actual spend to 30 Sep; not actual Q4'),('Q4所需上限 / Implied Q4 high',calc('B7-B5',23.36),'Budget less actual spend to 30 Sep; not actual Q4'),('董事会核准 / Board authorisation',40.92670,'November appropriation [4]; cannot be added to yearly capex'),('得州投资估计 / Texas project estimate',22.6,'December multi-year project estimate [7]; not 2026 actual')]:put(w,[lab,val,desc])
    w=ws('Revenue_scenario',['情景 / Scenario','Low','Mid','High','单位及来源 / Basis'],[50,16,16,16,69])
    for r,row in enumerate([['第四季度营收指引 / Q4 revenue guidance',52.3,calc('(B2+D2)/2',53.3),54.3,'US$ bn [3], 15 October; midpoint is calculated'],['指引汇率 / Guidance exchange rate',31.8,calc('B3',31.8),calc('B3',31.8),'NT$ per US$; management Q4 assumption [3]'],['10月已实现 / October actual',586.890,calc('B4',586.890),calc('B4',586.890),'NT$ bn [5], monthly report; original NT$ million ÷ 1,000'],['11月已实现 / November actual',561.907,calc('B5',561.907),calc('B5',561.907),'NT$ bn [5], same scope'],['季度指引折算 / Q4 guidance in local currency',*[calc(f'{c}2*{c}3',v*31.8) for c,v in zip('BCD',[52.3,53.3,54.3])],'NT$ bn, computed at guidance FX'],['12月所需营收 / December required',*[calc(f'{c}6-{c}4-{c}5',v) for c,v in zip('BCD',[514.343,546.143,577.943])],'NT$ bn; scenario, not observed revenue'],['相对11月 / Versus November',*[calc(f'({c}7/{c}5-1)*100',(v/561.907-1)*100) for c,v in zip('BCD',[514.343,546.143,577.943])],'Percent, calculated'],['假设汇率变动 / FX sensitivity assumption',.1,calc('B9',.1),calc('B9',.1),'NT$ per US$; illustrative step'],['12月所需营收变动 / Effect on required sales',*[calc(f'{c}2*{c}9',v*.1) for c,v in zip('BCD',[52.3,53.3,54.3])],'NT$ bn for stated FX step, all else unchanged']],2):put(w,row)
    w=ws('Monthly',['期间 / Period','2025 (NT$ mn)','2026 (NT$ mn)','YoY (%)','来源 / Source'],[34,23,23,20,45])
    for i,a,b,v in [(2,'Nov',343614,561907),(3,'Jan–Nov',3474051,5047524)]:put(w,[a,b,v,calc(f'(C{i}/B{i}-1)*100',(v/b-1)*100),'[5] consolidated monthly report'])
    w=ws('Sources',['ID','标题 / Title','发布日期 / Date','链接 / URL','页码或章节 / Locator'],[8,54,19,76,82])
    for s in D['sources']: put(w,[s['id'],s['title']['en'],s['date'],s['url'],s['locator']['en']]); w.write_url(w.dim_rowmax,3,s['url'],None,'TSMC | '+s['title']['en'])
    X.close()
def main():
    for l in ['zh','en']:make_md(l)
    build_pdfs();build_workbook()
    csvout(P/'source_log.csv',[['id','organization','title_zh','title_en','published_date','accessed_date','url','page_or_section','type']]+[[s['id'],'TSMC',s['title']['zh'],s['title']['en'],s['date'],'2026-12-25',s['url'],s['locator']['en'],'Company primary disclosure'] for s in D['sources']])
    rows=[['section','exhibit','unit','metric', 'period_or_column','value','source']]
    for s in D['sections']:
        for e in s['exhibits']:
            for r in e['rows']['en']:
                for label,v in zip(e['columns']['en'][1:],r[1:]):rows.append([s['title']['en'],e['title']['en'],e['unit']['en'],r[0],label,v,e['source']['en']])
    csvout(P/'data'/'exhibits.csv',rows)
if __name__=='__main__':main()
