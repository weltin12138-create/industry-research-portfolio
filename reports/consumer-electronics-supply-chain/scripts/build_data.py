from decimal import Decimal as D, getcontext
import csv
from pathlib import Path
getcontext().prec=30
ROOT=Path(__file__).resolve().parents[1]
def write(file, fields, rows):
    p=ROOT/file;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(fields.split('|'));w.writerows(rows)
sources=[
('Apple','2026 annual report (Form 10-K)','2026','https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm','pp.10,28,42; Note 4','Purchase commitments; supplier component transactions; vendor non-trade receivables.'),
('立讯精密 / Luxshare','2025 年年度报告','2026-04-15','https://disc.static.szse.cn/disc/disk03/finalpage/2026-04-15/432e4ce5-d0c6-4085-8b11-c3da131f3bc7.PDF','PDF pp.17–19','Category reclassification, segment revenues/costs, top customers/suppliers.'),
('歌尔股份 / Goertek','2025 年年度报告','2026-04-24','https://disc.static.szse.cn/disc/disk03/finalpage/2026-04-24/02727275-cb4c-4c9d-acaa-93fc926fbb7e.PDF','PDF pp.16–17','Anonymous top customers and suppliers.'),
('蓝思科技 / Lens Technology','2025 年年度报告','2026-03-31','https://static.cninfo.com.cn/finalpage/2026-03-31/1225064958.pdf','PDF pp.26–27','Anonymous top customers and suppliers.'),
('立讯精密 / Luxshare','2025 年半年度报告','2025-08-26','https://disc.static.szse.cn/disc/disk03/finalpage/2025-08-26/6a8c5345-9739-4c28-b828-16499511bc97.PDF','PDF pp.11–12','Old separate consumer and computer categories.'),
('立讯精密 / Luxshare','2026 年半年度报告','2026-08-24','https://static.cninfo.com.cn/finalpage/2026-08-24/1225500491.PDF','PDF pp.12–14,96–97; note 31','Reclassified H1 comparisons, group results, VMI and revenue recognition.'),
('歌尔股份 / Goertek','2025 年半年度报告','2025','https://goertek.com/Upload/file/20251013/202510130042.pdf','PDF p.13','2025 H1 product revenue and cost.'),
('歌尔股份 / Goertek','2026 年半年度报告','2026-08-21','https://static.cninfo.com.cn/finalpage/2026-08-21/1225484419.PDF','PDF pp.13,85–86,128','Product revenue/cost, revenue recognition policies.'),
('蓝思科技 / Lens Technology','2026 年半年度报告','2026-08-22','https://static.cninfo.com.cn/finalpage/2026-08-22/1225491665.PDF','PDF pp.16,134','Smartphone and computer business revenue/cost; group comparatives.'),
('立讯精密 / Luxshare','2026 年第三季度报告','2026-10-29','https://static.cninfo.com.cn/finalpage/2026-10-29/1225645638.PDF','PDF pp.2,9–10,13','Q3/9M group results, balance sheet and cash flow.'),
('歌尔股份 / Goertek','2026 年第三季度报告','2026-10-24','https://static.cninfo.com.cn/finalpage/2026-10-24/1225619737.PDF','财务数据及合并资产负债表、合并现金流量表','Q3/9M group results and management explanations.'),
('蓝思科技 / Lens Technology','2026 年第三季度报告','2026-10-26','https://static.cninfo.com.cn/finalpage/2026-10-26/1225620808.PDF','PDF pp.2,8–9,14; group cash flow','Q3/9M group results, balance sheet and cash flow.'),
('中审众环会计师事务所 / Zhongshen Zhonghuan CPAs','哈森股份发行股份购买资产审核问询函的回复（会计师）','2026-11-28','https://static.cninfo.com.cn/finalpage/2026-11-28/1225694210.PDF','PDF pp.51–52,72,93–96','Target Suzhou Langkesi receivables, terms, and outsourced order pricing; related-party context.'),
('立讯精密 / Luxshare','2026 年 8 月投资者关系活动记录','2026-08-27','https://static.cninfo.com.cn/finalpage/2026-08-27/1225515737.PDF','PDF p.6','H1 strategic inventory, cash conversion cycle and CAPEX.'),
('蓝思科技 / Lens Technology','2026 年半年度报告摘要','2026-08-22','https://static.cninfo.com.cn/finalpage/2026-08-22/1225491664.PDF','PDF pp.4–6','Management discussion of assembly and component demand, cost pressures and business mix.'),
]
write('source_log.csv','source_id|evidence_id|organization|title|publication_date_or_access|url|page_or_section|key_fact_or_scope|accessed_date|primary_or_secondary',[(f'S{i:02}',f'S{i:02}',*s,'2026-12-24','Primary') for i,s in enumerate(sources,1)])
ev=[]
def E(i,company,period,metric,value,unit,scope='',loc=None,kind='reported'):
    ev.append([f'E{len(ev)+1:03}',company,period,metric,str(value),unit,f'S{i:02}',sources[i-1][3],loc or sources[i-1][4],kind,scope])
