"""Independent formula workbook for wireless earbuds contribution assumptions."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def calc_expr(row,c,ex,extra=None,refs=None):
 env={k:D(v) for k,v in row.items() if re.fullmatch(r'-?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?',v or '')};env.update(extra or {})
 env.update(CEILING=lambda v,m:ceil(v/m)*m)
 cell=dict(c);cell.update(refs or {});values={};forms={}
 for k,e in ex.items():
  v=eval(e,{'__builtins__':{}},env);env[k]=v;values[k]=v
  forms[k]='='+re.sub(r'\b[A-Za-z_][A-Za-z0-9_]*\b',lambda m:cell.get(m[0],m[0]),e).replace('**','^')
 return values,forms
def main():
 b=Book(ROOT,ROOT/'output'/'wireless_earbuds_brand_premium_evidence.xlsx','无线耳机品牌溢价研究')
 b.guide.write_row(1,0,['使用说明','真实市场统计、企业披露与作者情景分别保存；绿色为公式、黄色为可编辑输入。耳机公司披露涵盖多个产品形态；情景为同一品牌单款升级，不将公司财务直接作TWS单品利润。'],b.wrap);b.guide.set_row(1,55)
 b.guide.write_row(2,0,['模型口径','每笔初始订单考虑保留销量、折扣、渠道、回收、保修及履约。企业自家旧款被替换后扣除原贡献；固定增量投资只计一次。保本订单向上取整。'],b.wrap);b.guide.set_row(2,55)
 import_all(b)
 ex={'expected_sale_receipt':'(1-return_rate)*price*(1-discount)*(1-channel_fee)','expected_return_recovery':'return_rate*(recovery_gross-return_handling)','expected_warranty':'(1-return_rate)*warranty_probability_retained*warranty_case_cost','expected_contribution':'expected_sale_receipt+expected_return_recovery-manufacture_cost-delivery_cost-expected_warranty'}
 fn='base_sku.csv';rs=records(ROOT/'data'/fn);cols=list(rs[0]);nm='原款订单经济性'
 b.scenarios(nm,fn,set(cols)-set(ex),lambda r,c:calc_expr(r,c,ex))
 basen=D(rs[0]['expected_contribution']);br=f"'{nm}'!{xl_col_to_name(cols.index('expected_contribution'))}2"
 ext=dict(ex);ext.pop('expected_contribution');ext.update(displaced_base_orders='premium_initial_orders*own_sku_switch_share',incremental_brand_orders='premium_initial_orders-displaced_base_orders',retained_premium_orders='premium_initial_orders*(1-return_rate)',premium_contribution_per_order='expected_sale_receipt+expected_return_recovery-manufacture_cost-delivery_cost-expected_warranty',incremental_contribution_per_premium_order='premium_contribution_per_order-own_sku_switch_share*base_contribution_per_order',premium_contribution_total='premium_initial_orders*premium_contribution_per_order',displaced_base_contribution_total='displaced_base_orders*base_contribution_per_order',incremental_profit_after_fixed='premium_contribution_total-displaced_base_contribution_total-fixed_cost',break_even_premium_orders='CEILING(fixed_cost/incremental_contribution_per_premium_order,1)')
 def prem(r,c):
  v,f=calc_expr(r,c,ext,{'base_contribution_per_order':basen},{'base_contribution_per_order':br});v['base_contribution_per_order']=basen;f['base_contribution_per_order']='='+br
  f['break_even_premium_orders']=f'=IF({c["incremental_contribution_per_premium_order"]}>0,{f["break_even_premium_orders"][1:]},"")';return v,f
 fs='model_scenarios.csv';ss=records(ROOT/'data'/fs)
 b.scenarios('六情景增量经营复算',fs,set(ss[0])-set(ext)-{'scenario','scenario_zh','base_contribution_per_order'},prem)
 for name,fn,e in [
 ('企业分部毛利复算','edifier_financial.csv',{'gross_profit_rmb':'revenue_rmb-cost_rmb','gross_margin_percent':'gross_profit_rmb/revenue_rmb*100'}),
 ('现金流与支出变动','edifier_cash.csv',{'change_rmb':'h1_2026_rmb-h1_2025_rmb'}),
 ('芯片量价复算','chip_sales.csv',{'gross_profit_rmb':'revenue_rmb-cost_rmb','implied_revenue_per_chip':'revenue_rmb/units','implied_cost_per_chip':'cost_rmb/units'})]:
  b.scenarios(name,fn,{},lambda r,c,e=e:calc_expr(r,c,e))
 # cost shares are measured against disclosed category cost totals; total cost is the sum of listed categories
 rs=records(ROOT/'data/edifier_cost.csv');name='耳机成本构成复算';s=b.sheet(name,['成本类别','2024金额','2025金额','2024占比%','2025占比%'],[46,27,27,21,21]);tot=[sum(D(r[key]) for r in rs) for key in ('fy2024_rmb','fy2025_rmb')]
 for i,r in enumerate(rs,1):
  s.write(i,0,r['category'],b.wrap)
  for j,k in enumerate(['fy2024_rmb','fy2025_rmb']):
   b.put(s,i,j+1,D(r[k]),b.input);col=xl_col_to_name(j+1);v=D(r[k])/tot[j]*100;f=f'={col}{i+1}/SUM({col}2:{col}{len(rs)+1})*100';b.formula(s,i,j+3,f,v);b.addcheck(name,r['category'],k+' share',numeric(r[f'fy{2024+j}_share_percent']),v,f"'{name}'!{xl_col_to_name(j+3)}{i+1}")
 b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
