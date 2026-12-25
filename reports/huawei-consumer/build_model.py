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
for i,(a,b) in enumerate([('公司研究 / Research',r['title_zh']+' | '+r['title_en']),('作者与取数日 / Author & cutoff','Weltin Shao · 2026-12-25'),('实际 / Actuals','Facts 表中的值使用原始披露单位。所有计数下限均有“>”标识，不视为精确数据。Facts preserves original units. Lower bounds are labelled in the notes.'),('情景 / Scenarios','蓝底为可编辑假设，灰底为公式；情景并非预算、报价或已实现结果。Blue cells: editable assumptions. Grey cells: formulas; scenarios are not forecasts, fee quotes or reported results.'),('单位 / Units','Facts 值为原披露单位，不同于部分中文图表以亿元表示。百分比小数表示，例如0.77 = 77%；成本为人民币。Financial actuals in RMB million unless stated; mainland scenarios in RMB, Singapore shelf prices in SGD where shown.'),('来源 / Sources','逐项来源见 Sources；报告的引用编号与此一致。See Sources for live URLs and locators; IDs match report citations.'),('复算 / Recalculation','编辑蓝底数据后，在支持公式的电子表格中自动重算。文件含生成时的缓存值。Edit input cells in a spreadsheet application to recalculate. Formula caches are populated at generation.')],1):s.write(i,0,a);s.write(i,1,b,notes);s.set_row(i,38)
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
if c:
 factsheet([('Consumer segment revenue','FY2024',339006,'RMB million','[1]','Comparative in FY25 annual report'),('Consumer segment revenue','FY2025',344473,'RMB million','[1]','Global, all consumer segment products'),('Group revenue','FY2024',862072,'RMB million','[1]','Consolidated'),('Group revenue','FY2025',880941,'RMB million','[1]','Consolidated'),('China smartphone shipments: market','Q3 2026',59.3,'million units','[2]','Mainland China sell-in; tracker estimate'),('Huawei','Q3 2026',12.4,'million units','[2]','Smartphone sell-in'),('Apple','Q3 2026',11.6,'million units','[2]','Smartphone sell-in'),('vivo','Q3 2026',9.0,'million units','[2]','Approximate'),('OPPO','Q3 2026',9.0,'million units','[2]','Approximate, includes OnePlus and realme'),('Market volume growth','Q3 2026',-.12,'YoY fraction','[2]','YoY rounded'),('Huawei volume growth','Q3 2026',.18,'YoY fraction','[2]','YoY rounded'),('HarmonyOS 5/6 devices','End-2025',36,'million devices','[1]','> lower bound; versions 5 and 6'),('HarmonyOS 5/6/7 devices','2026-12-02',103,'million devices','[3]','> lower bound; includes version 7'),('Ecosystem IoT devices','2026-12-02',1480,'million devices','[3]','> lower bound; not unique people'),('Registered developers','2026-12-02',12,'million registrations','[3]','> lower bound; not active developers'),('Apps plus atomic services','2026-12-02',460000,'catalogue entries','[3]','> lower bound; includes smaller on-demand services'),('Flagship stores','End-2025',16,'locations','[1]','Global'),('Large Smart Life Stores','End-2025',480,'locations','[1]','Global'),('Authorised service centres','End-2025',3100,'locations','[1]','> lower bound'),('Countries and regions with service centres','End-2025',70,'countries/regions','[1]','Global'),('Consumer service interactions','FY2025',100,'million interactions','[1]','> lower bound; repeat interactions possible')])
 s=model('Business_Bridge')
 vals=[('Consumer revenue growth',344473/339006-1,'fraction','=Facts!C3/Facts!C2-1'),('Consumer share 2024',339006/862072,'fraction','=Facts!C2/Facts!C4'),('Consumer share 2025',344473/880941,'fraction','=Facts!C3/Facts!C5'),('Change in share',100*(344473/880941-339006/862072),'percentage points','=(B4-B3)*100'),('Annual increase in consumer revenue',5467,'RMB million','=Facts!C3-Facts!C2'),('Annual increase in group revenue',18869,'RMB million','=Facts!C5-Facts!C4'),('Consumer share of group revenue increment',5467/18869,'fraction','=B6/B7'),('Q3 Huawei lead over Apple',.8,'million units','=Facts!C7-Facts!C8'),('Q3 volume gap / total shipments',.8/59.3,'fraction','=B9/Facts!C6')]
 for i,(m,v,u,f) in enumerate(vals,2):line(s,i,m,v,u,'[1]' if i<=8 else '[2]','Computed from Facts',f)
 s=model('Retail_Pilot')
 inputs=[('Qualified visitors per event',2000,'people'),('Baseline purchase rate',.10,'fraction'),('Baseline return rate',.08,'fraction'),('Contribution per retained order',400,'RMB'),('Pilot fixed cost',18000,'RMB'),('Pilot help per gross order',10,'RMB'),('Weak conversion',.11,'fraction'),('Weak return rate',.12,'fraction'),('Central conversion',.12,'fraction'),('Central return rate',.05,'fraction'),('Strong conversion',.14,'fraction'),('Strong return rate',.04,'fraction')]
 for i,(m,v,u) in enumerate(inputs,2):line(s,i,m,v,u,'Illustrative assumption','Editable; not actual Huawei data or a customer quote.')
 vals=[('Baseline contribution',73600,'RMB','=B2*B3*(1-B4)*B5'),('Weak pilot contribution',57240,'RMB','=B2*B8*((1-B9)*B5-B7)-B6'),('Central pilot contribution',70800,'RMB','=B2*B10*((1-B11)*B5-B7)-B6'),('Strong pilot contribution',86720,'RMB','=B2*B12*((1-B13)*B5-B7)-B6'),('Weak less baseline',-16360,'RMB','=B15-B14'),('Central less baseline',-2800,'RMB','=B16-B14'),('Strong less baseline',13120,'RMB','=B17-B14'),('Pilot contribution per gross order, central',370,'RMB','=(1-B11)*B5-B7'),('Minimum paid orders to match baseline',248,'orders','=ROUNDUP((B14+B6)/B21,0)'),('Minimum achievable purchase rate at break-even',.124,'fraction','=B22/B2'),('Central scenario gross orders',240,'orders','=B2*B10')]
 for i,(m,v,u,f) in enumerate(vals,14):line(s,i,m,v,u,'Illustrative result','Pilot assistance is payable on returns too. Fixed cost is incremental.',f)
