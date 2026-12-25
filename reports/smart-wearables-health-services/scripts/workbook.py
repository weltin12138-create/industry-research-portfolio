"""Wearable device plus membership retention scenario, exact disclosure bridge, and evidence."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def main():
 b=Book(ROOT,ROOT/'output'/'smart_wearables_health_services_evidence.xlsx','智能穿戴与健康服务研究')
 b.guide.write_row(1,0,['使用说明','真实披露和作者情景分开。黄色为可编辑参数，绿色为公式。单批设备首月试用、次月起付费，逐月会员表引用模型情景输入。设备贡献扣除制造、履约、预期保修和获客成本。'],b.wrap);b.guide.set_row(1,58)
 b.guide.write_row(2,0,['口径及复算','收入与直接服务成本按期望付费会员月计算；首月试用成本和设备贡献只计一次。实际设备销售、医疗授权等事实不由情景推定。所有公式与原底表逐项对照。'],b.wrap);b.guide.set_row(2,58)
 import_all(b)
 ps=records(ROOT/'data/model_parameters.csv');pname='模型可编辑参数';p=b.sheet(pname,['参数键','说明','数值','单位','口径'],[27,39,25,20,70])
 P={x['key']:D(x['value']) for x in ps};refs={x['key']:f"'{pname}'!$C${i+2}" for i,x in enumerate(ps)}
 for i,r in enumerate(ps,1):
  k=r['key'];p.write_row(i,0,[k,r['parameter']],b.wrap);p.write(i,3,r['unit'],b.wrap);p.write(i,4,r['scope_or_formula'],b.wrap)
  if k=='hardware_contribution':
   v=P['net_hw']-P['manufacturing']-P['fulfillment']-P['warranty']-P['CAC'];f='='+refs['net_hw']+'-'+refs['manufacturing']+'-'+refs['fulfillment']+'-'+refs['warranty']+'-'+refs['CAC'];b.formula(p,i,2,f,v);b.addcheck(pname,k,'设备单位贡献',numeric(r['value']),v,refs[k])
  else:b.put(p,i,2,P[k],b.input)
 nm='五情景经营复算';fn='scenarios.csv';rs=records(ROOT/'data'/fn);cols=list(rs[0])
 def scene(r,c):
  R=D(r['monthly_retention']);C=D(r['conversion']);N=P['N'];a=P['activation'];cp=P['net_service']-P['paid_cost'];hw=P['hardware_contribution'];A=sum(R**i for i in range(int(P['periods'])));m2=N*a*C;m24=m2*R**(int(P['periods'])-1);M=m2*A
  d={'retained_devices':N,'paid_members_m2':m2,'paid_members_m24':m24,'total_paid_member_months':M,'net_service_revenue_USD':M*P['net_service'],'paid_direct_cost_USD':M*P['paid_cost'],'paid_contribution_USD':M*cp,'hardware_direct_contribution_USD':N*hw,'trial_direct_cost_USD':N*a*P['trial_cost'],'fixed_USD':P['fixed'],'project_contribution_USD':N*(hw-a*P['trial_cost']+a*C*cp*A)-P['fixed'],'breakeven_conversion':(P['fixed']-N*hw+N*a*P['trial_cost'])/(N*a*cp*A),'breakeven_devices_ceil':ceil(P['fixed']/(hw-a*P['trial_cost']+a*C*cp*A))}
  Rf=c['monthly_retention'];Cf=c['conversion'];Af=f'IF({Rf}=1,{refs["periods"]},(1-{Rf}^{refs["periods"]})/(1-{Rf}))';cpF=f'({refs["net_service"]}-{refs["paid_cost"]})'
  f={'retained_devices':refs['N'],'paid_members_m2':f'{refs["N"]}*{refs["activation"]}*{Cf}','paid_members_m24':f'{c["paid_members_m2"]}*{Rf}^({refs["periods"]}-1)','total_paid_member_months':f'{c["paid_members_m2"]}*{Af}','net_service_revenue_USD':f'{c["total_paid_member_months"]}*{refs["net_service"]}','paid_direct_cost_USD':f'{c["total_paid_member_months"]}*{refs["paid_cost"]}','paid_contribution_USD':f'{c["net_service_revenue_USD"]}-{c["paid_direct_cost_USD"]}','hardware_direct_contribution_USD':f'{refs["N"]}*{refs["hardware_contribution"]}','trial_direct_cost_USD':f'{refs["N"]}*{refs["activation"]}*{refs["trial_cost"]}','fixed_USD':refs['fixed'],'project_contribution_USD':f'{c["hardware_direct_contribution_USD"]}+{c["paid_contribution_USD"]}-{c["trial_direct_cost_USD"]}-{c["fixed_USD"]}','breakeven_conversion':f'({refs["fixed"]}-{c["hardware_direct_contribution_USD"]}+{c["trial_direct_cost_USD"]})/({refs["N"]}*{refs["activation"]}*{cpF}*{Af})','breakeven_devices_ceil':f'ROUNDUP({refs["fixed"]}/({refs["hardware_contribution"]}-{refs["activation"]}*{refs["trial_cost"]}+{refs["activation"]}*{Cf}*{cpF}*{Af}),0)'}
  return d,{k:'='+v for k,v in f.items()}
 b.scenarios(nm,fn,{'monthly_retention','conversion'},scene)
 by={(D(r['monthly_retention']),D(r['conversion'])):i+2 for i,r in enumerate(rs)}
 def monthly(r,c):
  m=int(r['month']);R=D(r['monthly_retention']);C=D(r['conversion']);i=by[R,C];Rr=f"'{nm}'!A{i}";Cr=f"'{nm}'!B{i}";N=P['N'];a=P['activation'];hw=P['hardware_contribution'];p2=N*a*C
  paid=0 if m==1 else p2*R**(m-2);trial=N*a if m==1 else D(0);cum=sum(p2*R**j for j in range(max(0,m-1)));rev=paid*P['net_service'];pc=paid*P['paid_cost'];tc=trial*P['trial_cost'];h=N*hw if m==1 else 0;d={'monthly_retention':R,'conversion':C,'trial_users':trial,'expected_paid_members':paid,'net_service_revenue_USD':rev,'paid_service_cost_USD':pc,'paid_service_contribution_USD':rev-pc,'trial_cost_USD':tc,'hardware_contribution_USD':h,'cumulative_paid_member_months':cum,'monthly_contribution_before_fixed_USD':rev-pc-tc+h}
  mf=c['month'];pp=f'{refs["N"]}*{refs["activation"]}*{Cr}';f={'monthly_retention':Rr,'conversion':Cr,'trial_users':f'IF({mf}=1,{refs["N"]}*{refs["activation"]},0)','expected_paid_members':f'IF({mf}=1,0,{pp}*{Rr}^({mf}-2))','net_service_revenue_USD':f'{c["expected_paid_members"]}*{refs["net_service"]}','paid_service_cost_USD':f'{c["expected_paid_members"]}*{refs["paid_cost"]}','paid_service_contribution_USD':f'{c["net_service_revenue_USD"]}-{c["paid_service_cost_USD"]}','trial_cost_USD':f'{c["trial_users"]}*{refs["trial_cost"]}','hardware_contribution_USD':f'IF({mf}=1,{refs["N"]}*{refs["hardware_contribution"]},0)','cumulative_paid_member_months':f'IF({mf}=1,0,IF({Rr}=1,{pp}*({mf}-1),{pp}*(1-{Rr}^({mf}-1))/(1-{Rr})))','monthly_contribution_before_fixed_USD':f'{c["paid_service_contribution_USD"]}-{c["trial_cost_USD"]}+{c["hardware_contribution_USD"]}'}
  return d,{k:'='+v for k,v in f.items()}
 b.scenarios('逐月会员贡献复算','cohort_monthly.csv',{'month'},monthly)
 br=records(ROOT/'data/zepp_operating_bridge.csv');bn='Zepp利润累计桥复算';s=b.sheet(bn,['项目','英文','类型','变动USD千元','累计USD千元','来源'],[33,35,14,26,26,14]);cum=0
 for i,r in enumerate(br,1):
  s.write_row(i,0,[r['label_zh'],r['label_en'],r['kind']],b.wrap);s.write(i,5,r['source_id']);v=D(r['amount_USD_thousand']);b.put(s,i,3,v,b.input)
  if i==1:cum=v;form=f'=D{i+1}'
  elif i==len(br):form=f'=E{i}'
  else:cum+=v;form=f'=E{i}+D{i+1}'
  b.formula(s,i,4,form,cum);b.addcheck(bn,r['label_zh'],'累计',numeric(r['cumulative_USD_thousand']),cum,f"'{bn}'!E{i+1}")
 b.guide.write_row(b.guide.dim_rowmax + 1,0,['数据截至','2026 年 12 月'],b.wrap);b.close();print('checks',b.q-1)
if __name__=='__main__':main()
