"""Shared CSV evidence importer and transparent, editable formula checks."""
from pathlib import Path
from decimal import Decimal as D, ROUND_FLOOR, ROUND_CEILING
from math import isclose
import csv,re
import xlsxwriter as X
from xlsxwriter.utility import xl_col_to_name
def records(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def numeric(v):
 if v is None or v=='':return None
 if v.lower() in ('true','false'):return v.lower()=='true'
 if re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:\.\d+)?(?:[Ee][+-]?\d+)?',v):
  return float(D(v)) if any(a in v for a in '.Ee') else int(v)
 return v
def ceil(v):return D(v).to_integral_value(rounding=ROUND_CEILING)
def floor(v):return D(v).to_integral_value(rounding=ROUND_FLOOR)
def checkvalue(a,b):
 if a in ('',None):return b in ('',None)
 if isinstance(a,bool):return a==b
 return isclose(float(a),float(b),rel_tol=1e-8,abs_tol=1e-7)
class Book:
 def __init__(self,root,p,title):
  self.root=root;self.w=X.Workbook(p,{'strings_to_urls':False,'strings_to_formulas':False})
  self.w.set_properties({'title':title,'author':'Weltin Shao','comments':'公开披露与作者假设明确区分。'})
  self.head=self.w.add_format({'bold':True,'bg_color':'#F0EBE4','text_wrap':True,'valign':'vcenter','font_color':'#000000','bottom':1,'bottom_color':'#A49AA3'})
  self.raw=self.w.add_format({'num_format':'#,##0.####;-#,##0.####;0','font_color':'#000000'})
  self.input=self.w.add_format({'bg_color':'#FFF1CA','num_format':'#,##0.####;-#,##0.####;0','font_color':'#000000'})
  self.form=self.w.add_format({'bg_color':'#E8F1EB','num_format':'#,##0.0000;-#,##0.0000;0.0000','font_color':'#000000'})
  self.wrap=self.w.add_format({'text_wrap':True,'valign':'top','font_color':'#000000'})
  self.link=self.w.add_format({'underline':1,'font_color':'#000000','text_wrap':True,'valign':'top'})
  self.guide=self.sheet('阅读指引',['事项','说明'],[28,115],38)
  self.check=self.sheet('CSV复算对照',['模型','记录','字段','原值','公式计算','差额/一致'],[24,34,49,22,22,16],42);self.q=1
  self.dictionary=self.sheet('数据字典',['工作表','原始文件','行数','字段'],[35,45,14,98],46);self.k=1
  self.imports={}
 def sheet(self,name,head,widths=(),h=52):
  s=self.w.add_worksheet(name);s.write_row(0,0,head,self.head);s.set_row(0,h);s.freeze_panes(1,1)
  for i in range(len(head)):s.set_column(i,i,widths[i] if i<len(widths) else 19)
  return s
 def put(self,s,row,col,v,fmt=None):
  if v is None:return
  if isinstance(v,bool):s.write_boolean(row,col,v,fmt)
  elif isinstance(v,(int,float,D)):s.write_number(row,col,float(v),fmt or self.raw)
  elif isinstance(v,str) and v.startswith(('https://','http://')) and len(v)<2050:s.write_url(row,col,v,self.link,string=v)
  else:s.write_string(row,col,str(v),fmt or self.wrap)
 def formula(self,s,row,col,f,v):
  s.write_formula(row,col,f,self.form,(float(v) if isinstance(v,D) else v) if v is not None else '')
 def import_csv(self,path,name):
  rows=records(path)
  if not rows:return
  cols=list(rows[0]);name=name[:31]
  if self.w.get_worksheet_by_name(name):name=(name[:26]+'_'+str(self.k))[:31]
  s=self.sheet(name,cols,h=40)
  for j,c in enumerate(cols):
   wid=95 if 'url' in c.lower() or '链接' in c or 'URL' in c else 44 if max((len(str(r.get(c,''))) for r in rows),default=0)>42 else min(39,max(14,len(c)+2));s.set_column(j,j,wid)
  for i,r in enumerate(rows,1):
   for j,c in enumerate(cols):self.put(s,i,j,numeric(r.get(c,'')))
   s.set_row(i,45 if any(len(str(v))>80 for v in r.values()) else 26)
  s.autofilter(0,0,len(rows),len(cols)-1)
  self.dictionary.write_row(self.k,0,[name,str(path.relative_to(self.root)),len(rows),', '.join(cols)],self.wrap);self.dictionary.set_row(self.k,39);self.k+=1
  self.imports[path.stem]=(name,rows,cols)
 def ref(self,stem,i,col):
  name,rows,cols=self.imports[stem];return "'"+name+"'!"+xl_col_to_name(cols.index(col))+str(i+2)
 def addcheck(self,group,case,key,expected,actual,ref):
  assert checkvalue(expected,actual),(group,case,key,expected,actual)
  row=self.q;self.q+=1
  self.check.write_row(row,0,[group,case,key],self.wrap)
  self.put(self.check,row,3,expected)
  self.formula(self.check,row,4,'='+ref,actual)
  if expected is None or expected=='':
   self.formula(self.check,row,5,f'=IF(E{row+1}="",TRUE,FALSE)',True)
  elif isinstance(expected,bool):self.formula(self.check,row,5,f'=D{row+1}=E{row+1}',True)
  else:self.formula(self.check,row,5,f'=E{row+1}-D{row+1}',float(actual)-float(expected))
 def scenarios(self,name,file,keys,calculate,labels=None,widths=None):
  rows=records(self.root/'data'/file);cols=list(rows[0]);s=self.sheet(name,[labels.get(k,k) if labels else k for k in cols],widths or (),61)
  for j,x in enumerate(cols):
   if j==0:s.set_column(j,j,31)
   if x=='classification' or x=='scope':s.set_column(j,j,67)
  for i,row in enumerate(rows,1):
   cell={k:xl_col_to_name(j)+str(i+1) for j,k in enumerate(cols)};values,formulas=calculate(row,cell)
   for j,k in enumerate(cols):
    if k in formulas:
     expected=numeric(row[k]);v=values[k];self.formula(s,i,j,formulas[k],v)
     self.addcheck(name,str(row[cols[0]]),k,expected,v,"'"+name+"'!"+cell[k])
    else:self.put(s,i,j,numeric(row[k]),self.input if k in keys else None)
  s.autofilter(0,0,len(rows),len(cols)-1)
  return s,rows
 def close(self):self.w.close()
