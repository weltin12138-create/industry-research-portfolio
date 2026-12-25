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

if name=='hworld':
 calc('全球门店同比增长','Worldwide hotel count growth','Q3 YoY','%',yoy('n_total'))
 for key in ['hwc_rev','hwi_rev','elimination']:calc('地域分部收入变动：'+key,'YoY geographic revenue change: '+key,'Q3 YoY','RMB million',diff(key))
 for pp in ['2025Q3','2026Q3']:calc('地域收入勾稽误差','Geographic revenue closure error',pp,'RMB million',val('hwc_rev',pp)+val('hwi_rev',pp)+val('elimination',pp)-val('revenue',pp))
 for pp in ['2025Q3','2026Q2','2026Q3']:
  calc('M&F占集团收入','M&F share of group revenue',pp,'%',val('franchise',pp)/val('revenue',pp)*100)
  calc('酒店运营成本占集团收入','Hotel operating cost as share of group revenue',pp,'%',val('cost',pp)/val('revenue',pp)*100)
 for key in ['leased','franchise','other','revenue','cost']:
  calc('同比金额变动：'+key,'YoY change: '+key,'Q3 2026 vs Q3 2025','RMB million',diff(key));calc('同比增速：'+key,'YoY change: '+key,'Q3 2026 vs Q3 2025','%',yoy(key))
 calc('收入桥闭合误差','Revenue bridge error (target zero)','Q3 YoY','RMB million',diff('leased')+diff('franchise')+diff('other')-diff('revenue'))
 calc('M&F酒店净开业数量','Net M&F openings','2026Q3','hotels',val('openmf')-val('closemf'));calc('L&O酒店净开业数量','Net L&O openings','2026Q3','hotels',val('openlo')-val('closelo'));calc('新增酒店总数','Total HWC net openings','2026Q3','hotels',val('openall')-val('closeall'))
 calc('华住中国酒店M&F占比','M&F share of HWC hotels','2026Q3','%',val('n_mf')/val('n_china')*100)
 a0=val('adr_all','2025Q3');a1=val('adr_all','2026Q3');o0=val('occ_all','2025Q3')/100;o1=val('occ_all','2026Q3')/100
 calc('房价变动的影响','Matched ADR effect on implied RevPAR','Q3 YoY','RMB',(a1-a0)*o0,'Derived from rounded inputs')
 calc('出租率变动的影响','Matched occupancy effect on implied RevPAR','Q3 YoY','RMB',(o1-o0)*a1,'Derived from rounded inputs')
 calc('合计影响','Combined implied RevPAR effect','Q3 YoY','RMB',a1*o1-a0*o0,'Rounding differs from reported RevPAR changes')
 calc('亚朵管理加盟同店RevPAR增速','Atour matched manachised RevPAR growth','Q3 YoY','%',yoy('atourRP'))
else:
 for pp in ['2025Q3','2026Q2','2026Q3']:calc('GMV/总订单','GMV per gross order',pp,'US$',val('gmv',pp)/val('orders',pp))
 for pp in ['2025Q3','2026Q3']:
  for key in ['rev','cost','smm','other','op','adj']:
   calc('订单强度：'+key,'Segment intensity per order: '+key,pp,'US$',val(key,pp)/val('orders',pp)/1000,'Rounded order totals')
  calc('分部营业利润率','Segment operating margin',pp,'%',val('op',pp)/val('rev',pp)*100)
  calc('市场平台收入占交易额','Marketplace revenue as share of GMV',pp,'%',val('market',pp)/(val('gmv',pp)*1000)*100,'Blended service monetisation, not commission')
  calc('核心平台收入','Core marketplace revenue (residual)',pp,'US$ million',val('market',pp)-val('vas',pp))
  calc('其余商品收入','Goods revenue (segment residual)',pp,'US$ million',val('rev',pp)-val('market',pp))
  calc('分部利润闭合误差','Operating bridge error (target zero)',pp,'US$ million',val('rev',pp)-val('cost',pp)-val('smm',pp)-val('other',pp)-val('op',pp))
 for key in ['market','vas','rev','svccost','cost','smm','other','op','adj','baba_int']:
  calc('同比增速：'+key,'YoY growth: '+key,'Q3 YoY','%',yoy(key));calc('同比金额变化：'+key,'YoY change: '+key,'Q3 YoY','RMB million' if key=='baba_int' else 'US$ million',diff(key))
 calc('核心平台收入增量','Incremental core marketplace revenue','Q3 YoY','US$ million',diff('market')-diff('vas'))
