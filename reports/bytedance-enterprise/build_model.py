# Rebuild from this file plus report.json: python build_model.py
from pathlib import Path
import csv,json,math,hashlib
from datetime import datetime
import xlsxwriter, openpyxl
root=Path(__file__).resolve().parent
r=json.loads((root/'report.json').read_text()); c=r['slug']=='huawei-consumer'
out=root/'output';out.mkdir(exist_ok=True)
path=out/(r['slug']+'-model.xlsx')
w=xlsxwriter.Workbook(str(path),{'strings_to_urls':False})
w.set_properties({'title':r['title_en'],'author':'Weltin Shao','comments':'Independent company research. Report cutoff 2026-12-25. All scenario inputs are illustrative; set Excel calculation to automatic.'})
w.set_calc_mode('auto')
color=r['color'];headers=w.add_format({'bg_color':color,'font_color':'white','bold':True,'text_wrap':True,'valign':'vcenter'})
static=w.add_format({'font_color':'#111111','num_format':'#,##0.0000;[Red](#,##0.0000);0'})
inputf=w.add_format({'font_color':'#164E72','bg_color':'#E2EFF6','num_format':'#,##0.0000;[Red](#,##0.0000);0'})
derived=w.add_format({'font_color':'#111111','bg_color':'#F2F4F1','num_format':'#,##0.0000;[Red](#,##0.0000);0'})
notes=w.add_format({'font_color':'#111111','text_wrap':True,'valign':'top'})
report_sources=r['sources']
s=w.add_worksheet('Readme');s.set_column('A:A',26);s.set_column('B:B',99);s.write_row(0,0,['Weltin Research','模型阅读说明 / Model guide'],headers)
for i,(a,b) in enumerate([('公司研究 / Research',r['title_zh']+' | '+r['title_en']),('作者与取数日 / Author & cutoff','Weltin Shao · 2026-12-25'),('实际 / Actuals','Facts 表中的值使用原始披露单位。所有计数下限均有“>”标识，不视为精确数据。Facts preserves original units. Lower bounds are labelled in the notes.'),('情景 / Scenarios','蓝底为可编辑假设，灰底为公式；情景并非预算、报价或已实现结果。Blue cells: editable assumptions. Grey cells: formulas; scenarios are not forecasts, fee quotes or reported results.'),('单位 / Units','Facts 值为原披露单位，不同于部分中文图表以亿元表示。百分比小数表示，例如0.77 = 77%；方舟为人民币，软件合同标价为美元，商家投放为新元。No currency conversion. Mainland model costs in CNY, international software list prices in USD, merchant scenarios in SGD.'),('来源 / Sources','逐项来源见 Sources；报告的引用编号与此一致。See Sources for live URLs and locators; IDs match report citations.'),('复算 / Recalculation','编辑蓝底数据后，在支持公式的电子表格中自动重算。文件含生成时的缓存值。Edit input cells in a spreadsheet application to recalculate. Formula caches are populated at generation.')],1):s.write(i,0,a);s.write(i,1,b,notes);s.set_row(i,38)
s.freeze_panes(1,0)
s=w.add_worksheet('Sources');sh=['id','organization','title','published_date','accessed_date','url','page_or_section','notes'];s.write_row(0,0,sh,headers);s.set_column('A:A',7);s.set_column('B:C',45);s.set_column('D:E',21);s.set_column('F:F',80);s.set_column('G:H',55);s.freeze_panes(1,2)
for i,v in enumerate(report_sources,1):
 s.write_row(i,0,[v[j] for j in sh]);s.write_url(i,5,v['url'],string=v['url'])