def evidence_map(root):
 p=root/'source_log.csv' if (root/'source_log.csv').exists() else root/'data/source_log.csv'
 if not p.exists():return
 ref=records(p)
 def ur(r):return next((v for k,v in r.items() if 'url' in k.lower() or '原始公开URL'==k), '')
 def norm(a):return a.strip().split('#')[0].rstrip('/')
 byurl={}
 for x in ref:byurl.setdefault(norm(ur(x)),[]).append(x)
 mapping=[];used=set()
 for p0 in sorted((root/'data').glob('*.csv')):
  if p0.name in ('evidence_id_map.csv','source_log.csv'):continue
  for v in records(p0):
   id0=v.get('source_id') or v.get('evidence_id');u=ur(v)
   if not id0 or not u:continue
   key=(p0.name,id0,u)
   if key in used:continue
   used.add(key);match=byurl.get(norm(u),[])
   mapping.append({'original_file':p0.name,'original_source_id':id0,'source_url':u,'report_numbered_ids':';'.join((x.get('source_id') or x.get('reference_no') or '') for x in match),'classification':'公开文献对应正文编号' if match else '原证据备查；未按此链接直接列入正文'})
 if mapping:
  with (root/'data'/'evidence_id_map.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=mapping[0]);w.writeheader();w.writerows(mapping)
def import_all(b):
 names={'source_log':'资料来源','evidence_id_map':'证据编号映射','company_evidence':'公司披露原表','market_evidence':'市场证据原表','technical_sources':'技术来源原表','model_scaling':'模型实验原表','make-buy-scenario':'自制外购原表','api_usage_scenarios':'API情景原表','data_collection_scenarios':'采集情景原表','software_reuse_scenarios':'复用情景原表','software_reuse_thresholds':'复用门槛原表'}
 for p in sorted([*b.root.glob('*.csv'),*(b.root/'data').glob('*.csv')],key=lambda x:(x.stem!='source_log',x.name)):
  b.import_csv(p,names.get(p.stem,p.stem))
