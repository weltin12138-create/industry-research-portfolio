from pathlib import Path
from decimal import Decimal as D, ROUND_CEILING
import csv
ROOT=Path(__file__).resolve().parent.parent
def write(path, header, rows):
    with (ROOT/path).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
src=[
(1,'National Bureau of Statistics of China','2026年1—11月份社会消费品零售总额增长1.0%','2026-12-15','https://www.stats.gov.cn/zwfwck/sjfb/202612/t20261215_1966080.html','Table of monthly and cumulative retail sales; footnotes','Above-designated-size household appliance and audiovisual equipment retail, nominal growth; broader than smart home.'),
(2,'Xiaomi','Q3 2026 Investor Results Presentation','2026-11-24','https://ir.mi.com/static-files/c5e93e1b-97ce-4412-947b-6a8b988ce8b1#page=19','p.19; footnote 2','Connected devices and 5+ users exclude smartphone/tablet/laptop before 2026, smartphone/tablet since 2026. App/assistant MAU last month.'),
(3,'Xiaomi','Q3 2026 Results Announcement','2026-11-24','https://www.hkexnews.hk/listedco/listconews/sehk/2026/1124/2026112400538.pdf','pp.5,9–13,17–20,37–39','AIoT and lifestyle revenue/cost/GP, internet services; 2026 Q3 operating metrics and company attribution.'),
(4,'Connectivity Standards Alliance','Matter FAQ','accessed 2026-12-24','https://csa-iot.org/all-solutions/matter/matter-faq/','Local connectivity; Multi-admin; bridging; device types','Protocol supports local interoperability; remote access requires internet-connected controller; Zigbee bridging as applicable.'),
(5,'Connectivity Standards Alliance','Matter 1.6 enables more intuitive setup, multi-ecosystem and context-driven control','2026-06-17','https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/','NFC commissioning, Joint Fabric, thermostat suggestions, revocation and Next Steps','Specification released, integration adoption follows; not shipment data.'),
(6,'Connectivity Standards Alliance','Sonoff Smart Plug (certified product entry)','2026-09-15','https://csa-iot.org/csa_product/smart-plug-10/','Product Details; CSA264UOMAT55696-24','Specification1.5, Wi-Fi/Bluetooth, end product; certification distinct from adoption or sales.'),
(7,'Connectivity Standards Alliance','Morelinks Smart Thermostat H1MLH10 (certified entry)','2026-12-15','https://csa-iot.org/csa_product/smart-thermostat-h1mlh10/','Product Details; CSA2667IMAT57454-24','Specification1.5, Thread/Bluetooth, end product; function conditional on connected HVAC equipment.'),
(8,'Aqara','Hub M3 official product page','accessed 2026-12-24','https://us.aqara.com/products/hub-m3','Multi-protocol, local automation, footnotes','Manufacturer says up to 127 Thread/Zigbee devices; cloud push notifications need internet. Capability, not measured home use.'),
(9,'Tuya','Third Quarter 2026 Unaudited Financial Results Form 6-K exhibit','2026-11-23','https://www.sec.gov/Archives/edgar/data/1829118/000110465926131157/tm2630466d1_ex99-1.htm','pp.3–7,14','Product revenue and margins (rounded); exact consolidated accounts; premium customers trailing 12 months; quarter OCF.'),
(10,'Tuya','FY2025 Form 20-F','2026-04-22','https://www.sec.gov/Archives/edgar/data/1829118/000110465926046399/tuya-20251231x20f.htm','pp.120–121; Note2(r), F-20–21','Historical PaaS DBNER, revenue mix; distinct obligations; cloud/basic connectivity revenue; contract liabilities.'),
(11,'Home Assistant','Home Assistant Link','accessed 2026-12-24','https://www.home-assistant.io/link/','Pricing; benefits; cancellation','Official listed US-dollar monthly/yearly price, optional trial and service; no paid customer counts.'),
(12,'Home Assistant','Is Home Assistant free?','accessed 2026-12-24','https://www.home-assistant.io/faq/is-it-free','Free software and optional hosted subscription','Free/open source local control and optional paid hosted services.'),
(13,'US EPA / ENERGY STAR','Smart Thermostats Key Product Criteria','accessed 2026-12-24','https://www.energystar.gov/products/smart_thermostats/key_product_criteria','Tables 1/2 and actual field data process','Independent certification thresholds, not measured performance of cited product models.'),
(14,'US EPA / ENERGY STAR','Smart Thermostats FAQs for EEPS','accessed 2026-12-24','https://www.energystar.gov/products/heating_cooling/smart_thermostats/smart_thermostat_faq','Savings and test method; regional variation','EPA general estimate approx 8% heating/cooling bills or $50/year, not guaranteed.'),
(15,'European Union','Regulation (EU) 2024/2847 Cyber Resilience Act','2024-11-20 published','https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng','Art13(8),(9); Art14; Art69,71','Manufacturer support generally at least five years unless expected use shorter; vulnerability/incident reporting and staged application.'),
(16,'European Commission','Cyber Resilience Act - Reporting obligations','2026-11-23 updated','https://digital-strategy.ec.europa.eu/en/policies/cra-reporting','Main rules and reporting platform','Art14 reporting in force Sept11 2026; reports 24h/72h; final report differentiated.'),
(17,'UK Government','Regulations: consumer connectable product security','accessed 2026-12-24','https://www.gov.uk/guidance/regulations-consumer-connectable-product-security','PSTI requirements and scope','Since April29 2024 for covered devices; passwords, disclosure contacts, minimum security update period transparency.'),
(18,'European Commission','Cyber Resilience Act','accessed 2026-12-24','https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act','Application timetable','Main requirements apply Dec11 2027; reporting Sept11 2026.'),
(19,'Tuya','2026 interim report','2026-09-23','https://www.sec.gov/Archives/edgar/data/1829118/000110465926109767/tm2625922d1_ex99-1.pdf#page=6','Key Highlights, p.6 PDF, footnotes 1–2','From Jan1 2026 SaaS and others renamed AI application & others; Smart solution renamed Smart home & robot product.'),
]
source_map={n:(org,title,date,url,loc,scope) for n,org,title,date,url,loc,scope in src}
write('source_log.csv',['source_id','evidence_id','organization','title','publication_date_or_access','url','page_or_section','key_fact_or_scope','accessed_date','primary_or_secondary'],[(f'S{n:02}',f'S{n:02}',org,title,date,url,loc,scope,'2026-12-24','Primary') for n,org,title,date,url,loc,scope in src])
e=[]
def obs(n,entity,metric,period,val,unit,location=None,formula='',scope='Reported'):
    org,title,date,url,loc,sc=source_map[n]
    e.append((f'E{len(e)+1:03}',f'S{n:02}',entity,metric,period,val,unit,url,location or loc,formula,scope))