s.autofilter(0,0,len(report_sources),7)
with (root/'source_log.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=sh);wr.writeheader();wr.writerows(report_sources)
record=[];checked=[]
def factsheet(data):
 s=w.add_worksheet('Facts');s.write_row(0,0,['Metric 指标','Period 期间','Value 数值','Unit 单位','Evidence 来源','Meaning 口径'],headers);s.set_column('A:A',51);s.set_column('B:B',21);s.set_column('C:C',18);s.set_column('D:E',22);s.set_column('F:F',75);s.freeze_panes(1,2)
 for i,(metric,period,val,unit,src,meaning) in enumerate(data,1):
  s.write_row(i,0,[metric,period,val,unit,src,meaning]);s.write_number(i,2,val,static);record.append(['Facts',metric,period,val,unit,src,meaning,''])
 s.autofilter(0,0,len(data),5)
def model(name):
 s=w.add_worksheet(name);s.freeze_panes(1,1);s.set_column('A:A',43);s.set_column('B:B',24);s.set_column('C:C',27);s.set_column('D:D',32);s.set_column('E:E',85);s.write_row(0,0,['Metric / 指标','Value / 数值','Unit / 单位','Evidence / 来源','Definition / 说明'],headers);return s
def line(s,n,metric,num,unit,typ,ex,form=None):
 s.write(n-1,0,metric);s.write(n-1,2,unit);s.write(n-1,3,typ);s.write(n-1,4,ex)
 if form: s.write_formula(n-1,1,form,derived,num);checked.append((s.name,'B'+str(n),num))
 else: s.write_number(n-1,1,num,inputf)
 record.append([s.name,metric,'FY/period as labelled',num,unit,typ,ex,form or ''])
factsheet([('Lark Basic annual-term annualised monthly rate','As of cutoff',6,'USD/seat/month','[2]','Singapore site; pre-tax USD'),('Lark Pro annual-term annualised monthly rate','As of cutoff',12,'USD/seat/month','[2]','Singapore site; pre-tax USD'),('Google Workspace Business Starter annual price','As of cutoff',84,'USD/seat/year','[3]','Public USD annual fixed term; not local contract'),('Google Workspace Business Standard annual price','As of cutoff',168,'USD/seat/year','[3]','Public USD annual fixed term; not local contract'),('Seed-1.8 uncached online input price','As of cutoff',.8,'CNY/million tokens','[5]','Input <=32k, output >0.2k; no batch or cached rate'),('Seed-1.8 online output price','As of cutoff',8,'CNY/million tokens','[5]','Same tier; long output'),('TikTok Ads Manager campaign daily budget threshold','Jul 2026',50,'USD','[7]','Budget must exceed amount when campaign budget is set; not a charge'),('TikTok Ads Manager ad-group daily budget threshold','Jul 2026',20,'USD','[7]','Must exceed threshold; not cost per ad or acquisition')])
s=model('Seats')
for i,(m,v,u) in enumerate([('Seats purchased',120,'seats'),('Regular users',80,'people'),('Weeks per year with workflow',48,'weeks'),('Realisation of saved time',.5,'fraction'),('Cost of productive time',25,'USD/hour'),('One-off upgrade implementation',3000,'USD'),('Observed minutes saved, base case',8,'min/person/week'),('Observed minutes saved, upside',16,'min/person/week')],2):
 line(s,i,m,v,u,'Illustrative assumption','Not an issuer KPI or actual purchase.')
for i,(m,v,u,f) in enumerate([('Lark Basic annual fee',8640,'USD','=B2*12*Facts!C2'),('Lark Pro annual fee',17280,'USD','=B2*12*Facts!C3'),('Workspace Starter annual fee',10080,'USD','=B2*Facts!C4'),('Workspace Standard annual fee',20160,'USD','=B2*Facts!C5'),('Pro annual cost per purchased seat',144,'USD/seat','=B11/B2'),('Pro annual cost per regular user',216,'USD/active user','=B11/B3'),('Incremental upgrade fee',8640,'USD','=B11-B10'),('First-year total incremental cost',11640,'USD','=B16+B7'),('Gross hours saved at base minutes',512,'hours','=B3*B4*B8/60'),('Realisable annual value, base',6400,'USD','=B18*B5*B6'),('Base net vs annual premium',-2240,'USD','=B19-B16'),('Breakeven minutes, steady state',10.8,'min/person/week','=B16*60/(B3*B4*B5*B6)'),('Breakeven minutes, first year',14.55,'min/person/week','=B17*60/(B3*B4*B5*B6)'),('Realisable annual value, upside',12800,'USD','=B3*B4*B9/60*B5*B6'),('Upside net, first year',1160,'USD','=B23-B17')],10):
 line(s,i,m,v,u,'Model / [2][3]','120-seat product comparison uses official USD list prices; other inputs illustrative.',f)
s=model('Model_Tasks')
for i,(m,v,u) in enumerate([('Tasks per month',100000,'tasks'),('Uncached input per call',10000,'tokens'),('Output per call',500,'tokens'),('Additional retry calls / task',.05,'fraction'),('Tasks sent for human review',.08,'fraction'),('Review time',4,'minutes/task reviewed'),('Reviewer fully loaded rate',60,'CNY/hour'),('Fixed monthly support',12000,'CNY'),('Final accepted / original tasks',.95,'fraction'),('Retry rate, alternative',.15,'fraction'),('Review rate, alternative',.10,'fraction')],2):
 line(s,i,m,v,u,'Illustrative assumption','Tariff applies only to stated length band. Update input price and tier if token lengths leave the band.')
for i,(m,v,u,f) in enumerate([('One call: input cost',.008,'CNY','=B3*Facts!C6/1000000'),('One call: output cost',.004,'CNY','=B4*Facts!C7/1000000'),('One call: total cost',.012,'CNY','=B13+B14'),('Monthly input, no retries',800,'CNY','=B13*B2'),('Monthly output, no retries',400,'CNY','=B14*B2'),('Monthly API, no retries',1200,'CNY','=B16+B17'),('Total monthly calls',105000,'calls','=B2*(1+B5)'),('Monthly API including retries',1260,'CNY','=B19*B15'),('Human review cost',32000,'CNY','=B2*B6*B7/60*B8'),('Total monthly workflow cost',45260,'CNY','=B20+B21+B9'),('Accepted outputs',95000,'tasks','=B2*B10'),('Full cost per accepted output',45260/95000,'CNY/accepted task','=B22/B23'),('Extra retries: incremental cost',120,'CNY','=B2*(B11-B5)*B15'),('Extra review: incremental cost',8000,'CNY','=B2*(B12-B6)*B7/60*B8'),('Extra review over extra retry cost',7880,'CNY','=B26-B25')],13):
 line(s,i,m,v,u,'Model / [5]','One extra identical length request per retry; quality held fixed for the sensitivity only.',f)
s=model('Ad_Lift')
for i,(m,v,u) in enumerate([('Actual campaign spend (scenario)',3000,'SGD'),('Contribution per retained order before advertising',15,'SGD/order'),('Low incremental retained orders',150,'orders'),('Break-even scenario orders',200,'orders'),('High incremental retained orders',280,'orders'),('Campaign-attributed orders',320,'orders')],2):
 line(s,i,m,v,u,'Illustrative assumption','Singapore buyer example; not sourced platform performance.')
for i,(m,v,u,f) in enumerate([('Whole incremental orders required',200,'orders','=ROUNDUP(B2/B3,0)'),('Net incremental contribution, low',-750,'SGD','=B4*B3-B2'),('Net incremental contribution, central',0,'SGD','=B5*B3-B2'),('Net incremental contribution, high',1200,'SGD','=B6*B3-B2'),('Contribution using attributed count',1800,'SGD','=B7*B3-B2'),('Attribution overstatement vs low incrementality',2550,'SGD','=B12-B9')],8):
 line(s,i,m,v,u,'Illustrative result','Keep SGD merchant economics distinct from USD platform budget rules.',f)
w.close()
with (root/'data'/'data.csv').open('w',newline='',encoding='utf-8-sig') as f:
 wr=csv.writer(f);wr.writerow(['Sheet','Metric','Period','Value','Unit','Evidence_or_status','Scope','Formula']);wr.writerows(record)
a=openpyxl.load_workbook(path,data_only=True);ff=openpyxl.load_workbook(path,data_only=False)
for sn,cell,val in checked:
 assert ff[sn][cell].data_type=='f' and math.isclose(a[sn][cell].value,val,rel_tol=1e-12,abs_tol=1e-8),(sn,cell,val,a[sn][cell].value)
assert len(r['sections'])==9 and len(r['keywords_zh'])==len(r['keywords_en'])==6
for sec in r['sections']:
 for block in sec['blocks']:
  if block['type']=='table':
   for l in ('zh','en'):assert all(len(rw)==len(block['headers_'+l]) for rw in block['rows_'+l])
(root/'research_notes.md').write_text(f"""# Research verification
Weltin Shao · cutoff 2026-12-25. Nine bilingual sections, nine primary source documents. This report does not estimate private group or segment revenue. Singapore software tariffs are official USD before tax, China model economics CNY, Singapore merchant ad scenarios SGD. There is no FX translation. Wumart is a qualitative vendor-hosted customer case; no unverified monetary savings, conversion figures or supplier market share are inferred.
Three independent editable models with {len(checked)} source or scenario formulas plus a status-labelled data export. Billed model usage is uncached Seed-1.8 at <=32k input and >0.2k output. Marketing spend is drawn from actual hypothetical invoices, not delivery minimums. PDF cover will be sourced separately. Rebuild: python build_model.py (XlsxWriter and openpyxl).
""",encoding='utf-8')
print(path,len(checked),'valid formulas and caches')

