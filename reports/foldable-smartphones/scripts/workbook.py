"""Foldable-phone industry data, linked yield/warranty/inventory model and CSV check."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def calc_expr(row,c,ex,extra=None,refs=None):
 env={k:D(v) for k,v in row.items() if re.fullmatch(r'-?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?',v or '')};env.update(extra or {})
 env.update(CEILING=lambda v,m:ceil(v/m)*m,MIN=min)
 cell=dict(c);cell.update(refs or {})
 values={};forms={}
 for k,e in ex.items():
  v=eval(e,{'__builtins__':{}},env);env[k]=v;values[k]=v
  forms[k]='='+re.sub(r'\b[A-Za-z_][A-Za-z0-9_]*\b',lambda m:cell.get(m[0],m[0]),e).replace('**','^')
 return values,forms
def main():
 b=Book(ROOT,ROOT/'output'/'foldable_smartphones_evidence.xlsx','折叠屏手机研究')
 b.guide.write_row(1,0,['证据与模型','公开来源、原始证据、作者情景分别保存；黄色为可编辑输入，绿色为计算结果。良率和产量是期望值，保本台数向上取整。保修和库存敏感性链接基准工艺输入。'],b.wrap);b.guide.set_row(1,58)
 b.guide.write_row(2,0,['现金口径','制造现金按全部开工发生，工艺成本按合格品分摊；销售现金与保修预计费用单列。若实际售出小于合格产出，库存占用资金。预测图2026数字为超过22百万台的下界。'],b.wrap);b.guide.set_row(2,55)
 import_all(b)
 ex={
 'stage1_pass':'starts*stage1_rate','stage2_pass':'stage1_pass*stage2_rate','final_first_pass_count':'stage2_pass*final_first_pass','final_failure_count':'stage2_pass-final_first_pass_count','rework_attempts':'final_failure_count*failed_eligible_once_rework','rework_pass_count':'rework_attempts*rework_pass_rate','final_good_expected':'final_first_pass_count+rework_pass_count','cumulative_yield':'final_good_expected/starts',
 'stage1_cost':'starts*stage1_cost_per_start','stage2_cost':'stage1_pass*stage2_cost_per_stage1_pass','stage3_cost':'stage2_pass*stage3_cost_per_stage2_pass','total_rework_cost':'rework_attempts*one_rework_cost','process_cost_total':'stage1_cost+stage2_cost+stage3_cost+total_rework_cost','process_cost_per_good':'process_cost_total/final_good_expected','expected_warranty_per_sold':'warranty_probability_24m*warranty_net_cost_per_case','contribution_per_good_sold':'unit_net_revenue-process_cost_per_good-unit_fulfillment_cost-expected_warranty_per_sold','cohort_contribution_total_after_fixed':'final_good_expected*contribution_per_good_sold-period_fixed_cost','contribution_rmb_10000':'cohort_contribution_total_after_fixed/10000','break_even_good_units_ceiling':'CEILING(period_fixed_cost/contribution_per_good_sold,1)','break_even_initial_starts_ceiling':'CEILING(period_fixed_cost/(contribution_per_good_sold*cumulative_yield),1)'}
 name='三档良率成本复算';fn='yield_scenarios.csv';rs=records(ROOT/'data'/fn);cols=list(rs[0]);base=rs[1]
 def calc(r,c):
  values,forms=calc_expr(r,c,ex)
  for k in ['break_even_good_units_ceiling','break_even_initial_starts_ceiling']:
   forms[k]=f'=IF({c["contribution_per_good_sold"]}>0,{forms[k][1:]},"")'
  return values,forms
 b.scenarios(name,fn,set(cols)-set(ex)-{'case'},calc)
 def linked(row,c,ex,mp):
  more={k:D(base[v]) for k,v in mp.items()};refs={k:f"'{name}'!{xl_col_to_name(cols.index(v))}3" for k,v in mp.items()}
  v,f=calc_expr(row,c,ex,more,refs)
  for k in mp:v[k]=more[k];f[k]='='+refs[k]
  return v,f
 wex={'expected_warranty_per_sold':'warranty_probability*warranty_case_net_cost','cohort_contribution_after_fixed':'base_good*(price-base_process_cost_per_good-fulfillment_per_sold-expected_warranty_per_sold)-fixed_cost','contribution_rmb_10000':'cohort_contribution_after_fixed/10000','max_break_even_warranty_probability':'(price-base_process_cost_per_good-fulfillment_per_sold-fixed_cost/base_good)/warranty_case_net_cost'}
 wmp={'base_good':'final_good_expected','base_process_cost_per_good':'process_cost_per_good','price':'unit_net_revenue','fulfillment_per_sold':'unit_fulfillment_cost','fixed_cost':'period_fixed_cost','warranty_case_net_cost':'warranty_net_cost_per_case'}
 b.scenarios('保修率敏感性','warranty_sensitivity.csv',{'warranty_probability'},lambda r,c:linked(r,c,wex,wmp))
 iex={'sold_units':'MIN(good_units,demand)','unsold_good_units':'good_units-sold_units','settlement_cash':'sold_units*net_price','sold_process_cost':'sold_units*process_cost_per_good','inventory_allocated_cost':'unsold_good_units*process_cost_per_good','fulfillment_total':'sold_units*fulfillment_per_sold','warranty_reserve':'sold_units*expected_warranty_per_sold','cohort_contribution_after_fixed':'settlement_cash-sold_process_cost-fulfillment_total-warranty_reserve-period_fixed_cash','cash_before_future_warranty':'settlement_cash-all_process_cash-fulfillment_total-period_fixed_cash','cash_after_reserving_warranty':'cash_before_future_warranty-warranty_reserve'}
 imp={'starts':'starts','good_units':'final_good_expected','process_cost_per_good':'process_cost_per_good','all_process_cash':'process_cost_total','net_price':'unit_net_revenue','fulfillment_per_sold':'unit_fulfillment_cost','expected_warranty_per_sold':'expected_warranty_per_sold','period_fixed_cash':'period_fixed_cost'}
 b.scenarios('库存及现金敏感性','inventory_scenarios.csv',{'demand'},lambda r,c:linked(r,c,iex,imp));b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
