# -*- coding: utf-8 -*-
from pathlib import Path
import csv, re, json, sys, hashlib, html, subprocess, shutil, math, textwrap, os
from PIL import Image


import xlsxwriter
D=Path(__file__).parent
def readj(f):return json.loads(f.read_text(encoding='utf-8-sig'))
def dump(f,d):f.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
def cwrite(f,cols,rows):
 with f.open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(cols);w.writerows(rows)
def book(r):
 d=readj(r/'report.json');m=readj(r/'model_inputs.json');x=r/'output'/(r.name+'-model.xlsx')
 w=xlsxwriter.Workbook(str(x));w.set_properties({'title':d['title_en'],'author':'Weltin Shao','comments':'Data as of December 2026'})
 color=d['color'];head=w.add_format({'bold':1,'bg_color':color,'font_color':'#FFFFFF','text_wrap':True,'valign':'vcenter','font_name':'Microsoft YaHei'});basic=w.add_format({'font_name':'Microsoft YaHei','font_size':10,'valign':'vcenter','text_wrap':True});link=w.add_format({'font_name':'Microsoft YaHei','font_size':10,'valign':'vcenter','text_wrap':True,'font_color':'#164D7A'})
 numcache={}
 def num(unit,calc=False):
  key=(unit,calc)
  if key not in numcache:numcache[key]=w.add_format({'num_format':'0.00%;(0.00%);0.00%' if unit=='ratio' else '#,##0.000000;[Red](#,##0.000000);0' if unit=='RMB bn' else '#,##0' if unit=='orders' else '#,##0.000;[Red](#,##0.000);0','font_size':10,'font_color':'#172D3C' if calc else '#174E82','bg_color':'#F1F6F8' if not calc else '#FFFFFF'})
  return numcache[key]
 def sheet(name,cols,widths):
  s=w.add_worksheet(name);s.hide_gridlines(2);s.freeze_panes(1,1);s.set_zoom(88);s.write_row(0,0,cols,head);s.set_row(0,32)
  for j,v in enumerate(widths):s.set_column(j,j,v)
  return s
 rd=sheet('Readme',['项目 / Field','说明 / Description'],[30,100])
 for n,kv in enumerate([('研究 / Study',d['title_zh']+' | '+d['title_en']),('作者 / Author','Weltin Shao'),('截止月份 / Data as of','2026 年 12 月 / December 2026'),('使用 / Use','蓝色单元格是公开披露输入或明确标记的情景假设；Calculations 随输入自动更新。Blue values are disclosures or identified assumptions. Formula outputs recalculate in Excel.'),('范围 / Scope',d['scope_zh']+' '+d['scope_en']),('日期 / Dates','Inputs 保留财务数据的实际统计期；Sources 记录披露日与查阅日。Periods and disclosure dates remain distinct.'),('币种 / Currency','所有金额为来源的报告币种，不涉及换汇。Amounts retain their disclosed single currency; no FX conversion.')],1):rd.write_row(n,0,kv,basic);rd.set_row(n,59)
 inp=sheet('Inputs',['Key','Metric / 指标','Period / 期间','Unit / 单位','Value / 输入','Source / 来源','Scope / 口径'],[15,51,24,14,19,20,75]);calc=sheet('Calculations',['Metric / 指标','Unit / 单位','Formula output / 结果','Interpretation / 解释'],[59,18,24,70]);so=sheet('Sources',['ID','Publisher / 财务主体','Title / 公开资料','Published','Checked','Locator / 定位','URL'],[8,24,49,16,16,57,64])
 vals={};cells={}
 for n,i in enumerate(m['inputs'],1):
  for j,k in enumerate(['key','metric','period','unit','value','source','locator']):
   if k=='value':inp.write_number(n,j,i[k],num(i['unit']))
   else:inp.write(n,j,i[k],basic)
  vals[i['key']]=i['value'];cells[i['key']]=f"Inputs!$E${n+1}";inp.set_row(n,34)
 inp.autofilter(0,0,n,6)
 for n,a in enumerate(m['calculations'],1):
  expr=a['expression'];dst=re.sub(r'\b[A-Za-z][A-Za-z0-9]*\b',lambda x:cells.get(x[0],x[0]),expr);dst=dst.replace('CEILING(','ROUNDUP(')+(',0)' if False else '');dst=re.sub(r'ROUNDUP\((.*?)\)$',r'ROUNDUP(\1,0)',dst)
  cache=eval(expr,{'__builtins__':{}},{**vals,'CEILING':math.ceil})
  calc.write(n,0,a['metric'],basic);calc.write(n,1,a['unit'],basic);calc.write_formula(n,2,'='+dst,num(a['unit'],True),cache);calc.write(n,3,a['interpretation'],basic);calc.set_row(n,35)
 calc.autofilter(0,0,n,3)
 for n,s in enumerate(d['sources'],1):
  so.write_row(n,0,[s[k] for k in ['id','organization','title','published_date','accessed_date','page_or_section']],basic);so.write_url(n,6,s['url'],link);so.set_row(n,67)
 w.close();return x

if __name__=="__main__": book(Path(__file__).resolve().parent)
