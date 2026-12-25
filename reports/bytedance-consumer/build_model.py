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

for key in ['drama','genai','internet']:
 aa=val(key,'2025-12'); bb=val(key,'2026-09')
 calc('用户增加：'+key,'User increase: '+key,'Dec 2025 → Sep 2026','million people',bb-aa)
 calc('用户增速：'+key,'User growth: '+key,'Dec 2025 → Sep 2026','%',(bb/aa-1)*100,'National statistics, not ByteDance')
for per in ['2025Q3','2026Q3']:
 calc('快手日活/月活','Kuaishou ratio of reported average DAUs / MAUs',per,'%',val('ksdau',per)/val('ksmau',per)*100)
calc('快手日活/月活的同比变化','Kuaishou DAU/MAU ratio change','Q3 YoY','percentage points',(val('ksdau')/val('ksmau')-val('ksdau','2025Q3')/val('ksmau','2025Q3'))*100)
for k in ['ksdau','ksmau','ksper']:calc('快手同比：'+k,'Kuaishou YoY change in '+k,'Q3 YoY','%',yoy(k))
calc('欧盟公告月度触达差值','EU monthly reach stated at disclosure dates','Apr to Aug 2026 announcements','million',val('eureach','H1 2026 report')-val('eureach','H2 2025 report'),'Different announcement dates; do not convert to cohort retention.')
calc('自动化处理比例变化','Change in automated enforcement share','H1 2026 versus H2 2025','percentage points',val('auto','H1 2026 report')-val('auto','H2 2025 report'))
t=sheet('Scenario',['模型输入或结果','Input or output','条件与单位 / Unit','基准或情景值 / Value','类型 / Type'],[38,49,37,22,25]);ti=1
def sc(zh,en,u,ex,typ='Assumption / 假设'):
 global ti
 t.write_row(ti,0,[zh,en,u]);t.write(ti,4,typ)
 if isinstance(ex,X):
  t.write_formula(ti,3,'='+ex.form,nfmt,ex.val);v=ex.val
 else:t.write_number(ti,3,ex,inp);v=ex
 ti+=1;return X('Scenario!$D$'+str(ti),v)
def so(z,e,u,o):return sc(z,e,u,o,'Formula / 测算')
expos=sc('内容展示','Content impressions','impressions',100000)
paidrate=sc('进入商品页后的支付比例','Product page paid order rate','fraction',.08)
price=sc('最终保留订单商品净额','Net goods value per retained order','SGD/order',30)
contr=sc('最终保留订单贡献','Contribution per retained order','SGD/order',11)
cancelcost=sc('取消退款处理成本','Cost per cancelled/refunded order','SGD/order',3)
fixed=sc('内容活动固定现金支出','Fixed campaign expense','SGD',1800)
cases=[]
for click,refund in [(.03,.15),(.025,.15),(.03,.25)]:
 c1=sc('商品页点击率','Product-page click rate','fraction',click); r1=sc('取消退款比例','Cancellation/refund rate','fraction',refund)
 paid=so('实际支付订单','Paid orders','orders',expos*c1*paidrate)
 kept=so('最终保留订单','Retained orders','orders',paid*(term(1)-r1))
 so('最终保留订单商品净额','Net goods value','SGD',kept*price)
 so('活动固定支出后结余','Surplus after fixed campaign cost','SGD',kept*contr-(paid-kept)*cancelcost-fixed)
 cases.append((r1,paid))
er=cases[0][0]
unit=so('每笔支付订单期望贡献','Expected contribution per paid order','SGD/order',contr*(term(1)-er)-cancelcost*er)
minorders=so('至少所需支付订单','Paid orders required, rounded up','orders',(fixed/unit).ceil())
so('至少所需进入商品页比例','Required product-page click rate','%',minorders/(expos*paidrate)*100)
so('基准量下的取消退款保本阈值','Break-even refund/cancellation ceiling at base volume','%',(contr-fixed/cases[0][1])/(contr+cancelcost)*100)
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

