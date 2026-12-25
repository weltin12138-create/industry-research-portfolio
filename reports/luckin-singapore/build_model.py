"""Regenerate this report's bilingual, formula-backed Excel workbook from report.json and data.csv.
Run: python build_model.py  (dependency: xlsxwriter). Sources and facts cut off 2026-12-25.
"""
from pathlib import Path
import csv,json,math
import xlsxwriter
p=Path(__file__).resolve().parent
doc=json.loads((p/'report.json').read_text())
data=list(csv.DictReader((p/'data'/'data.csv').open(encoding='utf-8-sig')))
name=doc['slug']
out=p/'output';out.mkdir(exist_ok=True)
w=xlsxwriter.Workbook(out/(name+'-model.xlsx'));w.set_properties({'author':'Weltin Shao','title':doc['title_en']});w.set_calc_mode('auto')
header=w.add_format({'bold':True,'font_color':'#000000','bg_color':doc['pale'],'bottom':1,'text_wrap':True,'valign':'vcenter'})
nfmt=w.add_format({'num_format':'#,##0.00;[Red](#,##0.00);0.00','font_color':'#000000'})
inp=w.add_format({'num_format':'#,##0.00','bg_color':'#EAF4F9','font_color':'#000000'})
def sheet(title,heads,widths):
 s=w.add_worksheet(title);s.write_row(0,0,heads,header);s.set_row(0,32)
 for i,x in enumerate(widths):s.set_column(i,i,x)
 s.freeze_panes(1,1);s.hide_gridlines(2);return s
r=sheet('Readme',['字段 Field','说明 / Notes'],[27,120]);r.write_column('A2',['Title','作者 / Author','取数截止 / Cutoff','原始值 / Facts','公式 / Calculations','情景 / Scenarios','现金 / Cash','许可 / Use'])
r.write_column('B2',[doc['title_zh']+' / '+doc['title_en'],'Weltin Shao','2026-12-25 (public label: December 2026)','蓝底是可编辑事实或情景输入；逐项编号对应Sources中的公司公告。 / Blue cells are editable inputs.','Calculated使用披露数值的原始精度；工作簿缓存已复算并可在Excel实时更新。 / Values recalculate when inputs change.','Scenario仅为说明性条件，独立改变指定输入。 / Scenarios are illustrative, not corporate guidance.','存量、期间流量与管理层调整后指标须分别阅读。 / Balance-sheet stocks and cash flows are distinct.','Public research workbook. No investment recommendation.'])
s=sheet('Sources',['编号 ID','发布机构 Organization','披露名称 Disclosure','发布日期 Published','访问日期 Accessed','原始链接 Official URL','章节/定位 Section','范围 Scope'],[10,27,50,17,17,70,70,78])
log=p/'source_log.csv'
with log.open('w',newline='',encoding='utf-8-sig') as f:
 fields=list(doc['sources'][0]);cw=csv.DictWriter(f,fields);cw.writeheader();cw.writerows(doc['sources'])
for i,f in enumerate(doc['sources'],1):
 s.write_row(i,0,[f[k] for k in ('id','organization','title','published_date','accessed_date','url','page_or_section','notes')]);s.write_url(i,5,f['url'],string=f['url'])
a=sheet('Actuals',['指标代码 Key','指标','Metric','单位 Unit','期间 Period','数值 Value','来源 ID','口径与定位 Scope'],[18,28,43,19,18,20,12,87]);ref={}
class X:
 def __init__(self,form,val):self.form,self.val=form,val
 def __add__(self,o):o=term(o);return X('('+self.form+'+'+o.form+')',self.val+o.val)
 def __sub__(self,o):o=term(o);return X('('+self.form+'-'+o.form+')',self.val-o.val)
 def __mul__(self,o):o=term(o);return X('('+self.form+'*'+o.form+')',self.val*o.val)
 def __truediv__(self,o):o=term(o);return X('('+self.form+'/'+o.form+')',self.val/o.val)
 def ceil(self):return X('ROUNDUP('+self.form+',0)',math.ceil(self.val))
def term(v):return v if isinstance(v,X) else X(str(v),v)
for i,v in enumerate(data,1):
 a.write_row(i,0,[v['key'],v['metric_zh'],v['metric_en'],v['unit'],v['period']]);a.write_number(i,5,float(v['value']),inp);a.write_number(i,6,int(v['source']));a.write_string(i,7,v['scope']);ref[v['key'],v['period']]=X('Actuals!$F$'+str(i+1),float(v['value']))
a.autofilter(0,0,len(data),7)
def val(key,per='2026Q3'):return ref[key,per]
c=sheet('Calculated',['指标','Metric','期间与范围 Period/scope','单位 Unit','公式值 Formula','说明 / Method'],[35,51,36,25,20,80]); ci=1
def calc(zh,en,per,unit,x,meth=''):
 global ci
 c.write_row(ci,0,[zh,en,per,unit]);c.write_formula(ci,4,'='+x.form,nfmt,x.val);c.write(ci,5,meth);ci+=1;return x
def yoy(k):return (val(k)/val(k,'2025Q3')-1)*100
def diff(k):return val(k)-val(k,'2025Q3')

