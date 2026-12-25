"""Editable 36-month production model and 42-month collection horizon, with disclosed source tables."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def main():
 b=Book(ROOT,ROOT/'output'/'consumer_electronics_supply_chain_evidence.xlsx','消费电子供应链与精密制造研究')
 b.guide.write_row(1,0,['使用方法 / Guide','黄色为作者情景输入，绿色为公式；每种情景分别计算3个生产年度与43个月（含M0）。M0投设备，M1–36生产，M2–37领用，领用后3或5个月回款。若改变账期超出M42，须延长模型窗口；月末缺口不代表月内峰值。'],b.wrap);b.guide.set_row(1,76)
 import_all(b);pr=records(ROOT/'data/scenario_parameters.csv');sr=records(ROOT/'data/scenario_summary.csv');mr=records(ROOT/'data/scenario_monthly.csv');pc=list(pr[0]);mc=list(mr[0]);SC='可编辑生产参数';MO='逐月现金计算';AN='年度项目贡献';SU='五种资金情景';idx={r['scenario']:i for i,r in enumerate(sr)}
 P=b.sheet(SC,pc,h=65);pref=lambda i,y,k:f"'{SC}'!{xl_col_to_name(pc.index(k))}{i*3+y+2}"
 for i,r in enumerate(pr,1):
  k=idx[r['scenario']];y=int(r['production_year'])-1
  for j,field in enumerate(pc):
   v=numeric(r[field])
   if y and field in ('collection_delay_after_withdrawal_months','annual_price_decline','monthly_capacity_starts','material_per_start_rmb','process_per_start_rmb','delivery_per_withdrawn_unit_rmb','monthly_fixed_cash_rmb','equipment_capex_rmb','depreciation_months','withdrawal_delay_months'):
    f='='+pref(k,0,field);b.formula(P,i,j,f,v);b.addcheck(SC,r['scenario']+' Y'+str(y+1),field,v,v,f"'{SC}'!{xl_col_to_name(j)}{i+1}")
   elif y and field=='unit_price_rmb':
    f=f'={pref(k,0,field)}*(1-{pref(k,0,"annual_price_decline")})^{y}';b.formula(P,i,j,f,v);b.addcheck(SC,r['scenario']+' Y'+str(y+1),field,v,v,f"'{SC}'!{xl_col_to_name(j)}{i+1}")
   else:b.put(P,i,j,v,b.input if field not in ('scenario','production_year') else None)
 def vals(r,f):return {k:numeric(r[k]) for k in f}
 def month(r,c):
  i=idx[r['scenario']];m=int(r['month']);mm=c['month'];beg=i*43+2;end=beg+42
  def rg(k):return f'{xl_col_to_name(mc.index(k))}{beg}:{xl_col_to_name(mc.index(k))}{end}'
  def prm(k):return f'INDEX({xl_col_to_name(pc.index(k))}{i*3+2}:{xl_col_to_name(pc.index(k))}{i*3+4},MAX(1,MIN(3,1+INT(({mm}-1)/12))))' 
  # Qualify ranges to the editable parameter worksheet.
  def yy(k):return f'INDEX(\'{SC}\'!{xl_col_to_name(pc.index(k))}{i*3+2}:{xl_col_to_name(pc.index(k))}{i*3+4},MAX(1,MIN(3,1+INT(({mm}-1)/12))))'
  def prev(k,lag):return f'SUMIF({rg("month")},{mm}-({lag}),{rg(k)})'
  delay=pref(i,0,'withdrawal_delay_months');collection=pref(i,0,'collection_delay_after_withdrawal_months')
  # Price is generated for the production year of the withdrawn batch.
  w_year=f'MAX(1,MIN(3,1+INT(({mm}-{delay}-1)/12)))'
  prices=f"'{SC}'!{xl_col_to_name(pc.index('unit_price_rmb'))}{i*3+2}:{xl_col_to_name(pc.index('unit_price_rmb'))}{i*3+4}"
  f={'starts':f'IF(AND({mm}>=1,{mm}<=36),{yy("monthly_starts")},0)','good_units':f'{c["starts"]}*{yy("yield")}','withdrawals':prev('good_units',delay),'withdrawal_price_rmb':f'IF(AND({mm}-{delay}>=1,{mm}-{delay}<=36),INDEX({prices},{w_year}),0)','recognized_model_revenue_rmb':f'{c["withdrawals"]}*{c["withdrawal_price_rmb"]}','cash_receipts_rmb':prev('recognized_model_revenue_rmb',collection),'manufacturing_cash_rmb':f'{c["starts"]}*({yy("material_per_start_rmb")}+{yy("process_per_start_rmb")})','fixed_cash_rmb':f'IF(AND({mm}>=1,{mm}<=36),{yy("monthly_fixed_cash_rmb")},0)','delivery_cash_rmb':f'{c["withdrawals"]}*{pref(i,0,"delivery_per_withdrawn_unit_rmb")}','equipment_cash_rmb':f'IF({mm}=0,{pref(i,0,"equipment_capex_rmb")},0)','net_cash_rmb':f'{c["cash_receipts_rmb"]}-{c["manufacturing_cash_rmb"]}-{c["fixed_cash_rmb"]}-{c["delivery_cash_rmb"]}-{c["equipment_cash_rmb"]}','last_batch_paid_production_cost_rmb':c['manufacturing_cash_rmb']}
  f['cumulative_cash_rmb']=c['net_cash_rmb'] if m==0 else f'{xl_col_to_name(mc.index("cumulative_cash_rmb"))}{beg+m-1}+{c["net_cash_rmb"]}'
  f['receivables_rmb']=c['recognized_model_revenue_rmb']+'-'+c['cash_receipts_rmb'] if m==0 else f'{xl_col_to_name(mc.index("receivables_rmb"))}{beg+m-1}+{c["recognized_model_revenue_rmb"]}-{c["cash_receipts_rmb"]}'
  return vals(r,f),{k:'='+v for k,v in f.items()}
 b.scenarios(MO,'scenario_monthly.csv',{'month'},month)
 def annual(r,c):
  i=idx[r['scenario']];y=int(r['production_year'])-1;f={'starts':pref(i,y,'monthly_starts')+'*12','good_units':c['starts']+'*'+pref(i,y,'yield'),'unit_price_rmb':pref(i,y,'unit_price_rmb'),'eventual_revenue_rmb':c['good_units']+'*'+c['unit_price_rmb'],'manufacturing_cash_rmb':f'{c["starts"]}*({pref(i,y,"material_per_start_rmb")}+{pref(i,y,"process_per_start_rmb")})','delivery_cash_rmb':c['good_units']+'*'+pref(i,y,'delivery_per_withdrawn_unit_rmb'),'fixed_cash_rmb':pref(i,y,'monthly_fixed_cash_rmb')+'*12','depreciation_rmb':pref(i,y,'equipment_capex_rmb')+'/'+pref(i,y,'depreciation_months')+'*12'}
  f['eventual_contribution_after_depreciation_rmb']='-'.join(c[k] for k in ['eventual_revenue_rmb','manufacturing_cash_rmb','delivery_cash_rmb','fixed_cash_rmb','depreciation_rmb'])
  return vals(r,f),{k:'='+v for k,v in f.items()}
 b.scenarios(AN,'cohort_annual.csv',{},annual)
 # The first nonnegative month can be text when the scenario does not reach it; give
 # that field an actual explicit formula and independently check the string.
 cols=list(sr[0]);S=b.sheet(SU,cols,h=68)
 for j,k in enumerate(cols):S.set_column(j,j,max(17,min(40,len(k)+2)))
 for n,r in enumerate(sr,1):
  i=idx[r['scenario']];first=i*43+2;last=first+42
  def ma(k,m):return f"'{MO}'!{xl_col_to_name(mc.index(k))}{first+m}"
  rr=f"'{MO}'!{xl_col_to_name(mc.index('cumulative_cash_rmb'))}{first}:{xl_col_to_name(mc.index('cumulative_cash_rmb'))}{last}"
  mrr=f"'{MO}'!{xl_col_to_name(mc.index('month'))}{first}:{xl_col_to_name(mc.index('month'))}{last}"
  f={'collection_delay_months':pref(i,0,'collection_delay_after_withdrawal_months'),'annual_price_decline':pref(i,0,'annual_price_decline'),'month_of_minimum_monthend_cash':f'INDEX({mrr},MATCH(MIN({rr}),{rr},0))','minimum_monthend_cash_rmb':f'MIN({rr})','m36_cash_rmb':ma('cumulative_cash_rmb',36),'closed_project_cash_rmb':ma('cumulative_cash_rmb',42),'m36_receivables_rmb':ma('receivables_rmb',36),'m36_last_batch_paid_production_cost_rmb':ma('last_batch_paid_production_cost_rmb',36)}
  for y in range(3):f[f'monthly_starts_y{y+1}']=pref(i,y,'monthly_starts');f[f'yield_y{y+1}']=pref(i,y,'yield')
  t='"not reached"'
  for m in range(42,0,-1):t=f'IF({ma("cumulative_cash_rmb",m)}>=0,{m},{t})'
  f['first_nonnegative_month']=t
  for j,k in enumerate(cols):
   v=numeric(r[k])
   if k not in f:b.put(S,n,j,v);continue
   b.formula(S,n,j,'='+f[k],v);ref=f"'{SU}'!{xl_col_to_name(j)}{n+1}"
   if isinstance(v,str):
    q=b.q;b.q+=1;b.check.write_row(q,0,[SU,r['scenario'],k],b.wrap);b.put(b.check,q,3,v);b.formula(b.check,q,4,'='+ref,v);b.formula(b.check,q,5,f'=D{q+1}=E{q+1}',True)
   else:b.addcheck(SU,r['scenario'],k,v,v,ref)
 # Public product gross profit and margins where both amounts disclosed.
 def product(r,c):
  if not r['cost_rmb']:return {},{}
  p=D(r['revenue_rmb'])-D(r['cost_rmb']);return {'gross_profit_rmb':p,'gross_margin_pct':p/D(r['revenue_rmb'])*100},{'gross_profit_rmb':f'={c["revenue_rmb"]}-{c["cost_rmb"]}','gross_margin_pct':f'={c["gross_profit_rmb"]}/{c["revenue_rmb"]}*100'}
 b.scenarios('产品毛利复算','product_financials.csv',{},product)
 # Constant annual price decline that produces zero closed project contribution.
 t=records(ROOT/'data/price_threshold.csv')[0]
 W=b.sheet('基准年降价门槛',['metric','value','unit / formula'],[48,28,94]);ac=list(records(ROOT/'data/cohort_annual.csv')[0])
 def aa(y,k):return f"'{AN}'!{xl_col_to_name(ac.index(k))}{y+2}"
 # x = 1-d; A*x^2+B*x+C=0. Sum all three original fixed production-cohort costs.
 costs='+'.join(aa(y,k) for y in range(3) for k in ('manufacturing_cash_rmb','delivery_cash_rmb','fixed_cash_rmb','depreciation_rmb'))
 terms=[('A',f'{aa(2,"good_units")}*{aa(0,"unit_price_rmb")}',54720000),('B',f'{aa(1,"good_units")}*{aa(0,"unit_price_rmb")}',46656000),('C',f'{aa(0,"good_units")}*{aa(0,"unit_price_rmb")}-({costs})',34560000-127392000)]
 for j,(label,f,val) in enumerate(terms,1):W.write(j,0,label);b.formula(W,j,1,'='+f,val);W.write(j,2,f)
 v=numeric(t['value']);W.write(4,0,t['metric']);b.formula(W,4,1,'=1-(-B3+SQRT(B3^2-4*B2*B4))/(2*B2)',v);W.write(4,2,t['scope']);b.addcheck('基准年降价门槛',t['metric'],'value',v,v,"'基准年降价门槛'!B5")
 W.set_column(1,1,28,b.w.add_format({'num_format':'0.000000%','font_color':'#000000'}))
 b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
