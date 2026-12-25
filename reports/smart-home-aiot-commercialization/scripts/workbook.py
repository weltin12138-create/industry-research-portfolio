"""Independent editable five-year shared/separate platform lifecycle economics."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def main():
 b=Book(ROOT,ROOT/'output'/'smart_home_aiot_commercialization_evidence.xlsx','智能家居与AIoT商业化')
 b.guide.write_row(1,0,['使用方式','真实公开披露与作者成本情景分别保存。黄色参数可编辑，绿色为公式；同一功能与安全验收、保留售出设备数量、五年持续支持范围下比较共用和独立版本。模型未贴现，保本数量向上取整。'],b.wrap);b.guide.set_row(1,58)
 b.guide.write_row(2,0,['计算范围','共用/独立产品架构的研发、每生态集成及认证、支持固定支出、硬件及履约、退货和保修分开。小米连接设备、5+设备用户采用公司报告口径，2026指标口径调整；涂鸦业务原额及同比不由四舍五入金额强行倒算。'],b.wrap);b.guide.set_row(2,65)
 import_all(b)
 par=records(ROOT/'data/scenario_parameters.csv');cols=list(par[0]);nm='两架构成本参数';s=b.sheet(nm,cols,[22]+[24]*(len(cols)-1),65)
 P={};R={}
 for i,row in enumerate(par,1):
  key=row['architecture'];P[key]={k:D(v) for k,v in row.items() if k!='architecture'};R[key]={k:f"'{nm}'!{xl_col_to_name(j)}{i+1}" for j,k in enumerate(cols) if j}
  for j,k in enumerate(cols):b.put(s,i,j,numeric(row[k]),b.input if j else None)
 sens=b.sheet('敏感性公用参数',['参数','可编辑值','单位'],[35,22,20])
 for i,(k,v,u) in enumerate([('支持期限',5,'年'),('保留售出设备数',250000,'台'),('BOM敏感性生态数',3,'个')],1):
  sens.write(i,0,k);b.put(sens,i,1,v,b.input);sens.write(i,2,u)
 Y=D(5);N=D(250000);Yf="'敏感性公用参数'!B2";Nf="'敏感性公用参数'!B3";Kf="'敏感性公用参数'!B4"
 def calc(A,K,N,Y,override=None):
  p=P[A];bo=override if override is not None else p['bom_per_retained_rmb'];pre=p['core_development_rmb']+K*(p['ecosystem_integration_per_rmb']+p['ecosystem_testing_certification_per_rmb']);support=Y*(p['annual_core_security_support_rmb']+K*p['annual_ecosystem_maintenance_per_rmb']);fixed=pre+support
  setup=p['setup_contact_prob']*p['setup_contact_net_cost_rmb'];w=p['warranty_event_prob_5y']*p['warranty_event_net_cost_rmb'];co=Y*p['annual_connectivity_support_per_retained_rmb'];var=bo+p['fulfillment_per_retained_rmb']+p['return_net_loss_per_retained_rmb']+setup+w+co;tot=N*var;cost=fixed+tot;rev=N*p['net_revenue_per_retained_rmb'];return dict(bom_rmb_each=bo,prelaunch_fixed_rmb=pre,lifetime_fixed_support_rmb=support,total_fixed_rmb=fixed,setup_support_rmb_each=setup,warranty_rmb_each=w,connectivity_support_rmb_each=co,variable_rmb_each=var,total_variable_rmb=tot,lifetime_cost_rmb=cost,cost_rmb_each=cost/N,revenue_rmb=rev,lifetime_contribution_rmb=rev-cost,breakeven_retained_units=ceil(fixed/(p['net_revenue_per_retained_rmb']-var)))
 def fparts(A,K,Y,bom=None):
  r=R[A];bp=bom or r['bom_per_retained_rmb'];pre=f'{r["core_development_rmb"]}+{K}*({r["ecosystem_integration_per_rmb"]}+{r["ecosystem_testing_certification_per_rmb"]})';su=f'{Y}*({r["annual_core_security_support_rmb"]}+{K}*{r["annual_ecosystem_maintenance_per_rmb"]})';setu=f'{r["setup_contact_prob"]}*{r["setup_contact_net_cost_rmb"]}';wa=f'{r["warranty_event_prob_5y"]}*{r["warranty_event_net_cost_rmb"]}';co=f'{Y}*{r["annual_connectivity_support_per_retained_rmb"]}';va=f'{bp}+{r["fulfillment_per_retained_rmb"]}+{r["return_net_loss_per_retained_rmb"]}+{setu}+{wa}+{co}'
  return dict(bom=bp,pre=pre,support=su,fixed=f'({pre}+{su})',setup=setu,warranty=wa,connection=co,var=f'({va})',price=r['net_revenue_per_retained_rmb'])
 def lifecycle(row,c):
  A=row['architecture'];K=D(row['ecosystems']);N=D(row['retained_units']);Y=D(row['support_years']);d=calc(A,K,N,Y);t=fparts(A,c['ecosystems'],c['support_years']);q=R[A];nn=c['retained_units'];f={
  'bom_rmb_each':t['bom'],'prelaunch_fixed_rmb':t['pre'],'lifetime_fixed_support_rmb':t['support'],'total_fixed_rmb':f'{c["prelaunch_fixed_rmb"]}+{c["lifetime_fixed_support_rmb"]}','setup_support_rmb_each':t['setup'],'warranty_rmb_each':t['warranty'],'connectivity_support_rmb_each':t['connection'],'variable_rmb_each':f'{c["bom_rmb_each"]}+{q["fulfillment_per_retained_rmb"]}+{q["return_net_loss_per_retained_rmb"]}+{c["setup_support_rmb_each"]}+{c["warranty_rmb_each"]}+{c["connectivity_support_rmb_each"]}','total_variable_rmb':f'{nn}*{c["variable_rmb_each"]}','lifetime_cost_rmb':f'{c["total_fixed_rmb"]}+{c["total_variable_rmb"]}','cost_rmb_each':f'{c["lifetime_cost_rmb"]}/{nn}','revenue_rmb':f'{nn}*{t["price"]}','lifetime_contribution_rmb':f'{c["revenue_rmb"]}-{c["lifetime_cost_rmb"]}','breakeven_retained_units':f'IF({t["price"]}>{c["variable_rmb_each"]},ROUNDUP({c["total_fixed_rmb"]}/({t["price"]}-{c["variable_rmb_each"]}),0),"")'}
  return d,{k:'='+v for k,v in f.items()}
 b.scenarios('八组生命周期复算','lifecycle_scenarios.csv',{'ecosystems','retained_units','support_years'},lifecycle)
 def eco(row,c):
  K=D(row['ecosystems']);a=calc('Separate',K,N,Y);z=calc('Shared',K,N,Y);Af=fparts('Separate',c['ecosystems'],Yf);Bf=fparts('Shared',c['ecosystems'],Yf);fs=a['total_fixed_rmb']-z['total_fixed_rmb'];dv=z['variable_rmb_each']-a['variable_rmb_each'];cross=fs/dv if fs>0 and dv>0 else None
  d={'separate_fixed_rmb':a['total_fixed_rmb'],'shared_fixed_rmb':z['total_fixed_rmb'],'fixed_saving_rmb':fs,'shared_variable_premium_rmb':dv,'cost_crossover_units_exact':cross,'separate_breakeven':a['breakeven_retained_units'],'shared_breakeven':z['breakeven_retained_units'],'separate_contribution_at_250k_rmb':a['lifetime_contribution_rmb'],'shared_contribution_at_250k_rmb':z['lifetime_contribution_rmb'],'shared_saving_at_250k_rmb':z['lifetime_contribution_rmb']-a['lifetime_contribution_rmb']}
  f={'separate_fixed_rmb':Af['fixed'],'shared_fixed_rmb':Bf['fixed'],'fixed_saving_rmb':f'{c["separate_fixed_rmb"]}-{c["shared_fixed_rmb"]}','shared_variable_premium_rmb':f'{Bf["var"]}-{Af["var"]}','cost_crossover_units_exact':f'IF(AND({c["fixed_saving_rmb"]}>0,{c["shared_variable_premium_rmb"]}>0),{c["fixed_saving_rmb"]}/{c["shared_variable_premium_rmb"]},"")','separate_breakeven':f'ROUNDUP({c["separate_fixed_rmb"]}/({Af["price"]}-{Af["var"]}),0)','shared_breakeven':f'ROUNDUP({c["shared_fixed_rmb"]}/({Bf["price"]}-{Bf["var"]}),0)','separate_contribution_at_250k_rmb':f'{Nf}*({Af["price"]}-{Af["var"]})-{c["separate_fixed_rmb"]}','shared_contribution_at_250k_rmb':f'{Nf}*({Bf["price"]}-{Bf["var"]})-{c["shared_fixed_rmb"]}','shared_saving_at_250k_rmb':f'{c["shared_contribution_at_250k_rmb"]}-{c["separate_contribution_at_250k_rmb"]}'}
  return d,{k:'='+v for k,v in f.items()}
 b.scenarios('生态数量敏感性','ecosystem_sensitivity.csv',{'ecosystems'},eco)
 def bom(row,c):
  K=D(3);p=D(row['shared_bom_premium_vs_separate_rmb_each']);a=calc('Separate',K,N,Y);z=calc('Shared',K,N,Y,P['Separate']['bom_per_retained_rmb']+p);Af=fparts('Separate',Kf,Yf);Bf=fparts('Shared',Kf,Yf,f'({R["Separate"]["bom_per_retained_rmb"]}+{c["shared_bom_premium_vs_separate_rmb_each"]})');fs=a['total_fixed_rmb']-z['total_fixed_rmb'];dv=z['variable_rmb_each']-a['variable_rmb_each']
  d={'shared_var_rmb_each':z['variable_rmb_each'],'shared_variable_premium_rmb_each':dv,'fixed_saving_rmb':fs,'cost_crossover_units_exact':fs/dv if fs>0 and dv>0 else None,'shared_saving_at_250k_rmb':z['lifetime_contribution_rmb']-a['lifetime_contribution_rmb']}
  f={'shared_var_rmb_each':Bf['var'],'shared_variable_premium_rmb_each':f'{c["shared_var_rmb_each"]}-{Af["var"]}','fixed_saving_rmb':f'{Af["fixed"]}-{Bf["fixed"]}','cost_crossover_units_exact':f'IF(AND({c["fixed_saving_rmb"]}>0,{c["shared_variable_premium_rmb_each"]}>0),{c["fixed_saving_rmb"]}/{c["shared_variable_premium_rmb_each"]},"")','shared_saving_at_250k_rmb':f'{c["fixed_saving_rmb"]}-{Nf}*{c["shared_variable_premium_rmb_each"]}'}
  return d,{k:'='+v for k,v in f.items()}
 b.scenarios('物料成本敏感性','bom_sensitivity.csv',{'shared_bom_premium_vs_separate_rmb_each'},bom)
 b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
