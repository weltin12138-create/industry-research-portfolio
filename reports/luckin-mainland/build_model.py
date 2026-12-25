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
if name in ('luckin','luckin-mainland'):
 for k,n in [('chinaself','chinasnet'),('chinapart','chinapnet'),('chinatot','chinanet')]:calc('中国市场Q2回溯：'+k,'Q2 reconstructed China count: '+k,'2026Q2','stores',val(k)-val(n),'China including Hong Kong')
 calc('中国市场占全球门店比例','Published China perimeter as share of worldwide estate','2026Q3','%',val('chinatot')/val('stores')*100)
 calc('2025大陆自营门店数','Mainland self-operated store count at year-end 2025','2025Q4','stores',val('chinaself','2025Q4')-val('hkself','2025Q4'),'Subtract explicitly disclosed Hong Kong self-operated outlets')
 calc('2025末中国市场联营门店','China partnership store count end 2025','2025Q4','stores',val('chinatot','2025Q4')-val('chinaself','2025Q4'),'Includes Hong Kong in total China perimeter')
 calc('中国市场2025末至2026Q3门店增量','China estate growth since end 2025','Dec 2025 to Sep 2026','stores',val('chinatot')-val('chinatot','2025Q4'))
 for period in ['2025Q3','2026Q3']:
  for k in ['delexp','materials','rental','sales','admin']:calc(k+' / 营收','Expense per 100 net revenue: '+k,period,'RMB per 100',val(k,period)/val('rev',period)*100)
 for pp in ['2025Q3','2026Q2','2026Q3']:calc('自营经营利润率','Self-operated store margin',pp,'%',val('selfOP',pp)/val('selfRev',pp)*100)
 for key in ['stores','self','part','selfRev','selfOP','rev','partRev','materialSales','deliveryFee','sharing','equip','other','delexp','op','profit','ocf']:
  calc('同比金额或数量变动：'+key,'YoY change: '+key,'Q3 2025 → Q3 2026','stores' if key in ['stores','part','self'] else 'RMB million',diff(key))
  calc('同比增速：'+key,'YoY growth: '+key,'Q3 2025 → Q3 2026','%',yoy(key))
 m0=val('selfOP','2025Q3')/val('selfRev','2025Q3');m1=val('selfOP')/val('selfRev');vr=diff('selfRev')*m0;mr=val('selfRev')*(m1-m0)
 for z,e,x in [('收入效应','Revenue effect at old margin',vr),('利润率效应','Margin effect on current revenue',mr),('闭合误差（应为零）','Bridge error (target zero)',vr+mr-diff('selfOP'))]:calc(z,e,'2025Q3→2026Q3','RMB million',x)
 calc('利润率效应占比','Margin effect as share of profit increment','Q3 YoY','%',mr/diff('selfOP')*100)
 for k in ['balcash','ppe','inv','ap']:calc('期末余额变化：'+k,'Change between balance dates: '+k,'2025-12-31 → 2026-09-30','RMB million',val(k,'2026-09-30')-val(k,'2025-12-31'))
else:
 for period in ['2025Q3','2026Q2','2026Q3']:
  for prefix,zh in [('d','配送'),('m','出行')]:
   for k,z in [('rev','收入'),('profit','分部EBITDA')]:calc(zh+'每100美元交易的'+z,prefix+' '+k+' per 100 GMV',period,'US$ per 100',val(prefix+k,period)/val(prefix+'gmv',period)*100)
 for key in ['gmv','revenue','mtu','per','loan','op','profit','seg','adj','ocf','dgmv','drev','dprofit','mgmv','mrev','mprofit','fprofit','frev','loanmov','depmov']:
  xx=diff(key);calc('同期差异：'+key,'YoY change: '+key,'Q3 2025 → Q3 2026',('US$' if key=='per' else 'million users' if key=='mtu' else 'US$ million'),xx)
 for z,x in [('配送',val('gDE')/val('gDG')*100),('出行',val('gME')/val('gMG')*100)]:calc('Gojek '+z,'Gojek earnings per 100 GTV, '+('delivery' if z=='配送' else 'mobility'),'Q3 2026','Rp per 100',x)
 calc('出行客单交易额变化','Mobility GMV per trip change, implied','Q3 YoY','%',((val('mg')/100+1)/(val('trip')/100+1)-1)*100,'From rounded growth rates')
 calc('总分部收益扣区域共享成本','Total segments less regional costs','Q3 2026','US$ million',val('seg')-val('regional'))
 for key in ['2025Q3','2026Q3']:calc('银行存贷款对现金影响合计','Bank deposits + loan cash movement',key,'US$ million',val('loanmov',key)+val('depmov',key))
 calc('两项银行变动的贡献','Contribution of two banking items to OCF change','Q3 YoY','US$ million',diff('loanmov')+diff('depmov'))
 calc('其他项目的贡献','Remaining OCF change','Q3 YoY','US$ million',diff('ocf')-diff('loanmov')-diff('depmov'))