for p,v,g in [('2026-11',979,'1.3'),('2026 Jan–Nov',9906,'-3.7')]:
    obs(1,'China NBS','Household appliances and audiovisual equipment retail',p,v,'RMB 100m',scope='Above-designated-size entities, nominal retail')
    obs(1,'China NBS','YoY retail growth',p,g,'%',scope='Above-designated-size entities, nominal comparable scope')
xmetrics=[('Connected IoT devices','device million','1035.5','1203.5','16.2'),('Users with 5+ connected devices','user million','21.6','25.6','18.7'),('Xiaomi Home MAU','user million','114.6','124.1','8.3'),('Xiaomi AI Assistant MAU','user million','153.4','175.9','14.7')]
for name,unit,a,b,g in xmetrics:
    for p,v in [('2025Q3',a),('2026Q3',b)]:
        obs(2,'Xiaomi',name,p,v,unit,scope='Period-end devices / 5+ users; scope changes since 2026; MAU of last month per metric')
    obs(3,'Xiaomi',name+' reported YoY','2026Q3',g,'%',location='p.5',scope='Company disclosed rounded YoY, comparable scope change for first two metrics')
write('xiaomi_ecosystem.csv',['metric','unit','q3_2025_reported','q3_2026_reported','yoy_reported_percent','source_ids'],[(*r,'S02;S03') for r in xmetrics])
xm=[
('IoT and lifestyle','2025Q3',27552155,20957026,6595129),('IoT and lifestyle','2026Q3',27153274,21263171,5890103),
('Internet services','2025Q3',9380464,2169832,7210632),('Internet services','2026Q3',9450235,2477836,6972399),
('IoT and lifestyle','2025 Jan-Sep',98603542,75132003,23471539),('IoT and lifestyle','2026 Jan-Sep',83112434,64734477,18377957),
('Internet services','2025 Jan-Sep',27554308,6506067,21048241),('Internet services','2026 Jan-Sep',27962244,6841530,21120714)]
xrows=[]
for name,p,rev,cost,gp in xm:
    assert rev-cost==gp
    gm=D(gp)/D(rev)*100
    xrows.append((name,p,rev,cost,gp,gm,'S03'))
    for met,v in [('Revenue',rev),('Cost of sales',cost),('Gross profit',gp)]:
        obs(3,'Xiaomi '+name,met,p,v,'RMB thousand',location='Note segment information pp.37–39',scope='Disclosure category, not exclusively smart home')
    obs(3,'Xiaomi '+name,'Gross margin calculated',p,gm,'%',location='Note segment information pp.37–39',formula='gross profit/revenue*100',scope='Calculated from exact filed figures')