concs=[
('Luxshare',2,188381234900.29,56.68,216170690497.41,65.04,113854244197.17,45.69,132000748088.50,52.97),
('Goertek',3,28692464337.87,29.72,76322447489.05,79.05,15059895480.53,18.93,31545403335.45,39.65),
('Lens Technology',4,33490789829.71,45.01,60748436585.18,81.64,18512061047.15,32.22,27816040710.84,48.41)]
cf='company|source_id|top1_customer_revenue_rmb|top1_customer_pct|top5_customer_revenue_rmb|top5_customer_pct|top1_supplier_purchase_rmb|top1_supplier_pct|top5_supplier_purchase_rmb|top5_supplier_pct'
write('data/concentration.csv',cf,[(r[0],f'S{r[1]:02}',*r[2:]) for r in concs])
for r in concs:
    for k,v in zip(cf.split('|')[2:],r[2:]):E(r[1],r[0],'FY2025',k,v,'%' if 'pct' in k else 'RMB','Anonymous names; customer and supplier denominators are distinct.')
for period,vals in [('FY2025',[33180,46,23]),('FY2026',[39896,45,27])]:
    for k,v in zip(['vendor non-trade receivables','largest vendor receivable share','second vendor receivable share'],vals): E(1,'Apple',period,k,v,'USD million' if 'receivables'==k[-11:] else ('USD million' if k.endswith('receivables') else '%'),'Not identified with sample manufacturers.','Note 4')
for k,v in [('manufacturing purchase obligations',89.7),('due within 12 months',82.7)]:E(1,'Apple','FY2026',k,v,'USD billion','Product manufacturing and supply commitments','p.28')
# Keep exact values as strings or integers, not float calculations.
p=[]
def P(company,period,category,rev,cost,i,scope='',gm=''):
    rev=D(str(rev));cost=D(str(cost)) if cost is not None else None
    profit=rev-cost if cost is not None else ''
    pct=(profit/rev*100) if cost is not None else gm
    p.append([company,period,category,rev,cost if cost is not None else '',profit,pct,f'S{i:02}',scope])
    E(i,company,period,category+' revenue',rev,'RMB',scope)
    if cost is not None:E(i,company,period,category+' cost',cost,'RMB',scope)
    if cost is None and gm!='':E(i,company,period,category+' gross margin',gm,'%','As reported: '+scope)
for period,a in [('FY2024',[('Consumer electronics','233096019919.78','211012027504.04'),('Automotive','13757628639.98','11543083690.42'),('Communications/data centers','18359940363.70','15349226245.83'),('Other','3581148689.12','2905080540.30')]),('FY2025',[('Consumer electronics','264265914303.66','236153149062.72'),('Automotive','39255371878.90','33072039295.80'),('Communications/data centers','24567610128.22','20046698308.42'),('Other','4255546832.61','3484024309.77')])]:
    for c,r,cost in a:P('Luxshare',period,c,r,cost,2,'FY2025 report reclassified comparison')
for period,a in [('2025H1',[('Group','124503174115.60','110047863704.95'),('Consumer electronics','102688182063.35',None),('Automotive','8658405441.06',None),('Communications/data centers','11097738351.52',None),('Other','2058848259.67',None)]),('2026H1',[('Group','174504335921.25','153950279740.21'),('Consumer electronics','122476018731.13','109920572532.42'),('Automotive','32391368668.49','27811092348.50'),('Communications/data centers','16608856283.14','13736372457.78'),('Other','3028092238.49','2482242401.51')])]:
    for c,r,cost in a:P('Luxshare',period,c,r,cost,6,'2026H1 report reclassified comparison')
