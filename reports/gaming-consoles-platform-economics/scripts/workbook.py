"""Editable 24-month platform cohort economics. Formula columns recompute from scenario and shared inputs."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def main():
 b=Book(ROOT,ROOT/'output'/'gaming_consoles_platform_economics_evidence.xlsx','游戏主机平台经济研究')
 b.guide.write_row(1,0,['使用方法 / Guide','黄色单元格是作者情景输入；绿色单元格为公式。一次性设备经济贡献在M0，游戏及订阅的经营贡献分M1–24。平台经济分成是作者假设，区别于特定企业合同、会计毛利或现金。'],b.wrap);b.guide.set_row(1,72)
 import_all(b);pn='共享情景输入';p=b.sheet(pn,['parameter','value','unit','scope'],[50,22,35,73]);P={}
 for i,r in enumerate(records(ROOT/'data/scenario_parameters.csv'),1):
  k=r['parameter'];p.write(i,0,k);b.put(p,i,1,numeric(r['value']),b.input);p.write(i,2,r['unit']);p.write(i,3,r['scope']);P[k]=f"'{pn}'!$B${i+1}"
 sr=records(ROOT/'data/scenario_summary.csv');mr=records(ROOT/'data/scenario_monthly.csv');sc=list(sr[0]);mc=list(mr[0]);idx={r['scenario']:i for i,r in enumerate(sr)};SN='六种平台情景';MN='24月逐月贡献'
 cats=['firstparty_digital','firstparty_physical','thirdparty_digital','thirdparty_physical']
 ckeys={'firstparty_digital':['firstparty_digital_revenue_usd','firstparty_digital_cost_usd'],'firstparty_physical':['firstparty_physical_wholesale_revenue_usd','firstparty_physical_cost_usd'],'thirdparty_digital':['thirdparty_digital_economic_share_usd','thirdparty_digital_cost_usd'],'thirdparty_physical':['thirdparty_physical_royalty_usd','thirdparty_physical_cost_usd'],'subscription':['subscription_net_revenue_usd','subscription_cost_usd']}
 def vals(r,f):return {k:numeric(r[k]) for k in f}
 def summ(r,c):
  i=idx[r['scenario']];f0=2+i*25;fn=f0+24
  def rng(k):return f"'{MN}'!{xl_col_to_name(mc.index(k))}{f0+1}:{xl_col_to_name(mc.index(k))}{fn}"
  def at(k,m):return f"'{MN}'!{xl_col_to_name(mc.index(k))}{f0+m}"
  f={'hardware_unit_contribution_usd':f'{c["retail_price_usd"]}*{P["net_hardware_settlement"]}-{c["manufacturing_usd"]}-{P["hardware_logistics"]}-{P["hardware_expected_warranty"]}-{P["device_and_account_initial_support"]}',
     'initial_contribution_usd':f'{P["retained_devices"]}*{c["hardware_unit_contribution_usd"]}-{P["hardware_platform_fixed"]}-{P["content_platform_fixed"]}',
     'active_account_months':f'SUM({rng("active_accounts")})','paid_subscription_months':f'SUM({rng("paid_subscription_accounts")})','final_cohort_contribution_usd':at('cumulative_contribution_usd',24),'end_active_accounts':at('active_accounts',24),'end_paid_subscriptions':at('paid_subscription_accounts',24)}
  for k,(rev,cost) in ckeys.items():f[k+'_contribution_usd']=f'SUM({rng(rev)})-SUM({rng(cost)})'
  f['content_and_services_contribution_usd']='+'.join(c[k+'_contribution_usd'] for k in ckeys)
  # Cumulative contribution is monotonic after M0 for these economically positive transaction contributions.
  ccol=xl_col_to_name(mc.index('cumulative_contribution_usd'))
  rngc=f"'{MN}'!{ccol}{f0}:{ccol}{fn}"
  f['first_nonnegative_month']=f'IF(COUNTIF({rngc},">=0")=0,"",COUNTIF({rngc},"<0"))'
  return vals(r,f),{k:'='+v for k,v in f.items()}
 b.scenarios(SN,'scenario_summary.csv',{'initial_activation','active_retention','initial_sub_share','sub_renewal','manufacturing_usd','retail_price_usd','thirdparty_digital_economic_share','purchase_multiplier'},summ)
 def month(r,c):
  i=idx[r['scenario']];m=int(r['month']);ss={k:f"'{SN}'!{xl_col_to_name(j)}{i+2}" for j,k in enumerate(sc)};mm=c['month'];f={'active_accounts':f'IF({mm}=0,0,{P["retained_devices"]}*{ss["initial_activation"]}*{ss["active_retention"]}^({mm}-1))','paid_subscription_accounts':f'IF({mm}=0,0,{P["retained_devices"]}*{ss["initial_activation"]}*{ss["initial_sub_share"]}*{ss["sub_renewal"]}^({mm}-1))'}
  for cat in cats:f[cat+'_units']=f'{c["active_accounts"]}*{P[cat+"_purchase_per_active_month"]}*{ss["purchase_multiplier"]}'
  mp={'firstparty_digital_revenue_usd':('firstparty_digital_units','firstparty_digital_platform_revenue'),'firstparty_digital_cost_usd':('firstparty_digital_units','firstparty_digital_direct_cost'),'firstparty_physical_wholesale_revenue_usd':('firstparty_physical_units','firstparty_physical_brand_wholesale_revenue'),'firstparty_physical_cost_usd':('firstparty_physical_units','firstparty_physical_direct_cost'),'thirdparty_digital_consumer_transactions_usd':('thirdparty_digital_units','thirdparty_digital_consumer_net_price'),'thirdparty_digital_cost_usd':('thirdparty_digital_units','thirdparty_digital_platform_direct_cost'),'thirdparty_physical_royalty_usd':('thirdparty_physical_units','thirdparty_physical_royalty'),'thirdparty_physical_cost_usd':('thirdparty_physical_units','thirdparty_physical_platform_direct_cost'),'subscription_net_revenue_usd':('paid_subscription_accounts','subscription_net_fee'),'subscription_cost_usd':('paid_subscription_accounts','subscription_direct_content_service_cost')}
  for key,(q,p) in mp.items():f[key]=f'{c[q]}*{P[p]}'
  f['thirdparty_digital_economic_share_usd']=f'{c["thirdparty_digital_consumer_transactions_usd"]}*{ss["thirdparty_digital_economic_share"]}'
  term='+'.join(f'({c[a]}-{c[d]})' for a,d in ckeys.values());f['monthly_contribution_usd']=f'IF({mm}=0,{ss["initial_contribution_usd"]},{term})'
  f['cumulative_contribution_usd']=c['monthly_contribution_usd'] if m==0 else f'{xl_col_to_name(mc.index("cumulative_contribution_usd"))}{i*25+m+1}+{c["monthly_contribution_usd"]}'
  return vals(r,f),{k:'='+v for k,v in f.items()}
 b.scenarios(MN,'scenario_monthly.csv',{'month'},month)
 th=records(ROOT/'data/scenario_thresholds.csv');s=b.sheet('经济门槛',['metric','value','unit','formula'],[46,25,22,90]);ss={k:f"'{SN}'!{xl_col_to_name(j)}2" for j,k in enumerate(sc)}
 fx=[f'{P["retained_devices"]}*{ss["initial_activation"]}*(-{ss["initial_contribution_usd"]})/{ss["content_and_services_contribution_usd"]}','ROUNDUP(B2,0)',f'({P["retained_devices"]}*({ss["manufacturing_usd"]}+{P["hardware_logistics"]}+{P["hardware_expected_warranty"]}+{P["device_and_account_initial_support"]})+{P["hardware_platform_fixed"]}+{P["content_platform_fixed"]}-{ss["content_and_services_contribution_usd"]})/({P["retained_devices"]}*{P["net_hardware_settlement"]})','ROUNDUP(B4,2)']
 for i,(r,f) in enumerate(zip(th,fx),1):
  s.write(i,0,r['metric']);v=numeric(r['value']);b.formula(s,i,1,'='+f,v);b.addcheck('经济门槛',r['metric'],'value',v,v,f"'经济门槛'!B{i+1}");s.write(i,2,r['unit']);s.write(i,3,r['formula'],b.wrap)
 b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