else:
 factsheet([('ICT infrastructure external revenue','FY2024',365424,'RMB million','[1]','Groups carriers and enterprise infrastructure'),('ICT infrastructure external revenue','FY2025',375014,'RMB million','[1]','Groups carriers and enterprise infrastructure'),('Cloud external revenue','FY2024',33325,'RMB million','[1]','External customers'),('Cloud external revenue','FY2025',32161,'RMB million','[1]','External customers'),('Cloud including other Huawei segments','FY2025',72075,'RMB million','[1]','Includes external and internal revenue'),('Transaction price of remaining performance obligations','End-2024',91764,'RMB million','[1]','Mainly ICT; group. Original durations <= 1y excluded.'),('Transaction price of remaining performance obligations','End-2025',116757,'RMB million','[1]','Mainly ICT; group. Original durations <= 1y excluded.'),('Proportion expected over following year','End-2024',.79,'fraction','[1]','Management estimate, rounded whole percentage point'),('Proportion expected over following year','End-2025',.77,'fraction','[1]','Management estimate, rounded whole percentage point'),('Contract liabilities','End-2024',97461,'RMB million','[1]','Group, not additive to RPO; includes consumer and other business'),('Contract liabilities','End-2025',116816,'RMB million','[1]','Advance receipts or billing before performance'),('Cloud regions','End-2025',34,'regions','[1]','Global'),('Cloud availability zones','End-2025',101,'AZs','[1]','Global'),('Countries and regions served by Huawei Cloud','End-2025',170,'countries/regions','[1]','> lower bound'),('Huawei Cloud AI Cluster Service customers','End-2025',1800,'customers','[1]','> lower bound; this service, not all cloud customers')])
 s=model('Contract_Bridge')
 vals=[('ICT external revenue growth',375014/365424-1,'fraction','=Facts!C3/Facts!C2-1'),('Cloud external revenue growth',32161/33325-1,'fraction','=Facts!C5/Facts!C4-1'),('Selected lines FY2024',398749,'RMB million','=Facts!C2+Facts!C4'),('Selected lines FY2025',407175,'RMB million','=Facts!C3+Facts!C5'),('Growth across selected lines',407175/398749-1,'fraction','=B5/B4-1'),('Selected lines absolute increase',8426,'RMB million','=B5-B4'),('Cloud intra-group gap',39914,'RMB million','=Facts!C6-Facts!C5'),('External / inclusive cloud revenue',32161/72075,'fraction','=Facts!C5/Facts!C6'),('Year following end-2024 RPO, implied',91764*.79,'RMB million','=Facts!C7*Facts!C9'),('Year following end-2025 RPO, implied',116757*.77,'RMB million','=Facts!C8*Facts!C10')]
 for i,(m,v,u,f) in enumerate(vals,2):line(s,i,m,v,u,'[1]','Calculated using audited notes and rounded management proportions.',f)
 s=model('Migration_Model')
 inputs=[('Incumbent annual fixed cost',3600000,'RMB / year'),('Target annual fixed cost',1800000,'RMB / year'),('Incumbent unit variable cost',.08,'RMB / transaction'),('Target unit variable cost',.23,'RMB / transaction'),('Migration implementation',2400000,'RMB'),('Old fixed-cost overlap',3,'months'),('Evaluation horizon',3,'years'),('Low annual volume',3000000,'transactions'),('Central annual volume',5000000,'transactions'),('High annual volume',8000000,'transactions'),('Extra overlap delay sensitivity',3,'months')]
 for i,(m,v,u) in enumerate(inputs,2):line(s,i,m,v,u,'Illustrative assumption','Comparable service envelope. Not Huawei pricing, contract data or a forecast.')
 vals=[('Overlap fixed cost',900000,'RMB','=B2*B7/12'),('Total non-recurring cost',3300000,'RMB','=B6+B13'),('Annual operating saving, low volume',1350000,'RMB/year','=B2-B3+(B4-B5)*B9'),('Annual operating saving, central',1050000,'RMB/year','=B2-B3+(B4-B5)*B10'),('Annual operating saving, high',600000,'RMB/year','=B2-B3+(B4-B5)*B11'),('Three-year saving, low',750000,'RMB','=B8*B15-B14'),('Three-year saving, central',-150000,'RMB','=B8*B16-B14'),('Three-year saving, high',-1500000,'RMB','=B8*B17-B14'),('Three-year break-even annual workload',(3600000-1800000-3300000/3)/(.23-.08),'transactions/year','=(B2-B3-B14/B8)/(B5-B4)'),('Old platform delayed retirement cost',900000,'RMB','=B2*B12/12'),('Low case saving after delay',-150000,'RMB','=B18-B22'),('Three-year incumbent cost, central',12000000,'RMB','=B8*(B2+B4*B10)'),('Three-year migrated cost, central',12150000,'RMB','=B14+B8*(B3+B5*B10)'),('Reconciliation to central saving',0,'RMB','=B24-B25-B19')]
 for i,(m,v,u,f) in enumerate(vals,13):line(s,i,m,v,u,'Illustrative result','Undiscounted; completed transactions, no duplicate variable charges during overlap.',f)