for k,v in [('consumer electronics legacy revenue','97798777919.92'),('computer interconnection legacy revenue','4889404143.43')]:E(5,'Luxshare','2025H1',k,v,'RMB','Original 2025H1 classification')
for k,v in [('consumer gross margin change','-0.13'),('automotive gross margin change','-0.06'),('communications/data centers margin change','-2.48'),('other gross margin change','-0.22')]:E(6,'Luxshare','2026H1',k,v,'percentage points','Company-disclosed year-on-year changes')
for period,i,a in [('2025H1',7,[('Precision components','7604398272.00','5817826510.13'),('Smart acoustic products','8323500876.76','7496960964.09'),('Smart hardware','20341116064.80','18000501381.99'),('Other','1280478304.61','1175813506.86')]),('2026H1',8,[('Precision components','7759140465.11','5830552323.03'),('Smart acoustic products','11312011210.29','10214558250.35'),('Smart hardware','19892800059.05','17184872031.40'),('Other','1082340974.08','1003068008.40')])]:
    for c,r,cost in a:P('Goertek',period,c,r,cost,i,'Product disclosure')
    P('Goertek',period,'Group',sum(D(x[1]) for x in a),sum(D(x[2]) for x in a),i,'Sum of disclosed product categories')
for period,a in [('2025H1',[('Smartphones and computers','27184820763.94','23602532497.03'),('Group','32960157729.20','28273235058.22')]),('2026H1',[('Smartphones and computers','22381707505.34','18762909513.29'),('Group','28866385614.87','24124826844.94')])]:
    for c,r,cost in a:P('Lens Technology',period,c,r,cost,9,'Comparable product category or group')
write('data/product_financials.csv','company|period|category|revenue_rmb|cost_rmb|gross_profit_rmb|gross_margin_pct|source_id|scope',p)
cash=[
('Luxshare',10,'3478039289.23','-6434382948.25','13203227635.99','14838709293.04','42332782449.47','65791274375.31','48438796114.12','69072512210.15','80910608802.62','98841678146.80','3102096141.20','2701505761.98'),
('Goertek',11,'1474712030.89','-2637755661.80','4296833107.64','6548172921.22','13077174310.75','22451080082.08','13294604934.23','18693336743.78','21552560033.86','26515303162.90','5087510125.41','5254911912.25'),
('Lens Technology',12,'5843668374.18','4712973676.67','6511074397.02','7680701591.33','6932310559.99','9360075463.55','10775599938.42','10982397680.32','15528661436.12','17402545679.41','591094247.77','496267096.12')]
for r in cash:
    for k,idx in [('operating cash flow',2),('cash paid to acquire long-lived assets',4)]:
        for z,per in enumerate(['2025 9M','2026 9M']):E(r[1],r[0],per,k,r[idx+z],'RMB','Consolidated group cash flow, Jan–Sep')
    for k,idx in [('inventory',6),('accounts receivable',8),('accounts payable',10),('notes payable',12)]:
        for z,per in enumerate(['2025 year-end','2026-09-30']):E(r[1],r[0],per,k,r[idx+z],'RMB','Consolidated group, balance sheet')
write('data/cash_capex.csv','company|source_id|ocf_2025_9m_rmb|ocf_2026_9m_rmb|longlived_asset_cash_2025_9m_rmb|longlived_asset_cash_2026_9m_rmb',[(r[0],f'S{r[1]:02}',*r[2:6]) for r in cash])
write('data/working_capital.csv','company|source_id|inventory_2025ye_rmb|inventory_2026q3_rmb|ar_2025ye_rmb|ar_2026q3_rmb|ap_2025ye_rmb|ap_2026q3_rmb|notes_payable_2025ye_rmb|notes_payable_2026q3_rmb',[(r[0],f'S{r[1]:02}',*r[6:]) for r in cash])
for k,v in [('H1 strategic added inventory greater than',50),('H1 cash operating cycle',13.06),('cash operating cycle YoY increase',7.58),('H1 inventory turnover days',54.95),('H1 CAPEX',102.70)]:
    E(14,'Luxshare','2026H1',k,v,'RMB 100 million' if 'inventory greater' in k or 'CAPEX' in k else 'days','Management disclosure')