t=sheet('Scenario',['模型输入或结果','Input or output','条件与单位 / Unit','基准或情景值 / Value','类型 / Type'],[37,49,37,22,25]);ti=1
def sc(zh,en,u,ex,typ='Assumption / 假设'):
 global ti
 t.write_row(ti,0,[zh,en,u]);t.write(ti,4,typ)
 if isinstance(ex,X):
  t.write_formula(ti,3,'='+ex.form,nfmt,ex.val);v=ex.val
 else:t.write_number(ti,3,ex,inp);v=ex
 ti+=1;return X('Scenario!$D$'+str(ti),v)
def so(z,e,u,o):return sc(z,e,u,o,'Formula / 测算')
if name=='hworld':
 rooms=sc('可售客房','Available rooms','rooms',100);days=sc('月营业天数','Trading days','days',30);price=sc('净客房房价','Net room rate','RMB/occupied night',300);variable=sc('每间已售房夜的成本','Variable cost per sold night','RMB/night',70);fee=sc('管理及品牌费比例','Brand and management fee rate','fraction',.05);fixed=sc('月固定现金支出','Monthly fixed cash cost','RMB/month',500000)
 n=rooms*days;contrib=price*(term(1)-fee)-variable;surpluses=[]
 for rate in [.76,.8,.84]:
  occ=sc('出租率','Occupancy','fraction',rate);sold=so('已售房夜','Sold room nights','room nights',n*occ);so('客房净收入','Net room revenue','RMB/month',sold*price);surpluses.append(so('固定成本后月现金','Cash after fixed costs','RMB/month',sold*contrib-fixed))
 so('300元房价所需保本出租率','Break-even occupancy at base price','%',fixed/(n*contrib)*100)
 newprice=sc('折扣后房价','Discounted rate','RMB/night',285);pct=sc('基准出租率','Base occupancy','fraction',.8);newc=newprice*(term(1)-fee)-variable
 so('折扣价时固定成本后现金','Monthly cash at discounted rate','RMB/month',n*pct*newc-fixed)
 so('折扣价格等额结余的出租率','Occupancy needed to match base surplus','%',(fixed+surpluses[1])/(n*newc)*100)
else:
 base=so('Shopee实际营业分部利润','Actual segment operating income','US$ million',val('op'))
 n=so('Shopee实际公布订单数','Reported gross orders converted','million orders',val('orders')*1000)
 extra=sc('新增单均营销费用','Extra marketing cost per gross order','US$/order',.02)
 frac=sc('物流措施订单覆盖率','Eligible logistics share','fraction',.1)
 save=sc('覆盖订单的单均成本节省','Saving per eligible order','US$/eligible order',.15)
 inc=so('新增营销费用','Incremental marketing expense','US$ million',n*extra)
 dec=so('物流节省费用','Fulfilment savings','US$ million',n*frac*save)
 so('仅增加营销费用时的利润','Operating income with extra marketing only','US$ million',base-inc)
 so('仅物流节省时的利润','Operating income with savings only','US$ million',base+dec)
 so('同时发生时的利润','Operating income when both occur','US$ million',base-inc+dec)
 so('相较实际利润变动','Change when both occur','US$ million',dec-inc)
 so('抵消新增费用所需覆盖率','Coverage needed to offset marketing expense','%',extra/save*100)
 so('抵消新增费用所需订单数','Orders needed to offset marketing expense','million orders',inc/save)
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