sg3=val('stores','2026Q3')
sg2=sg3-val('netopen','2026Q3')
sg1=sg2-val('netopen','2026Q2')
calc('新加坡一季度净增店数','Reconstructed Q1 net additions','2026Q1','stores',sg1-val('stores','2025Q4'))
calc('新加坡二季度期末店数','Reconstructed Q2 Singapore stores','2026Q2','stores',sg2)
calc('新加坡一季度期末店数','Reconstructed Q1 Singapore stores','2026Q1','stores',sg1)
calc('新加坡门店年末至三季度增速','Singapore estate growth since end-2025','Dec 2025–Sep 2026','%',(sg3/val('stores','2025Q4')-1)*100)
calc('亚坤S$6.30券含税价值','Ya Kun voucher with 9% GST','Current public voucher terms','SGD',val('yakun','2026-12-25 accessed')*(term(1)+val('gst','2026-12-25 accessed')/100),'Minimum order 20 physical vouchers per type')
for pp in ['2027-07','2028-07']:
 calc('柜台岗位工资增长','Counter staff scheduled wage difference vs Jul 2026',pp,'SGD',val('counter',pp)-val('counter','2026-07'))
t=sheet('Scenario',['模型输入或结果','Input or output','条件与单位 / Unit','基准或情景值 / Value','类型 / Type'],[38,49,37,23,25]);ti=1
def sc(zh,en,u,ex,typ='Assumption / 假设'):
 global ti
 t.write_row(ti,0,[zh,en,u]);t.write(ti,4,typ)
 if isinstance(ex,X):
  t.write_formula(ti,3,'='+ex.form,nfmt,ex.val);v=ex.val
 else:t.write_number(ti,3,ex,inp);v=ex
 ti+=1;return X('Scenario!$D$'+str(ti),v)
def so(z,e,u,o):return sc(z,e,u,o,'Formula / 测算')
days=sc('月营业天数','Trading days','days/month',30);staff=sc('等价全职岗位','Staffing FTE assumption','FTE',6)
extra=sc('雇主及排班附加成本假设','Additional employer/roster outlays','fraction of wages',.2)
rent=sc('月租假设','Rent assumption','SGD/month',8500);fixedother=sc('其他月固定支出','Other fixed outlays','SGD/month',4000)
price=sc('单杯净收入','Net receipts per cup','SGD/cup',4.5);var=sc('单杯变动成本','Variable cost','SGD/cup',1.65)
wage26=val('counter','2026-07');wage27=val('counter','2027-07')
pay26=so('2026基准人力成本','Base labour with assumed uplift','SGD/month',wage26*staff*(term(1)+extra));f26=so('2026月固定现金','2026 fixed outlays','SGD/month',pay26+rent+fixedother)
pay27=so('2027工资情景人力','Labour at 2027 PWM','SGD/month',wage27*staff*(term(1)+extra));f27=so('2027月固定现金','2027 fixed outlays','SGD/month',pay27+rent+fixedother)
con=so('基准边际贡献','Base contribution per cup','SGD/cup',price-var)
vol1=sc('基准日均杯数','Base cups per day','cups',360);vol2=sc('低客流日均杯数','Lower-demand cups per day','cups',330);plow=sc('低净价情景','Lower net price','SGD/cup',4.2)
so('基准每月现金结余','Base monthly surplus','SGD',vol1*days*con-f26)
so('低客流现金结余','Monthly surplus with lower demand','SGD',vol2*days*con-f26)
so('低净价现金结余','Monthly surplus with lower price','SGD',vol1*days*(plow-var)-f26)
so('2027工资情景现金结余','Monthly surplus at 2027 wages','SGD',vol1*days*con-f27)
so('2026保本日销量','Break-even daily cups, 2026','cups/day',(f26/(days*con)).ceil())
so('2027保本日销量','Break-even daily cups, 2027','cups/day',(f27/(days*con)).ceil())
so('新工资下每月固定支出增量','Fixed-cost increase at 2027 wages','SGD/month',f27-f26)
n=sc('首次购买人数','Trial buyers','people',1000);fprice=sc('首杯不含税假设净回款','Assumed net first-drink proceeds','SGD/cup',.9);acq=sc('额外人均获客成本','Additional acquisition spend per buyer','SGD/person',.8)
deficit=so('每名首购者边际亏缺','First buyer incremental shortfall','SGD/person',var+acq-fprice)
for r0 in [.3,.5,.6]:
 rr=sc('首购者复购比例','Share with second cup','fraction',r0)
 rep=so('后续购买杯数','Repeat cups','cups',n*rr)
 so('活动边际结余','Campaign incremental contribution','SGD',rep*con-n*deficit)
so('保本复购比例','Break-even repeat share','%',deficit/con*100)
so('保本至少新增杯数','Minimum incremental repeat cups','cups',(n*deficit/con).ceil())

# Snapshot of the print exhibits (the live calculations above, not these display strings, are the calculation record).
v=sheet('Exhibits',['章节 / Section','展示标题 / Exhibit','指标 / Measure','披露或测算值 / Printed values','单位 / Unit','来源 / Source'],[34,48,44,53,76,77]);ri=1
for sec in doc['sections']:
 for b in sec['blocks']:
  if b['type']=='table':
   for z,e in zip(b['rows_zh'],b['rows_en']):v.write_row(ri,0,[sec['heading_zh'],b['title_zh'],str(z[0])+' / '+str(e[0]),'  |  '.join(map(str,z[1:])),b['unit_zh'],b['source_zh']]);ri+=1
  if b['type']=='bars':
   for lab,x in zip(b['labels_zh'],b['values']):v.write_row(ri,0,[sec['heading_zh'],b['title_zh'],lab,x,b['unit_zh'],b['source_zh']]);ri+=1
w.close()
print(out/(name+'-model.xlsx'), 'facts',len(data),'formulas',ci-1)