if c:
 s=model('Regional_Retail')
 for i,(m,v,u,src,note) in enumerate([('Mainland market smartphone volume growth',-.12,'fraction','[2]','Q3 2026 vs previous year'),('Mainland Huawei volume growth',.18,'fraction','[2]','Q3 2026 vs previous year'),('Mainland Apple volume growth',.15,'fraction','[2]','Q3 2026 vs previous year'),('Mainland Huawei market share',.21,'fraction','[2]','Q3 2026, rounded market estimate'),('Mainland Apple market share',.20,'fraction','[2]','Q3 2026, rounded market estimate'),('Challenger Singapore product listed price',1298,'SGD/device','[6]','As observed 2026-12-25. Graphite black, 12 GB/512 GB.'),('Challenger struck-through reference price',1498,'SGD/device','[6]','Same listing; not verified as realised sales price or launch price.')],2):
  line(s,i,m,v,u,src,note)
 line(s,9,'Gap between displayed Singapore prices',200,'SGD/device','[6]','Difference for same configuration.','=B8-B7')
 line(s,10,'Displayed discount on reference price',200/1498,'fraction','[6]','No currency translation.','=B9/B8')
else:
 s=model('Group_Contract_Roll')
 for i,(m,v,desc) in enumerate([('Opening group contract liabilities',97461,'End-2024'),('Revenue from opening contract liabilities',67078,'Recognised during FY2025, positive input for deduction'),('Cash received or billing for unperformed obligations',86482,'Increases during FY2025; may include billing not yet collected'),('FX adjustments',-49,'Reported signed FY2025 adjustment'),('Closing reported group contract liabilities',116816,'End-2025')],2):
  line(s,i,m,v,'RMB million','[1], note 26',desc)
 line(s,7,'Reconstructed FY2025 closing balance',116816,'RMB million','[1], note 26','Opening less revenue plus new obligations and FX.','=B2-B3+B4+B5')
 line(s,8,'Difference vs published close',0,'RMB million','[1]','Check should equal zero.','=B7-B6')
 line(s,9,'Annual increase in contract liabilities',19355,'RMB million','[1]','Group data not a B2B cash movement.','=B6-B2')
 line(s,10,'Opening amount recognised / opening balance',67078/97461,'fraction','[1]','All group contract liabilities; not an individual cloud contract.','=B3/B2')

