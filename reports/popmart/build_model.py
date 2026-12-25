from pathlib import Path
import csv,json,xlsxwriter
from openpyxl import load_workbook
base=Path(__file__).resolve().parent
report=json.loads((base/'report.json').read_text())
model=json.loads((base/'data'/'model.json').read_text())
def dumpcsv(path, rows):
 with path.open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f).writerows(rows)
keys=['id','organization','title','published_date','accessed_date','url','page_or_section','notes']
dumpcsv(base/'source_log.csv',[keys]+[[s[k] for k in keys] for s in report['sources']])
long=[['sheet','data_row','row_label','metric','value','formula','source_or_basis']]
for sh in model:
 for ix,row in enumerate(sh['rows'],2):
  for h,x in zip(sh['headers'][1:],row[1:]):
   if isinstance(x,(int,float,dict)):
    long.append([sh['name'],ix,row[0],h,x['value'] if isinstance(x,dict) else x,x['formula'] if isinstance(x,dict) else '',row[-1] if isinstance(row[-1],str) else sh['name']])
dumpcsv(base/'data'/'data.csv',long)
wb=xlsxwriter.Workbook((base/'output')/(report['slug']+'-model.xlsx'),{'strings_to_urls':False})
wb.set_properties({'title':report['title_en'],'author':'Weltin Shao','comments':'Public disclosures and separately labeled illustrative scenarios.'})
head=wb.add_format({'bold':True,'font_color':'white','bg_color':report['color'],'align':'left','valign':'vcenter','text_wrap':True})
body=wb.add_format({'font_color':'#000000','text_wrap':True,'valign':'vcenter'})
num=wb.add_format({'font_color':'#1C5591','num_format':'#,##0.###;[Red](#,##0.###);0','valign':'vcenter'})
calc=wb.add_format({'font_color':'#183D2C','bg_color':'#F0F6F1','num_format':'#,##0.###;[Red](#,##0.###);0','valign':'vcenter'})
fcount=0
readme=wb.add_worksheet('Readme');readme.set_column('A:A',38);readme.set_column('B:B',112)
for i,r in enumerate([('Weltin Research',report['title_zh']+' | '+report['title_en']),('Author / 作者','Weltin Shao'),('Evidence cutoff / 数据截止','2026-12-25'),('How to use / 使用','蓝字为输入值，淡绿单元格为公式及缓存结果。更改情景输入，在支持自动计算的 Excel 或 LibreOffice 打开。 Blue: inputs; pale green: formulas and cached results. Recalculate after editing.'),('Evidence / 数据','实际资料见 Sources 工作表、source_log.csv；仅作说明的模型参数标为 Assumption。Actuals are from the listed public filings; illustrative parameters are not reported results.'),('Scope / 范围',report['scope_zh']+' '+report['scope_en'])]):
 readme.set_row(i,48 if i>2 else 26);readme.write(i,0,r[0],head);readme.write(i,1,r[1],body)
for sh in model:
 w=wb.add_worksheet(sh['name']);w.freeze_panes(1,1);w.set_row(0,36);w.autofilter(0,0,len(sh['rows']),len(sh['headers'])-1)
 for j,h in enumerate(sh['headers']): w.write(0,j,h,head)
 for j in range(len(sh['headers'])):
  w.set_column(j,j,52 if j==0 else (50 if j==len(sh['headers'])-1 and sh['name'] not in ('BatchResults','TrialResults') else 21))
 for i,row in enumerate(sh['rows'],1):
  w.set_row(i,33)
  for j,x in enumerate(row):
   if isinstance(x,dict):
    w.write_formula(i,j,x['formula'],calc,x['value']);fcount+=1
   elif isinstance(x,(int,float)):w.write_number(i,j,x,num)
   else:w.write_string(i,j,str(x),body)
 if sh['name'] in ('TrialResults','BatchResults'):
  ch=wb.add_chart({'type':'column'}); col=3 if sh['name']=='TrialResults' else 4
  ch.add_series({'name':'Net contribution / 净贡献','categories':[sh['name'],1,0,3,0],'values':[sh['name'],1,col,3,col],'fill':{'color':report['color']},'data_labels':{'value':True}})
  ch.set_title({'name':'净现金贡献 / Net contribution'});ch.set_legend({'none':True});ch.set_y_axis({'name':'USD' if sh['name']=='TrialResults' else 'RMB','num_format':'#,##0'});w.insert_chart('B8',ch)
s=wb.add_worksheet('Sources');s.freeze_panes(1,1)
for j,k in enumerate(keys):
 s.write(0,j,k,head);s.set_column(j,j,[10,28,70,18,18,90,55,85][j])
for i,x in enumerate(report['sources'],1):
 s.set_row(i,45)
 for j,k in enumerate(keys):
  if k=='url':s.write_url(i,j,x[k],string=x[k])
  else:s.write(i,j,x[k],body)
wb.close()
w=load_workbook((base/'output')/(report['slug']+'-model.xlsx'),data_only=True)
for sh in model:
 for i,r in enumerate(sh['rows'],2):
  for j,x in enumerate(r,1):
   if isinstance(x,dict):
    cache=w[sh['name']].cell(i,j).value
    assert cache is not None and abs(cache-x['value'])<1e-5,(sh['name'],i,j,cache,x['value'])
print(report['slug'],len(model),'model sheets',fcount,'formulas,',len(long)-1,'data points')