t=sheet('Scenario',['模型输入或结果','Input or output','条件与单位 / Unit','基准或情景值 / Value','类型 / Type'],[36,49,38,22,25]);ti=1
def sc(zh,en,u,ex,typ='Assumption / 假设'):
 global ti
 t.write_row(ti,0,[zh,en,u]);t.write(ti,4,typ)
 if isinstance(ex,X):
  t.write_formula(ti,3,'='+ex.form,nfmt,ex.val);v=ex.val
 else:t.write_number(ti,3,ex,inp);v=ex
 ti+=1;return X('Scenario!$D$'+str(ti),v)
def so(z,e,u,o):return sc(z,e,u,o,'Formula / 测算')
if name in ('luckin','luckin-mainland'):
 days=sc('营业天数','Open days','days / month',30);n=sc('日均单量','Orders per day','orders',300);price=sc('折扣后单笔净收入','Net receipt per order','RMB/order',13);cost=sc('材料及包装','Materials and packaging','RMB/order',5);pick=sc('自提单额外履约支出','Incremental pickup cost','RMB/order',.5);deli=sc('配送单额外履约支出','Incremental delivery cost','RMB/order',3.5);fixed=sc('月固定现金支出','Fixed cash outlays','RMB/month',52000)
 sub=[]
 for share in [.4,.6,.8]:
  pp=sc('自提比例','Share of orders picked up','fraction',share);uc=so('每笔贡献','Contribution per order','RMB/order',price-cost-(pp*pick+(term(1)-pp)*deli));surp=so('固定支出后结余','Operating cash surplus','RMB/month',n*days*uc-fixed);so('日均保本单量','Break-even daily orders','orders/day',(fixed/(days*uc)).ceil());sub.append((uc,surp))
 so('高自提减基准现金结余','High minus base surplus','RMB/month',sub[2][1]-sub[1][1]);so('平均额外让利上限','Average discount headroom','RMB/order',sub[2][0]-sub[1][0]);ns=sc('分流日均交易笔数','Daily orders after diversion','orders/day',270);so('分流后月结余','Monthly surplus after diversion','RMB/month',ns*days*sub[1][0]-fixed);so('分流后保本所需贡献','Required contribution after diversion','RMB/order',fixed/(days*ns))
else:
 mix=sc('配送份额增加','Shift to delivery','fraction of total GMV',.05);gain=sc('配送收益率增幅','Delivery yield improvement','fraction of delivery GMV',.005);loss=sc('出行收益率降幅','Mobility yield reduction','fraction of mobility GMV',.01)
 gd=val('dgmv');gm=val('mgmv');dd=val('dprofit')/gd;mm=val('mprofit')/gm;both=so('实际两分部调整后收益','Actual combined segment earnings','US$ million',val('dprofit')+val('mprofit'));shift=(gm+gd)*mix
 so('转入配送的交易额','GMV shifted to delivery','US$ million',shift);so('结构变动后收益','Combined earnings after mix shift','US$ million',both+shift*(dd-mm));so('结构变动的差额','Difference from mix shift','US$ million',shift*(dd-mm))
 so('配送收益率改善后','Combined after delivery yield uplift','US$ million',both+gd*gain);so('配送收益增量','Delivery earnings impact','US$ million',gd*gain)
 so('出行收益率压缩后','Combined after mobility yield decline','US$ million',both-gm*loss);so('出行收益降幅','Lost mobility earnings','US$ million',gm*loss);so('配送需提高的收益率','Delivery uplift to offset lost earnings','percentage points',gm*loss/gd*100)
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