terms=[
('2025-12-31','Lens Technology','7286.53','19.03','90/120','Bank transfer'),
('2025-12-31','Luxshare','19032.80','49.71','120/150','Bank transfer'),
('2026-05-31','Lens Technology','12022.85','35.32','90/120','Bank transfer'),
('2026-05-31','Luxshare','11796.28','34.66','120/150','Bank transfer'),
('2026-05-31','Shanghai BYD Electronics Co., Ltd.','5912.17','17.37','120/150','Commercial draft')]
for per,c,r,s,t,pay in terms:
    E(13,'Suzhou Langkesi',per,c+' gross receivables',r,'RMB 10,000','Named customer of target; '+t+' days; '+pay,'PDF p.72')
    E(13,'Suzhou Langkesi',per,c+' receivables share',s,'%','Gross receivables concentration; not customer sales share','PDF p.72')
write('data/contract_terms.csv','period|customer|gross_ar_rmb_10000|ar_share_pct|credit_days|payment|source_id',[(*r,'S13') for r in terms])
orders=[('2025-09/10','26.84','24.15','10.05'),('2025-10/12','26.84','23.53','12.33'),('2026-01','26.78','25.97','3.02'),('2026-02/05','26.32','25.53','3.00')]
write('data/contract_orders.csv','period|product_code|order_sale_price_rmb|outsourcing_price_rmb|stated_order_margin_pct|source_id|scope',[(per,'07.02.0184',sp,op,gm,'S13','Restructuring inquiry; related-party outsourcing, order spread before other actual costs') for per,sp,op,gm in orders])
for per,sp,op,gm in orders:
    for m,v,u in [('order price',sp,'RMB/piece'),('outsourcing price',op,'RMB/piece'),('disclosed order spread',gm,'%')]: E(13,'Suzhou Langkesi',per,'07.02.0184 '+m,v,u,'Order comparison before other actual costs; related-party context','PDF pp.93–96')
q3=[
('Luxshare',10,'110507438321.43','5214284630.58','285011774242.68','13056982919.44'),
('Goertek',11,'28174141081.38','1152959049.91','68220433789.91','2618804249.11'),
('Lens Technology',12,'19035440030.74','842959201.61','47901825645.61','1419771874.61')]
for company,i,qr,qp,nr,np in q3:
    for per,m,v in [('2026Q3','revenue',qr),('2026Q3','net profit attributable to shareholders',qp),('2026 9M','revenue',nr),('2026 9M','net profit attributable to shareholders',np)]:
        E(i,company,per,m,v,'RMB','Consolidated; distinguish single quarter and cumulative')