write('xiaomi_financials.csv',['business','period','revenue_rmb_thousand','cost_rmb_thousand','gross_profit_rmb_thousand','gm_percent','source_id'],xrows)
ts=[('PaaS','59.2','70.1','48.8','45.7','18.3'),('AI application & others','11.5','13.6','70.8','75.7','18.6'),('Smart home & robot product','11.8','15.0','23.8','19.3','26.7')]
for nam,a,b,c,d,g in ts:
    for p,r,m in [('2025Q3',a,c),('2026Q3',b,d)]:
        obs(9,'Tuya '+nam,'Revenue',p,r,'USD million','p.5',scope='Published rounded non-additive product-category amounts')
        obs(9,'Tuya '+nam,'Gross margin',p,m,'%','p.5')
    obs(9,'Tuya '+nam,'Revenue growth YoY','2026Q3',g,'%',location='p.5',scope='Company-reported growth from unrounded figures')
write('tuya_business_mix.csv',['business','rev_2025q3_usd_million','rev_2026q3_usd_million','gm_2025q3_percent','gm_2026q3_percent','revenue_yoy_percent','source_id'],[(*r,'S09') for r in ts])
tg=[
('Revenue',82487,98613),('Cost of revenue',42685,53415),('Gross profit',39802,45198),('R&D',22775,24975),
('Selling and marketing',7993,9342),('General and administrative',8474,5258),('Other operating income, net',3237,3265),('Net operating expenses',36005,36310),('Operating profit',3797,8888),('Net profit',14972,18539)]
for m,a,b in tg:
    for p,v in [('2025Q3',a),('2026Q3',b)]:obs(9,'Tuya consolidated',m,p,v,'USD thousand',location='p.14')
for m,a,b,u in [('Operating cash flow',30,12.7,'USD million'),('Overall gross margin',48.3,45.8,'%'),('Operating margin',4.6,9,'%'),('Premium PaaS customers',280,331,'customers'),('Premium customer share of PaaS revenue',88,89.6,'%')]:
    for p,v in [('2025Q3',a),('2026Q3',b)]:obs(9,'Tuya consolidated',m,p,v,u,location='p.3–4',scope='Premium count trailing 12 months; revenue share quarter; other measures quarter')