w.close()
with (root/'data'/'data.csv').open('w',newline='',encoding='utf-8-sig') as f:
 wr=csv.writer(f);wr.writerow(['Sheet','Metric','Period','Value','Unit','Evidence_or_status','Scope','Formula']);wr.writerows(record)
a=openpyxl.load_workbook(path,data_only=True);b=openpyxl.load_workbook(path,data_only=False)
for sn,cell,val in checked:
 assert b[sn][cell].data_type=='f' and math.isclose(a[sn][cell].value,val,rel_tol=1e-12,abs_tol=1e-8),(sn,cell,val,a[sn][cell].value)
assert len(r['keywords_zh'])==len(r['keywords_en'])==6
assert set(x['id'] for x in r['sources'])==set(range(1,len(r['sources'])+1))
assert len(r['sections'])>=8
for section in r['sections']:
 for block in section['blocks']:
  if block['type']=='table':
   for l in ['zh','en']:assert all(len(row)==len(block['headers_'+l]) for row in block['rows_'+l])
  if block['type']=='bars':assert len(block['values'])==len(block['labels_zh'])==len(block['labels_en'])
notes=f"""# Research checks
Report: {r['title_en']} · Weltin Shao · cutoff 2026-12-25.
Nine paired Chinese/English sections. Actual figures are linked to the numbered sources in source_log.csv. Dates or version scope not disclosed in an evergreen document were not inferred. Percentages are rounded for display. Rights-cleared covers and final PDF pagination are handled by the series editor.
{len(checked)} calculated Excel cells validated as formulas and with nonempty numerical caches; all source IDs, bilingual table dimensions and bar lengths checked. Model and input source: build_model.py/report.json. Rebuild with python build_model.py (requires XlsxWriter and openpyxl).
"""
notes+=('China market: Omdia sell-in only, independent of FY25 global consumer revenue. EMUI vs HarmonyOS refers to two distinct designated regional SKUs. Device counts are thresholds and not people. Retail assumptions not issuer actuals. Central -RMB2,800; minimum whole gross orders 248.' if c else 'Notes 7/8/26: cloud includes vs excludes intra-group and RPO is mainly but not exclusively ICT. Short-duration obligations excluded. Bank agreement vs delivered repository distinguished. Illustrative 3-year TCO, same service quality; central -RMB150,000 and crossover near 4.667m annual transactions. No vendor/client pricing inferred.')
(root/'research_notes.md').write_text(notes,encoding='utf-8')
print(path.name,len(record),'records',len(checked),'formulas checked',hashlib.sha256(path.read_bytes()).hexdigest())

