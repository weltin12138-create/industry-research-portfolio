"""Editable author-scenario workbook; all output columns independently recomputed."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def calc_expr(row,c,expressions,extra=None,extra_refs=None):
 env={k:D(v) for k,v in row.items() if re.fullmatch(r'-?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?',v or '')}
 env.update(extra or {});refs=dict(c);refs.update(extra_refs or {})
 env['CEILING']=lambda x,m:ceil(x/m)*D(m)
 values={};forms={}
 for k,e in expressions.items():
  v=eval(e,{'__builtins__':{}},env);env[k]=v;values[k]=v
  forms[k]='='+re.sub(r'\b[A-Za-z_][A-Za-z0-9_]*\b',lambda m:refs.get(m[0],m[0]),e).replace('**','^')
 return values,forms
def model(b):
 exp={
 'kept_orders':'orders*(1-return_rate)',
 'returned_orders':'orders-kept_orders',
 'month1_active_equiv':'kept_orders*activation_rate_of_kept',
 'month12_active_equiv':'month1_active_equiv*monthly_retention_conditional**11',
 'active_user_months':'month1_active_equiv*('+ '+'.join('monthly_retention_conditional**'+str(i) for i in range(12))+')',
 'kept_hardware_revenue_usd':'kept_orders*retail_price_ex_tax_usd',
 'channel_outlay_usd':'kept_orders*channel_cost_per_kept_usd',
 'warranty_outlay_usd':'kept_orders*warranty_cost_per_kept_usd',
 'shipped_hardware_outlay_usd':'orders*hardware_cost_per_shipped_usd',
 'returned_recovery_usd':'returned_orders*refurb_recovery_per_return_usd',
 'reverse_logistics_outlay_usd':'returned_orders*reverse_cost_per_return_usd',
 'fitted_orders_equiv':'kept_orders*fitting_share_kept',
 'fitting_revenue_usd':'fitted_orders_equiv*fitting_revenue_per_fitted_usd',
 'fitting_outlay_usd':'fitted_orders_equiv*fitting_cost_per_fitted_usd',
 'hardware_plus_fitting_contribution_usd':'kept_hardware_revenue_usd-channel_outlay_usd-warranty_outlay_usd-shipped_hardware_outlay_usd+returned_recovery_usd-reverse_logistics_outlay_usd+fitting_revenue_usd-fitting_outlay_usd',
 'paid_months_equiv':'active_user_months*paid_share_active_months',
 'subscription_revenue_usd':'paid_months_equiv*subscription_revenue_per_paid_month_usd',
 'paid_incremental_outlay_usd':'paid_months_equiv*subscription_cost_per_paid_month_usd',
 'cloud_outlay_usd':'active_user_months*cloud_cost_per_active_month_usd',
 'service_contribution_usd':'subscription_revenue_usd-paid_incremental_outlay_usd-cloud_outlay_usd',
 'pre_fixed_contribution_usd':'hardware_plus_fitting_contribution_usd+service_contribution_usd',
 'pre_fixed_per_initial_order_usd':'pre_fixed_contribution_usd/orders',
 'post_fixed_contribution_usd':'pre_fixed_contribution_usd-fixed_cost_usd',
 'break_even_initial_orders':'CEILING(fixed_cost_usd/pre_fixed_per_initial_order_usd,1)',
 'break_even_price_usd_same_inputs':'retail_price_ex_tax_usd+(fixed_cost_usd-pre_fixed_contribution_usd)/kept_orders',
 'break_even_paid_share_same_inputs':'(fixed_cost_usd-hardware_plus_fitting_contribution_usd+cloud_outlay_usd)/(active_user_months*(subscription_revenue_per_paid_month_usd-subscription_cost_per_paid_month_usd))',
 'break_even_price_usd_cent_ceiling':'CEILING(break_even_price_usd_same_inputs,0.01)' }
 # convert cents exact Decimal, using CEILING function rather than a cached output
 exp['break_even_price_usd_cent_ceiling']='CEILING(break_even_price_usd_same_inputs,1/100)' # Excel exact; Decimal wrapper accepts float m below
 # implement Decimal literal handling by using CEILING 100*price at 1 /100
 exp['break_even_price_usd_cent_ceiling']='CEILING(break_even_price_usd_same_inputs*100,1)/100'
 fn='model_scenarios.csv';rr=records(ROOT/'data'/fn);mainname='五情景经营复算'
 b.scenarios(mainname,fn,set(rr[0])-set(exp)-{'scope','scenario_id','scenario_zh','scenario_en'},lambda r,c:calc_expr(r,c,exp))
 rrmap={r['scenario_id']:(i+2,r) for i,r in enumerate(rr)};cols=list(rr[0])
 def monthly(r,c):
  i,source=rrmap[r['scenario_id']]
  mr={'kept_orders':'kept_orders','month1_activation_fraction':'activation_rate_of_kept','monthly_conditional_retention':'monthly_retention_conditional','paid_share_active':'paid_share_active_months','cloud_cost_per_active_usd':'cloud_cost_per_active_month_usd','subscription_price':'subscription_revenue_per_paid_month_usd','subscription_cost':'subscription_cost_per_paid_month_usd'}
  more={k:D(source[v]) for k,v in mr.items()}
  refs={k:f"'{mainname}'!{xl_col_to_name(cols.index(v))}{i}" for k,v in mr.items()}
  e={'expected_active_users':'kept_orders*month1_activation_fraction*monthly_conditional_retention**(month-1)','paid_user_months_equiv':'expected_active_users*paid_share_active','cloud_outlay_usd':'expected_active_users*cloud_cost_per_active_usd','subscription_revenue_usd':'paid_user_months_equiv*subscription_price','paid_incremental_cost_usd':'paid_user_months_equiv*subscription_cost','service_contribution_usd':'subscription_revenue_usd-paid_incremental_cost_usd-cloud_outlay_usd'}
  values,forms=calc_expr(r,c,e,more,refs)
  for k in list(mr)[:5]:values[k]=more[k];forms[k]='='+refs[k]
  # cloud cost as a directly linked parameter too
  values['cloud_cost_per_active_usd']=more['cloud_cost_per_active_usd'];forms['cloud_cost_per_active_usd']='='+refs['cloud_cost_per_active_usd']
  return values,forms
 b.scenarios('逐月活跃及贡献复算','model_monthly.csv',{'month'},monthly)
def main():
 b=Book(ROOT,ROOT/'output'/'ai_smart_glasses_evidence.xlsx','AI智能眼镜研究')
 b.guide.write_row(1,0,['表格说明','资料来源及证据CSV保留逐项公开URL；黄色输入为作者假设、绿色为复算公式。五情景模型共享各自输入，逐月表直接引用情景参数。所有公式与原底表逐项对照；预期人数/会员月可为小数。'],b.wrap);b.guide.set_row(1,58)
 b.guide.write_row(2,0,['假设口径','每个初始订单对应一个独立12个月批次；税前零售价、退货、配镜、保修及订阅均是作者假设。实际公开财务数据与情景独立。'],b.wrap);b.guide.set_row(2,55)
 import_all(b);model(b);b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