write('tuya_consolidated.csv',['metric','q3_2025_usd_thousand','q3_2026_usd_thousand','source_id'],[(*r,'S09') for r in tg])
for p,paa,ss,saas,allr,conn in [('2023',167694,26517,35779,229990,1237),('2024',217069,41965,39583,298617,968),('2025',231209,45702,44880,321791,1119)]:
    for m,v in [('PaaS',paa),('Smart solution',ss),('SaaS and others',saas),('Total revenue',allr),('PaaS cloud connectivity and basic IoT service revenue',conn)]:obs(10,'Tuya',m,p,v,'USD thousand',location='Note2(r) F-20–21',scope='2025 report terminology; connectivity/basic service component of PaaS, not all service revenue')
hist=[('2023-12-31',103),('2024-03-31',116),('2024-06-30',127),('2024-09-30',124),('2024-12-31',122),('2025-03-31',118),('2025-06-30',114),('2025-09-30',109),('2025-12-31',102)]
for p,v in hist:obs(10,'Tuya','PaaS DBNER',p,v,'%',location='p.120',scope='Trailing 12m revenue for same prior-period paying customer cohort; not consumer retention; Q3 2026 not disclosed')
write('tuya_dbner.csv',['period_end','dbner_percent','source_id'],[(p,v,'S10') for p,v in hist])
for m,a,b in [('Remaining performance obligations',7902,10084),('Current deferred revenue',7525,9732),('Noncurrent deferred revenue',377,352),('Contract liability incl advances',39248,39414)]:
    for p,v in [('2024-12-31',a),('2025-12-31',b)]:obs(10,'Tuya','Note2(r) '+m,p,v,'USD thousand',location='F-21',scope='Remaining performance obligation amount excludes contracts of one year or less under practical expedient; contract liability includes advances')
obs(8,'Aqara Hub M3','Maximum supported Thread/Zigbee devices','2026-12-24',127,'devices',scope='Manufacturer specification, conditional; not actual active household')
for m,v,u in [('Monthly USD price',6.5,'USD/month'),('Annual USD price',65,'USD/year'),('Free trial',31,'days')]:obs(11,'Home Assistant Link',m,'2026-12-24',v,u,scope='Published offer, not actual paid revenue')
for m,v,u in [('Network standby average max',3,'W'),('Network standby entry time max',5,'minutes'),('Heating runtime reduction lower 95% CI minimum',8,'%'),('Cooling runtime reduction lower 95% CI minimum',10,'%'),('Heating nationally weighted average of regional 20th percentiles minimum',4,'%'),('Cooling nationally weighted average of regional 20th percentiles minimum',5,'%')]:obs(13,'EPA ENERGY STAR',m,'2026-12-24',v,u,scope='Qualification criteria not realized results')
obs(14,'EPA ENERGY STAR','Estimated typical heating/cooling bill savings','accessed 2026-12-24',8,'%',scope='General estimate; not all equipment/region/user')
obs(14,'EPA ENERGY STAR','Estimated typical annual cost savings','accessed 2026-12-24',50,'USD/year',scope='General estimate; not all equipment/region/user')
for n,m,p,v,u in [(15,'Support period minimum, unless expected use shorter','main obligations from 2027-12-11',5,'years'),(16,'Early warning deadline','from 2026-09-11',24,'hours'),(16,'Full notification deadline','from 2026-09-11',72,'hours'),(16,'Exploited vulnerability final after remedy available','from 2026-09-11',14,'days'),(16,'Severe incident final after full notification','from 2026-09-11',1,'month')]:obs(n,'EU CRA',m,p,v,u,scope='Legal requirement per scope/applicable product; not across all markets')
write('data/evidence.csv',['evidence_id','source_id','entity','metric','period','value','unit','source_url','location','formula','scope'],e)
# move chart tables to data (source_log remains root)
for f in ('xiaomi_ecosystem.csv','xiaomi_financials.csv','tuya_business_mix.csv','tuya_consolidated.csv','tuya_dbner.csv'):
    (ROOT/f).replace(ROOT/'data'/f)
