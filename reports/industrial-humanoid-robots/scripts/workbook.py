"""Editable evidence workbook: all scenario formulas are generated from CSV assumptions.
Disclosure rows are kept distinct from examples. All cached outputs use independent Decimal arithmetic.
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_FLOOR, ROUND_CEILING
import re,csv,math
import xlsxwriter as X
from xlsxwriter.utility import xl_col_to_name
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
def read(name):
 p=DATA/name if not isinstance(name,Path) else name
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def num(v):
 if v is None or v=='':return None
 if v in ('True','False'):return v=='True'
 if re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:\.\d+)?',v):return float(v) if '.' in v else int(v)
 return v
def d(r,k):return D(r[k])
def calc_tco(r):
 v=lambda k:d(r,k)
 h=v('shifts')*v('days')*v('hours_per_shift');eff=h*v('effective_work_ratio')
 cap=(eff*3600/v('cycle_seconds')*v('acceptance_ratio')).to_integral_value(rounding=ROUND_FLOOR)
 demand=v('annual_demand_units');out=min(cap,demand);short=demand-out
 dep=(v('equipment_wanyuan')+v('integration_wanyuan'))/v('life_years')
 staff=v('shifts')*v('fte_per_shift')*v('wages_wanyuan_per_fte_year')
 energy=h*v('avg_facility_kw')*v('electricity_rmb_kwh')/10000
 cash=v('maintenance_wanyuan')+v('safety_software_wanyuan')+staff+energy
 total=dep+cash
 return [h,eff,cap,out,short,dep,staff,energy,cash,total,total*10000/out if out else D(0),short==0]

class Book:
 def __init__(self,p):
  self.w=X.Workbook(p,{'strings_to_urls':False,'strings_to_formulas':False});self.w.set_properties({'title':'工业人形机器人研究 · 证据与复算','author':'Weltin Shao','comments':'公开证据与作者假设单独列示。'})
  self.h=self.w.add_format({'bold':True,'bg_color':'#F3F0E5','font_color':'#000000','text_wrap':True,'valign':'vcenter','bottom':1,'bottom_color':'#728087'})
  self.f=self.w.add_format({'bg_color':'#E8F0EC','font_color':'#000000','num_format':'#,##0.0000;-#,##0.0000;0.0000'})
  self.i=self.w.add_format({'bg_color':'#FFF1CD','font_color':'#000000','num_format':'#,##0.####;-#,##0.####;0'})
  self.raw=self.w.add_format({'font_color':'#000000','num_format':'#,##0.####;-#,##0.####;0'})
  self.p=self.w.add_format({'font_color':'#000000','text_wrap':True,'valign':'top'})
  self.url=self.w.add_format({'font_color':'#000000','underline':1,'text_wrap':True,'valign':'top'})
  self.b=self.w.add_format({'bg_color':'#E8F0EC','font_color':'#000000'})
  self.chk=self.w.add_worksheet('CSV复算对照');self.chk.write_row(0,0,['模型','情景/期间','指标','CSV原结果','公式结果','差额/一致性'],self.h);self.chk.set_column(0,2,28);self.chk.set_column(3,5,19);self.chk.freeze_panes(1,1);self.k=1;self.source_map={}
 def sh(self,name,head,widths=None,h=49):
  s=self.w.add_worksheet(name);s.write_row(0,0,head,self.h);s.set_row(0,h);s.freeze_panes(1,1)
  for c in range(len(head)):s.set_column(c,c,widths[c] if widths and c<len(widths) else 16)
  return s
 def fval(self,s,row,col,formula,v):
  vv=bool(v) if isinstance(v,bool) else float(v) if isinstance(v,D) else v
  s.write_formula(row,col,formula,self.b if isinstance(v,(str,bool)) else self.f,vv)
 def check(self,group,case,key,expected,actual,ref):
  if isinstance(actual,bool):assert actual==expected
  else:assert math.isclose(float(expected),float(actual),rel_tol=1e-8,abs_tol=1e-7),(group,case,key,expected,actual)
  j=self.k;self.k+=1;s=self.chk;s.write_row(j,0,[group,case,key],self.p)
  if isinstance(actual,bool):s.write_boolean(j,3,expected);self.fval(s,j,4,'='+ref,actual);self.fval(s,j,5,f'=D{j+1}=E{j+1}',True)
  else:s.write_number(j,3,float(expected),self.raw);self.fval(s,j,4,'='+ref,actual);self.fval(s,j,5,f'=E{j+1}-D{j+1}',float(actual)-float(expected))
 def import_csv(self,p,name):
  rs=read(p)
  if not rs:return
  ns=name[:31];i=1
  while self.w.get_worksheet_by_name(ns):i+=1;ns=(name[:26]+str(i))[:31]
  cols=list(rs[0]);s=self.sh(ns,cols,[],h=39)
  for j,k in enumerate(cols):
   width=95 if 'url' in k.lower() or '链接' in k else 46 if max((len(str(x.get(k,''))) for x in rs),default=0)>36 else min(35,max(14,len(k)+2))
   s.set_column(j,j,width)
  for i,r in enumerate(rs,1):
   for j,k in enumerate(cols):
    a=num(r.get(k))
    if a is None:continue
    if isinstance(a,str) and a.startswith(('https://','http://')) and len(a)<2048:s.write_url(i,j,a,self.url,string=a)
    elif isinstance(a,bool):s.write_boolean(i,j,a)
    elif isinstance(a,(int,float)):s.write_number(i,j,a,self.raw)
    else:s.write_string(i,j,str(a),self.p)
   s.set_row(i,43 if any(len(str(v))>80 for v in r.values()) else 27)
  s.autofilter(0,0,len(rs),len(cols)-1)
  self.source_map[p.stem]=(ns,rs,cols)
  return ns,len(rs),', '.join(cols)
 def ref(self,stem,row,col):
  ns,rs,cols=self.source_map[stem];return "'"+ns+"'!"+xl_col_to_name(cols.index(col))+str(row+2)

def model_tco(b):
 inputs=['shifts','days','hours_per_shift','annual_demand_units','equipment_wanyuan','integration_wanyuan','life_years','maintenance_wanyuan','safety_software_wanyuan','fte_per_shift','wages_wanyuan_per_fte_year','avg_facility_kw','electricity_rmb_kwh','effective_work_ratio','cycle_seconds','acceptance_ratio']
 outputs=['scheduled_hours','potential_effective_hours','capacity_good_units_floor','actual_good_units','shortfall_units','annual_depreciation_wanyuan','annual_staff_wanyuan','annual_energy_wanyuan','annual_cash_opex_wanyuan','annual_total_wanyuan','cost_rmb_per_good_unit','feasible']
 labels=['情景 ID','方案','班次','年工作日','每班小时','年度需求件数','购置价（万元）','集成成本（万元）','使用年限','年维保（万元）','年安全与软件（万元）','每班人力FTE','每FTE年人工（万元）','设施平均排班功率（kW）','电价（元/kWh）','有效作业比例','完整周期（秒/件）','验收率','计划工时（h）','有效工时（h）','理论达标产能（件）','实际合格件数','缺口（件）','年折旧及集成摊销（万元）','年人工（万元）','年电费（万元）','年现金运营成本（万元）','年总成本（万元）','元/合格箱','满足全部需求']
 s=b.sh('TCO情景复算',labels,[31,17]+[15]*28,h=62);rr=read('tco_scenarios.csv');idx={};calcs={}
 for k,r in enumerate(rr,1):
  pos=k+1;idx[r['scenario_id']]=pos;v=calc_tco(r);calcs[r['scenario_id']]=v
  s.write(k,0,r['scenario_id']);s.write(k,1,r['scheme']);s.write_row(k,2,[float(r[z]) for z in inputs],b.i)
  f=[f'=C{pos}*D{pos}*E{pos}',f'=S{pos}*P{pos}',f'=ROUNDDOWN(ROUND(T{pos}*3600/Q{pos}*R{pos},9),0)',f'=MIN(F{pos},U{pos})',f'=F{pos}-V{pos}',f'=(G{pos}+H{pos})/I{pos}',f'=C{pos}*L{pos}*M{pos}',f'=S{pos}*N{pos}*O{pos}/10000',f'=J{pos}+K{pos}+Y{pos}+Z{pos}',f'=X{pos}+AA{pos}',f'=IF(V{pos}>0,AB{pos}*10000/V{pos},"")',f'=W{pos}=0']
  for j,(key,formula,z) in enumerate(zip(outputs,f,v),18):
   expected=(r[key]=='True') if isinstance(z,bool) else D(r[key])
   b.fval(s,k,j,formula,z);b.check('TCO',r['scenario_id'],key,expected,z,"'TCO情景复算'!"+xl_col_to_name(j)+str(pos))
  if not v[-1]:s.set_row(k,34)
 s.data_validation(1,15,len(rr),15,{'validate':'decimal','criteria':'between','minimum':0,'maximum':1})
 s.data_validation(1,17,len(rr),17,{'validate':'decimal','criteria':'between','minimum':0,'maximum':1})
 s.data_validation(1,16,len(rr),16,{'validate':'decimal','criteria':'>','value':0})
 q=b.sh('TCO门槛',['情景','对照','人形现金运营费（万元）','对照年总成本（万元）','人形集成（万元）','寿命（年）','人形本体成本持平上限（万元）'],[15,18,22,22,22,15,24])
 for j,r in enumerate(read('tco_price_parity.csv'),1):
  sh=int(r['shifts']);sid='Base_'+str(sh)+'shift_Humanoid';kcom='Manual' if r['comparator']=='人工' else 'Mobile_arm';cid='Base_'+str(sh)+'shift_'+kcom
  hri=idx[sid];cri=idx[cid];h=rr[hri-2];v=calcs[sid];u=calcs[cid]
  q.write_row(j,0,[sh,r['comparator']])
  for jcol,(col,cell,row,val) in enumerate([('C','AA',hri,v[8]),('D','AB',cri,u[9]),('E','H',hri,D(h['integration_wanyuan'])),('F','I',hri,D(h['life_years']))],2):b.fval(q,j,jcol,"='TCO情景复算'!"+cell+str(row),val)
  res=D(h['life_years'])*(u[9]-v[8])-D(h['integration_wanyuan']);pos=j+1;b.fval(q,j,6,f'=F{pos}*(D{pos}-C{pos})-E{pos}',res);b.check('TCO价格门槛',str(sh)+'班',r['comparator'],D(r['result']),res,"'TCO门槛'!G"+str(pos))
 p=6;q.write_row(p,0,['双班人形有效比例下界','两方案同需求时才比较'],b.h)
 h=idx['Base_2shift_Humanoid'];a=idx['Base_2shift_Manual']
 hrow=rr[h-2];arow=rr[a-2];hv=calcs['Base_2shift_Humanoid'];av=calcs['Base_2shift_Manual']
 utilization=D(hrow['annual_demand_units'])*D(hrow['cycle_seconds'])/(hv[0]*3600*D(hrow['acceptance_ratio']))
 inv=D(hrow['equipment_wanyuan'])+D(hrow['integration_wanyuan'])-D(arow['equipment_wanyuan'])-D(arow['integration_wanyuan'])
 save=av[8]-hv[8];pb=inv/save
 q.write(7,0,'有效工时比例');q.write(8,0,'增量投入（万元）');q.write(9,0,'增量年现金节省');q.write(10,0,'增量简单回收年')
 t="'TCO情景复算'!"
 form=[f'={t}F{h}*{t}Q{h}/({t}S{h}*3600*{t}R{h})',f'={t}G{h}+{t}H{h}-{t}G{a}-{t}H{a}',f'={t}AA{a}-{t}AA{h}','=G9/G10']
 for j,(r,fo,val) in enumerate(zip(read('tco_thresholds.csv'),form,[utilization,inv,save,pb]),7):
  b.fval(q,j,6,fo,val);b.check('TCO敏感性',r['scope'],r['metric'],D(r['result']),val,"'TCO门槛'!G"+str(j+1))
 return rr

def model_supplier(b):
 unit={r['metric']:D(r['value']) for r in read('technical_supplier_unit.csv')}
 base=read('technical_supplier_scenario.csv');first=base[1];pr=base[0]
 par=b.sh('供应商现金假设',['参数','值','单位或说明'],[40,20,64])
 data=[('验收售价',unit['assumed_sale_price'],'万元/验收台'),('制造成本',unit['manufacturing_cash_cost'],'万元/安装台'),('验收服务成本',unit['deployment_cash_cost'],'万元/验收台'),('年固定现金支出',unit['annual_fixed_cash_cost'],'万元/年'),('制造前一月预付比例',D(pr['prepay_fraction']),'比例'),('月安装',D(first['installed_units']),'台/月'),('月验收',D(first['accepted_units']),'台/月'),('观察期',D(12),'月；年末不为次年预付')]
 for j,(l,v,u) in enumerate(data,1):par.write(j,0,l);par.write_number(j,1,float(v),b.i);par.write(j,2,u,b.p)
 p="'供应商现金假设'!$B$"
 s=b.sh('供应商现金月度复算',['月份','安装量','验收量','下一月安装量','本月前付已用（万）','安装时支付制造余额（万）','为下月预付（万）','验收服务支付（万）','固定现金支出（万）','当月支付合计（万）','次月回款（万）','隔两月回款（万）','隔三月回款（万）','次月回款余额（万）','两月后回款余额（万）','三月后回款余额（万）','累计安装','累计验收','待验收台','待验收设备制造费（万）','一月账期末应收（万）','两月账期末应收（万）','三月账期末应收（万）','期末制造预付（万）','验收贡献扣固定（万）','累计扣固定贡献（万）','1月账期先付后收余额（万）','2月账期先付后收余额（万）','3月账期先付后收余额（万）'],[11]+[17]*28,64)
 cost=D(0);cum=[D(0)]*3;inp={};hist=[];outputs=[]
 for i,r in enumerate(base,1):
  m=int(r['month']);z=i+1;prev=z-1;price=unit['assumed_sale_price'];man=unit['manufacturing_cash_cost'];serv=unit['deployment_cash_cost'];fixed=unit['annual_fixed_cash_cost']/12;frac=D(pr['prepay_fraction'])
  ins=D(0) if m==0 else D(first['installed_units']);acc=D(0) if m==0 else D(first['accepted_units']);nxt=D(0) if m==12 else D(first['installed_units']);dep=ins*man*frac;on=ins*man*(1-frac);pre=nxt*man*frac;svp=acc*serv;fm=0 if m==0 else fixed;pmt=on+pre+svp+fm
  hist.append(acc);receipts=[hist[m-l]*price if m>=l else D(0) for l in (1,2,3)];opening=list(cum);firstpay=[v-pmt for v in opening];cum=[v+rec-pmt for v,rec in zip(cum,receipts)];ci=ins*m;ca=acc*m;pend=ci-ca;ar=[sum(hist[max(0,m-l+1):m+1])*price for l in (1,2,3)];con=acc*(price-man-serv)-fm;cost+=con
  s.write_number(i,0,m)
  vals=[ins,acc,nxt,dep,on,pre,svp,fm,pmt,*receipts,*cum,ci,ca,pend,pend*man,*ar,pre,con,cost,*firstpay]
  f=[f'=IF(A{z}=0,0,{p}7)',f'=IF(A{z}=0,0,{p}8)',f'=IF(A{z}<{p}9,{p}7,0)',f'=B{z}*{p}3*{p}6',f'=B{z}*{p}3*(1-{p}6)',f'=D{z}*{p}3*{p}6',f'=C{z}*{p}4',f'=IF(A{z}=0,0,{p}5/{p}9)',f'=SUM(F{z}:I{z})']
  for l in (1,2,3):f.append(f'=IF(A{z}>={l},INDEX($C$2:$C$14,A{z}-{l}+1)*{p}2,0)')
  for l,rc in enumerate('KLM'):
   bal='NOP'[l];f.append(f'={rc}{z}-J{z}'+(f'+{bal}{prev}' if m else ''))
  f.extend([f'=SUM($B$2:B{z})',f'=SUM($C$2:C{z})',f'=Q{z}-R{z}',f'=S{z}*{p}3'])
  for l in (1,2,3):f.append(f'=SUM(INDEX($C$2:$C$14,MAX(1,A{z}-{l}+2)):C{z})*{p}2')
  f.extend([f'=G{z}',f'=C{z}*({p}2-{p}3-{p}4)-I{z}',f'=SUM($Y$2:Y{z})'])
  for cc in 'NOP':f.append(f'={cc}{prev}-J{z}' if m else f'=-J{z}')
  assert len(vals)==len(f)==28
  for j,(fo,val) in enumerate(zip(f,vals),1):b.fval(s,i,j,fo,val)
  keys=['installed_units','accepted_units','next_month_installed_units','previous_prepaid_used_wanyuan','current_install_manufacturing_payment_wanyuan','next_month_prepayment_wanyuan','acceptance_service_payment_wanyuan','fixed_operating_payment_wanyuan','total_payment_wanyuan','customer_receipt_wanyuan',None,None,'cumulative_cash_change_wanyuan',None,None,'cumulative_installed_units','cumulative_accepted_units','pending_acceptance_units','pending_manufacturing_cost_wanyuan','customer_receivable_wanyuan',None,None,'manufacturing_prepayment_end_wanyuan','current_contribution_after_fixed_wanyuan','cumulative_contribution_after_fixed_wanyuan']
  for j,(key,val) in enumerate(zip(keys,vals),1):
   if key:b.check('供应商月度模型',m,key,D(r[key]),val,"'供应商现金月度复算'!"+xl_col_to_name(j)+str(z))
  outputs.append({'month':m,'bal':list(cum),'receipts':list(receipts),'ar':ar,'firstpay':firstpay})
 p0=17;t=b.sh('供应商回款敏感性',['账期（月）','月末峰值资金缺口（万元）','年末累计净现金（万元）','年末应收（万元）','月末最大缺口月','先付后收最深余额（万元）','先付后收峰值月','说明'],[14,25,25,25,20,24,20,55])
 for j,delay in enumerate((1,2,3),1):
  t.write(j,0,delay);cc='NOP'[j-1];ar='UVW'[j-1];tag="'供应商现金月度复算'!"
  b.fval(t,j,1,f'=-MIN({tag}{cc}2:{cc}14)',-min(o["bal"][j-1] for o in outputs));b.fval(t,j,2,f'={tag}{cc}14',outputs[-1]['bal'][j-1]);b.fval(t,j,3,f'={tag}{ar}14',outputs[-1]['ar'][j-1])
  ff=['AA','AB','AC'][j-1];ms=min(o['bal'][j-1] for o in outputs);fms=min(o['firstpay'][j-1] for o in outputs)
  b.fval(t,j,4,f'=MATCH(MIN({tag}{cc}2:{cc}14),{tag}{cc}2:{cc}14,0)-1',next(o['month'] for o in outputs if o['bal'][j-1]==ms))
  b.fval(t,j,5,f'=MIN({tag}{ff}2:{ff}14)',fms);b.fval(t,j,6,f'=MATCH(MIN({tag}{ff}2:{ff}14),{tag}{ff}2:{ff}14,0)-1',next(o['month'] for o in outputs if o['firstpay'][j-1]==fms));t.write(j,7,'月内先付款后回款仅为压力假设。',b.p)
  if (DATA/'technical_supplier_cash_delay_summary.csv').exists():
   cr=read('technical_supplier_cash_delay_summary.csv')[j-1]
   for key,val,ref in [('max_month_end_cash_wanyuan',ms,'B'),('year_end_cash_wanyuan',outputs[-1]['bal'][j-1],'C'),('year_end_receivables_wanyuan',outputs[-1]['ar'][j-1],'D'),('max_payments_first_cash_wanyuan',fms,'F')]:
    if key=='max_month_end_cash_wanyuan':b.check('回款敏感性',j,key,-D(cr[key]),-val,"'供应商回款敏感性'!"+ref+str(j+1))
    else:b.check('回款敏感性',j,key,D(cr[key]),val,"'供应商回款敏感性'!"+ref+str(j+1))
 if (DATA/'technical_supplier_cash_delays.csv').exists():
  for row in read('technical_supplier_cash_delays.csv'):
   lag=int(row['receipt_lag_months']);m=int(row['month']);o=outputs[m];r0=m+2
   for f0,vv,col in [('month_end_cumulative_cash_wanyuan',o['bal'][lag-1],'NOP'[lag-1]),('customer_receipts_wanyuan',o['receipts'][lag-1],'KLM'[lag-1]),('receivables_wanyuan',o['ar'][lag-1],'UVW'[lag-1]),('cash_if_payments_before_receipts_wanyuan',o['firstpay'][lag-1],['AA','AB','AC'][lag-1])]:
    b.check('分账期逐月',f'{lag}月账期/月{m}',f0,D(row[f0]),vv,"'供应商现金月度复算'!"+col+str(r0))
 t.write_row(6,0,['阈值和年累计结果','值（公式）','单位'],b.h)
 items=[('验收单台贡献',f'={p}2-{p}3-{p}4',unit['unit_contribution'],'万元/验收台'),('盈亏平衡验收量',f'=ROUNDUP({p}5/B8,0)',unit['annual_breakeven_accepted_units'],'台/年'),('80%验收率对应安装量',f'=ROUNDUP(B9/({p}8/{p}7),0)',unit['annual_breakeven_installed_units_at_80pct'],'台/年'),('全年验收收入',f'={p}8*{p}9*{p}2',unit['annual_accepted_revenue'],'万元'),('全年扣固定后贡献',"='供应商现金月度复算'!Z14",unit['annual_contribution_after_fixed'],'万元'),('年末待验收制造成本',"='供应商现金月度复算'!T14",unit['annual_end_pending_cost'],'万元')]
 for j,(lab,fo,val,un) in enumerate(items,7):t.write(j,0,lab,b.p);b.fval(t,j,1,fo,val);t.write(j,2,un)
 return outputs

def actual_figures(b):
 # Disclosure amounts as exact thousands where available. The grouping is calculated, not a separate reported line.
 rs=b.source_map['chart_ifr_installations'][1];vals=[D(x['value_10000_units']) for x in rs];a,c,h=vals
 s=b.sh('市场层级复算',['口径','新增量（万台）','同级外部数量（万台）','中国占全球/中国厂商占境内（%）','数据说明'],[34,22,23,26,54])
 for i,(name,total,part,fi,fj) in enumerate([('全球',a,c,0,1),('中国境内',c,h,1,2)],1):
  s.write(i,0,name);b.fval(s,i,1,'='+b.ref('chart_ifr_installations',fj,'value_10000_units'),part);b.fval(s,i,2,'='+b.ref('chart_ifr_installations',fi,'value_10000_units')+f'-B{i+1}',total-part);b.fval(s,i,3,f'=B{i+1}/(B{i+1}+C{i+1})*100',part/total*100);s.write(i,4,'由IFR公告舍入量计算，非人形机器人份额。',b.p)
 rs=b.source_map['chart_ubtech_cash_bridge'][1];v=[D(r['amount_rmb_thousand']) for r in rs];assert sum(v[:-1])==v[-1]
 s=b.sh('优必选现金桥复算',['2026H1合并项目','原始千元/汇总千元','人民币百万元','累计人民币百万元','证据类型'],[29,23,23,23,54]);acc=D(0)
 for j,(r,z) in enumerate(zip(rs,v),1):
  s.write(j,0,r['metric']);frm='='+b.ref('chart_ubtech_cash_bridge',j-1,'amount_rmb_thousand') if j!=5 else '='+b.ref('chart_ubtech_cash_bridge',5,'amount_rmb_thousand')+'-SUM(B2:B5)';b.fval(s,j,1,frm,z);b.fval(s,j,2,f'=B{j+1}/1000',z/1000);acc=z if j in (1,6) else acc+z;b.fval(s,j,3,f'=C{j+1}' if j in (1,6) else f'=D{j}+C{j+1}',acc/1000);s.write(j,4,r['classification'],b.p)
def company_calcs(b):
 s=b.sh('公司实证复算',['公司及指标','公式结果','单位','来源与口径'],[42,22,19,70]);n=1
 def c(id,period,metric):
  rc=b.source_map['company_evidence'][1]
  i,r=next((i,r) for i,r in enumerate(rc) if r['source_id']==id and r['期间']==period and r['指标']==metric)
  return b.ref('company_evidence',i,'原始值或计算值'),D(r['原始值或计算值'])
 def m(id):
  rc=b.source_map['market_evidence'][1];i,r=next((i,r) for i,r in enumerate(rc) if r['evidence_id']==id)
  return b.ref('market_evidence',i,'value'),D(r['value'])
 def add(name,fo,val,unit,note):
  nonlocal n
  s.write(n,0,name,b.p);b.fval(s,n,1,'='+fo,val);s.write(n,2,unit);s.write(n,3,note,b.p);s.set_row(n,33);n+=1
 # The ratios use precisely the disclosed denominator for each period.
 a,x=c('C01','2026H1','超过10%集团收入的客户贡献');z,y=c('C01','2026H1','营业收入')
 add('优必选单个主要客户占集团收入',f'{a}/{z}*100',x/y*100,'%','C01合并收入；不等于工业Walker客户份额。')
 for period in ('2025H1','2026H1'):
  a,x=c('C01',period,'全尺寸具身智能人形机器人产品及服务收入');z,y=c('C01',period,'营业收入')
  add('优必选'+period+'全尺寸人形产品及服务收入占比',f'{a}/{z}*100',x/y*100,'%','C01产品与服务收入跨场景，集团为分母。')
 for label in ('具身智能机器人收入','六轴协作机器人收入'):
  a,x=c('C02','2026H1',label);b0,y=c('C02','2025H1',label);cc,v=c('C02','2026H1','营业收入');dd,w=c('C02','2025H1','营业收入')
  add('越疆'+label+'占新增集团收入',f'({a}-{b0})/({cc}-{dd})*100',(x-y)/(v-w)*100,'%','C02以同比新增收入为分母，不是总收入份额。')
 a,x=c('C03','FY2025','人形机器人出货量');dd,y=c('C03','FY2025','人形机器人销量');add('宇树FY2025人形出货与销量差',f'{a}-{dd}',x-y,'台','披露数量不同，不能直接认定差额全部是滞销存货。')
 a,x=c('C03','FY2025 vs FY2024','人形收入销量变动影响');dd,y=c('C03','FY2025 vs FY2024','人形收入单价变动影响');add('宇树FY2025人形收入同比净增额',f'{a}+{dd}',x+y,'人民币万元','招股书原量价贡献按同一口径相加。')
 for period,ids in [('2025前9月',[66,67,68,69,70,71,72]),('2026前9月',[75,76,77,78,79,80,81])]:
  r=[m('M-'+str(i).zfill(3)) for i in ids];tot=sum(v for ref,v in r[:4]);assert tot==r[4][1]
  add('Agility '+period+'收入分类合计','+'.join(ref for ref,v in r[:4]),tot,'美元','SEC S-1/A披露四类收入。')
  add('Agility '+period+'毛利润',r[4][0]+'-'+r[5][0],r[4][1]-r[5][1],'美元','SEC S-1/A净收入减营业成本；负数为毛亏。')
def build():
 p=ROOT/'output'/'工业人形机器人_研究底表与情景复算.xlsx';b=Book(p)
 g=b.sh('阅读指引',['项目','内容'],[25,100]);info=[('数据截至','2026 年 12 月'),('真实与假设','披露、作者将公开披露汇总计算、以及纯作者情景严格分离。可点击来源日志的具体原始链接。'),('TCO','同任务、质量和安全前提下比较单/双班。黄色是可改假设；绿色是公式。达标产能向下取整；实际产出取需求与合格产能的较小者。未达需求的成本不与已达约方案相比。'),('供应商现金','设备销售模式，客户购置价与供应商售价在各自模型内，不与服务租赁模式叠加。按制造前月预付30%、安装结款、验收月部署、验收后1/2/3月回款；现金余额按月底计。'),('CSV复算对照','表中差额为当前初始值下公式与原CSV独立结果的差额；改变黄色输入后差额会变化。'),('证据编号','主题证据表保留原核查ID；正文来源日志给出公开文献对应编号。工作簿中的模型不是实绩或公司预报。')]
 for j,(a,c) in enumerate(info,1):g.write(j,0,a,b.h);g.write(j,1,c,b.p);g.set_row(j,48)
 dct=b.sh('数据字典',['工作表','原始文件','记录数','原字段'],[35,45,12,100])
 tablemap={'source_log':'资料来源','chart_ifr_installations':'IFR原图数据','chart_ubtech_cash_bridge':'优必选原图数据','tco_scenarios':'TCO输入原表','tco_price_parity':'TCO门槛原表','tco_thresholds':'TCO敏感性原表','technical_supplier_scenario':'供应商现金原表','technical_supplier_unit':'供应商单台原表'}
 files=sorted([*ROOT.glob('*.csv'),*DATA.glob('*.csv')],key=lambda p:(p.stem!='source_log',p.name))
 for j,p0 in enumerate(files,1):
  q=b.import_csv(p0,tablemap.get(p0.stem,p0.stem))
  if q:
   name,cnt,cols=q;dct.write_row(j,0,[name,str(p0.relative_to(ROOT)),cnt,cols],b.p);dct.set_row(j,45)
 model_tco(b);out=model_supplier(b);actual_figures(b);company_calcs(b)
 # Optional later multi-lag source will be verified alongside these results.
 b.w.close()
 from openpyxl import load_workbook
 f=load_workbook(p,data_only=True,read_only=True);s=f['CSV复算对照']
 for row in s.iter_rows(min_row=2,values_only=True):
  if isinstance(row[5],bool):assert row[5]
  else:assert abs(row[5])<=1e-7,row
 print(p,len(f.sheetnames),'worksheets',b.k-1,'independent CSV checks')
if __name__=='__main__':build()