write('data/q3_group_results.csv','company|source_id|q3_revenue_rmb|q3_attributable_net_profit_rmb|nine_month_revenue_rmb|nine_month_attributable_net_profit_rmb',[(r[0],f'S{r[1]:02}',*r[2:]) for r in q3])
write('data/evidence.csv','evidence_id|company|period|metric|value|unit|source_id|source_url|page_or_section|kind|scope',ev)
# independent illustrative model, RMB; no borrowing/tax; starts and withdrawals monthly
scenarios=[
('baseline',3,D('.05'),(75000,90000,100000),(D('.8'),D('.9'),D('.95'))),
('delayed_5m',5,D('.05'),(75000,90000,100000),(D('.8'),D('.9'),D('.95'))),
('price_10pct',3,D('.10'),(75000,90000,100000),(D('.8'),D('.9'),D('.95'))),
('lower_volume',3,D('.05'),(65000,70000,75000),(D('.8'),D('.9'),D('.95'))),
('lower_yield',3,D('.05'),(75000,90000,100000),(D('.8'),D('.85'),D('.85')))]
params=[];monthly=[];summary=[];cohorts=[]
for label,delay,decl,starts,yields in scenarios:
    for y in range(3):
        q=D(starts[y])*12;good=q*yields[y];price=D(48)*(1-decl)**y
        rev=good*price;prod=q*32;delivery=good;fixed=D(3600000);dep=D(4000000)
        params.append([label,y+1,delay,decl,100000,starts[y],yields[y],price,24,8,1,300000,12000000,36,1])
        cohorts.append([label,y+1,q,good,price,rev,prod,delivery,fixed,dep,rev-prod-delivery-fixed-dep])
    batches={m:(D(starts[(m-1)//12]),yields[(m-1)//12],D(48)*(1-decl)**((m-1)//12)) for m in range(1,37)}
    withdrawals={m+1:(q*y,p) for m,(q,y,p) in batches.items()}
    bal=D(0);receipts_total=D(0); recognized=D(0); cashrows=[]
    for m in range(43):
        q,y,price=batches.get(m,(D(0),D(0),D(0)))
        good=q*y
        w,wp=withdrawals.get(m,(D(0),D(0)))
        wprev,wpprev=withdrawals.get(m-delay,(D(0),D(0)))
        revenue=w*wp;cash=wprev*wpprev
        recognized+=revenue;receipts_total+=cash
        manufacturing=q*32;fixed=D(300000) if 1<=m<=36 else D(0);ship=w;capex=D(12000000) if m==0 else D(0)
        net=cash-manufacturing-fixed-ship-capex;bal+=net
        ar=recognized-receipts_total;last_batch_cost=manufacturing
        row=[label,m,q,good,w,wp,revenue,cash,manufacturing,fixed,ship,capex,net,bal,ar,last_batch_cost]
        monthly.append(row);cashrows.append(row)
    minrow=min(cashrows,key=lambda r:r[13]);m36=cashrows[36]
    positive=next((r[1] for r in cashrows[1:] if r[13]>=0),'not reached')
    summary.append([label,delay,decl,*starts,*yields,minrow[1],minrow[13],m36[13],cashrows[-1][13],positive,m36[14],m36[15]])
write('data/scenario_parameters.csv','scenario|production_year|collection_delay_after_withdrawal_months|annual_price_decline|monthly_capacity_starts|monthly_starts|yield|unit_price_rmb|material_per_start_rmb|process_per_start_rmb|delivery_per_withdrawn_unit_rmb|monthly_fixed_cash_rmb|equipment_capex_rmb|depreciation_months|withdrawal_delay_months',params)
write('data/cohort_annual.csv','scenario|production_year|starts|good_units|unit_price_rmb|eventual_revenue_rmb|manufacturing_cash_rmb|delivery_cash_rmb|fixed_cash_rmb|depreciation_rmb|eventual_contribution_after_depreciation_rmb',cohorts)
write('data/scenario_monthly.csv','scenario|month|starts|good_units|withdrawals|withdrawal_price_rmb|recognized_model_revenue_rmb|cash_receipts_rmb|manufacturing_cash_rmb|fixed_cash_rmb|delivery_cash_rmb|equipment_cash_rmb|net_cash_rmb|cumulative_cash_rmb|receivables_rmb|last_batch_paid_production_cost_rmb',monthly)
write('data/scenario_summary.csv','scenario|collection_delay_months|annual_price_decline|monthly_starts_y1|monthly_starts_y2|monthly_starts_y3|yield_y1|yield_y2|yield_y3|month_of_minimum_monthend_cash|minimum_monthend_cash_rmb|m36_cash_rmb|closed_project_cash_rmb|first_nonnegative_month|m36_receivables_rmb|m36_last_batch_paid_production_cost_rmb',summary)
for r in summary:print(r[0],r[9:])
# Solve constant price decline threshold for the baseline; all cost streams fixed.
target=sum(D(x[6])+D(x[7])+D(x[8])+D(x[9]) for x in cohorts if x[0]=='baseline')
# Sum of eventual receipts by production cohort equals total paid cost at break-even.
def residual(rate):
    return sum(D(x[3])*D(48)*(1-rate)**(x[1]-1) for x in cohorts if x[0]=='baseline')-target
lo,hi=D(0),D('.2')
for _ in range(95):
    mid=(lo+hi)/2
    if residual(mid)>0: lo=mid
    else: hi=mid
rate=(lo+hi)/2
write('data/price_threshold.csv','metric|value|unit|scope',[('constant_annual_price_decline_at_break_even',rate,'ratio (decimal)','All other baseline parameters fixed; compound annual decline'),('full_baseline_cash_cost',target,'RMB','Material, processing, delivery, fixed, equipment')])
print('Price threshold',rate)
print('Evidence records',len(ev))