# Independent author scenario, all RMB (not published cost).
params=[('Separate',600000,450000,150000,150000,120000,58,8,4,'0.12',20,'0.04',30,'0.6',100),
        ('Shared',1200000,120000,100000,260000,55000,62,8,3,'0.08',20,'0.03',30,'0.6',100)]
heads=['architecture','core_development_rmb','ecosystem_integration_per_rmb','ecosystem_testing_certification_per_rmb','annual_core_security_support_rmb','annual_ecosystem_maintenance_per_rmb','bom_per_retained_rmb','fulfillment_per_retained_rmb','return_net_loss_per_retained_rmb','setup_contact_prob','setup_contact_net_cost_rmb','warranty_event_prob_5y','warranty_event_net_cost_rmb','annual_connectivity_support_per_retained_rmb','net_revenue_per_retained_rmb']
write('data/scenario_parameters.csv',heads,params)
def model(par,K,N,Y=5,bom_override=None):
    name,core,adapt,test,maint,emaint,bom,deliver,ret,rp,rc,wp,wc,conn,price=par
    K,N,Y=map(D,[K,N,Y]);core,adapt,test,maint,emaint,bom,deliver,ret,rp,rc,wp,wc,conn,price=map(D,map(str,par[1:]))
    if bom_override is not None:bom=D(bom_override)
    pre=core+K*(adapt+test);support=Y*(maint+K*emaint);fixed=pre+support
    contact=rp*rc; warr=wp*wc; communication=conn*Y;var=bom+deliver+ret+contact+warr+communication
    revenue=N*price;cost=N*var+fixed;contribution=revenue-cost;break_even=(fixed/(price-var)).to_integral_value(rounding=ROUND_CEILING)
    return [name,K,N,Y,bom,pre,support,fixed,contact,warr,communication,var,N*var,cost,cost/N,revenue,contribution,break_even]
outhead=['architecture','ecosystems','retained_units','support_years','bom_rmb_each','prelaunch_fixed_rmb','lifetime_fixed_support_rmb','total_fixed_rmb','setup_support_rmb_each','warranty_rmb_each','connectivity_support_rmb_each','variable_rmb_each','total_variable_rmb','lifetime_cost_rmb','cost_rmb_each','revenue_rmb','lifetime_contribution_rmb','breakeven_retained_units']
scenes=[model(par,3,N) for N in (100000,250000,500000,750000) for par in params]
write('data/lifecycle_scenarios.csv',outhead,scenes)
krows=[]
for K in [1,2,3]:
    a,b=[model(par,K,250000) for par in params]; fs=a[7]-b[7];delta=b[11]-a[11]
    cross=fs/delta if fs>0 else ''
    krows.append([K,a[7],b[7],fs,delta,cross,a[17],b[17],a[16],b[16],b[16]-a[16]])
write('data/ecosystem_sensitivity.csv',['ecosystems','separate_fixed_rmb','shared_fixed_rmb','fixed_saving_rmb','shared_variable_premium_rmb','cost_crossover_units_exact','separate_breakeven','shared_breakeven','separate_contribution_at_250k_rmb','shared_contribution_at_250k_rmb','shared_saving_at_250k_rmb'],krows)
brows=[]
a=model(params[0],3,250000)
for premium in (2,4,6,8):
    b=model(params[1],3,250000,bom_override=58+premium);fs=a[7]-b[7];delta=b[11]-a[11]
    brows.append([premium,b[11],delta,fs,fs/delta if delta>0 else '',b[16]-a[16]])
write('data/bom_sensitivity.csv',['shared_bom_premium_vs_separate_rmb_each','shared_var_rmb_each','shared_variable_premium_rmb_each','fixed_saving_rmb','cost_crossover_units_exact','shared_saving_at_250k_rmb'],brows)
print('sources',len(src),'evidence',len(e),'main scenario',scenes[2:4],'K',krows,'BOM',brows)
