# 可复算模型 · Financial and operating models

Excel 工作簿对应各篇公开研究，不另存一套数字。下载工作簿后，先另存副本，再改输入格，保留公式格和原始披露页。请用支持公式重算的电子表格软件打开；GitHub 的文件预览不计算公式。以下算例均为**作者设定的情景**，不是订单、报价、公司业绩或收益预测。

| 问题 / Model | 工作表、输入与输出 |
|---|---|
| [先进封装材料：客户切换成本与股东回报](../output/company_comparison.xlsx) | 在 `Materials customer cost` 的 B2:C8 输入月投片量、认证覆盖、用料、良率、价格及切换费用，第 14 行输出每片合格晶圆的首年成本。再看 `Materials monthly cash` 和 `Materials equity scenarios` 分析月度资金占用与股权回报。 |
| [国产 AI 芯片：验收、现金流与退出](../output/china_ai_chips_company_comparison.xlsx) | 在 `AI unit economics` 的 B2:D9 调整订单、供货及交付能力、验收率、净售价与成本；第 10、13、14 行分别给出验收量、扣除固定支出后的贡献和盈亏平衡验收量。`AI exit sensitivity` 的 B2:B12 是用于比较融资和退出条件的情景输入。 |
| [半导体国产替代：单位推理成本](../output/semiconductor_substitution_evidence.xlsx) | 在 `情景复算` 的 B:I 输入设备价、折旧年限、年运维、设施功率、有效机时、电价、适配费和达标吞吐；J:M 输出电费、年总成本、全年达标输出和每百万达标词元的成本。先固定任务、质量和时延，再比较两套系统。 |
| [工业人形机器人：工位成本、交付缺口和回款](../output/industrial_humanoid_robots_evidence.xlsx) | 在 `TCO情景复算` 的 C:R 输入班次、需求、设备及运营成本、工时、节拍和验收率；V、W、AC、AD 列分别是实际合格产量、数量缺口、每件成本和需求是否满足。`供应商现金假设` 与 `供应商现金月度复算` 将安装、验收、回款三件事分开计算。 |
| [核心零部件：自制与外购成本](../output/humanoid_components_cost_evidence.xlsx) | 在 `自制外购复算` 的 B:T 列修改年需求、一次良率、外购价、设备工装投入、返工率与成本；V、AA、AC、AF、AH 列给出最终良率、合格产能、未满足需求、自制计划产出总成本、外购总成本。AJ 列只有自制满足全部需求时才比较两者的全量差额。 |
| [具身智能模型、数据与软件：采集、API 与多站复用](../output/embodied_ai_model_data_software_evidence.xlsx) | `数据采集复算` 的 B:G、L:M、P、R、T:W 为采集及验证输入，X:Y 为总费用及省下的金额；`API费用复算` 的 B:E、G:H、K:L 为请求、词元和费率输入，O:P 为月账单和任务单位费用；`多站复用复算` 的 A:G 输入站数、工时和共同开发费，N:O 输出节省金额及最低站数。 |
| [智能手机高端化：渠道贡献、保本销量与收入量价桥](../output/smartphone_premiumization_evidence.xlsx) | 渠道模型输入表修改成交价、制造与销售成本、退货、固定费用及渠道占比；每台渠道贡献、年度渠道敏感性和小米收入量价桥复算表区分作者情景与公司披露。 |
| [AI PC：端侧推理费用及硬件溢价](../output/ai_pc_commercialization_evidence.xlsx) | 推理成本与门槛复算表比较同等合格任务的云端与混合推理总成本，输入任务频率、质量达标率、公开 API 费率、设备溢价、电力及支持费；OEM 溢价与毛利复算表考察整机成本与净收入情景。 |
| [AI 智能眼镜：留存及经营贡献](../output/ai_smart_glasses_evidence.xlsx) | 五情景经营复算、逐月活跃及贡献复算表按初始订单、退货、激活率、留存率、每月服务成本及固定费复算；所有经营情景均为作者假设。 |
| [折叠屏手机：良率、保修和库存](../output/foldable_smartphones_evidence.xlsx) | 三档良率成本复算、保修率敏感性和库存及现金敏感性表将各阶段通过率、返工、合格产出、成本和保修支出分别计算；库存情景与实际财务披露分开。 |
| [智能家居与AIoT：架构及生命周期成本](../output/smart_home_aiot_commercialization_evidence.xlsx) | 两架构成本参数、八组生命周期复算、生态数量与物料成本敏感性表，区分固定开发支持、设备用料与保留销量。 |
| [扫地机器人：海外订单贡献与资金缺口](../output/robot_vacuum_globalization_evidence.xlsx) | 订单模型可编辑输入、六情景订单复算、逐月资金复算及地区毛利变动复算表分别处理关税、汇率、退货、价格和回款期。 |
| [智能穿戴与健康服务](../output/smart_wearables_health_services_evidence.xlsx) | 模型可编辑参数、五情景经营复算、逐月会员贡献复算及Zepp利润累计桥复算表。 |
| [无线耳机功能与品牌溢价](../output/wireless_earbuds_brand_premium_evidence.xlsx) | 原款订单经济性、六情景增量经营复算、企业分部毛利与现金流、芯片量价及耳机成本构成复算。 |
| [游戏主机与掌机](../output/gaming_consoles_platform_economics_evidence.xlsx) | 共享情景输入、六种平台情景、24月逐月贡献和经济门槛表。 |
| [消费电子精密制造与供应链](../output/consumer_electronics_supply_chain_evidence.xlsx) | 可编辑生产参数、逐月现金计算、年度项目贡献、五种资金情景与基准年降价门槛表。 |

### 从输入走到结果 · Six worked checks

1. **材料：认证成本怎样影响首年账单？** 在客户成本表的候选方案中，25,000 片/月 × 80% × 12 个月 × 4 克/片 = 960 公斤/年。以 2,000 元/公斤计，材料采购是 192 万元；加上 12 万元认证费和 8 万元切换损失，首年是 **212 万元**。合格晶圆数为 235,200 片，折合 **9.01 元/合格片**。这是选定材料的成本，不是整片晶圆的制造成本。
2. **芯片：4,800 张验收卡能覆盖固定支出吗？** 8,000 张订单、7,000 张供货能力和 6,000 张安装能力中，安装量先构成瓶颈；80% 验收率对应 4,800 张。每张贡献 12,000 元，合计 5,760 万元，比 6,000 万元固定现金支出少 **240 万元**；盈亏平衡量为 **5,000 张验收卡**。若初始持股 10% 且被两轮融资各稀释 20%，终局持股为 6.4%；5,000 万元投入要回收 3 倍，所需退出股权价值约 **23.44 亿元**。这是静态毛回款倍数计算，非年化回报。
3. **推理：设备便宜，单位成本会怎样？** 首年候选设备采购 90 万元，折旧 3 年，年运维 20 万元，适配费 10 万元，电费 5.76 万元。年总成本 **65.76 万元**，除以 6,000 小时 × 3,600 秒 × 1,500 达标词元/秒，得到 **20.30 元/百万达标输出词元**。同年基准为 15.00 元；候选后续年度不再计首年适配费，降至 17.21 元。底表见[推理成本四组情景](../reports/semiconductor-substitution/data/technical_scenarios.csv)。
4. **工位：用实际合格数还是理论产能？** 单班人工方案年排班 2,000 小时，理论达标产能 127,360 件，需求仅 80,000 件，因此分母为 80,000。10.824 万元年总成本，对应 **1.353 元/合格件**。若产能低于需求，还要查看缺口；只比每件成本会漏掉无法交付的订单。底表见[工位情景表](../reports/industrial-humanoid-robots/data/tco_scenarios.csv)。

5. **零部件：需求足够，自制一定便宜吗？** 在基准情景，一次良率 92%，初次不良件中一半返工、返工成功率 75%，最终良率为 95%。需求 6,000 件，需要 6,316 次初始加工，期内最大合格产能为 17,943 件。自制总成本 741.8092 万元，外购总成本 834 万元，前者低 **92.1908 万元**。若将需求提至 18,000 件，产能缺口 57 件；此时不比较覆盖不同产量的两个全量成本。底表见[自制外购情景](../reports/humanoid-components-cost/data/make-buy-scenario.csv)。
6. **软件：重复站点与数据复用能否降低费用？** 混合采集假设 3,000 条真实合格记录及 3,000 条仿真合格记录，总成本 **146,250 元**，较全真实采集 170,000 元节省 23,750 元；若增加 30,000 元真实验证，成本升至 176,250 元。仅在同一未参与训练的真实测试集达标时才比较。另一个多站情景中，独立适配成本 135,000 元/站，共享后的边际成本 63,000 元/站，共同开发费 300,000 元，至少 **5 个达标站点** 才会节省总费用。API 的 10,000 项月任务、基础每项 3 次调用，其中 20% 额外调用一次，对应 32,000 次调用；按当期公开费率及设定词元量，月账单 128 美元。详见[数据采集](../reports/embodied-ai-model-data-software/data/data_collection_scenarios.csv)、[复用情景](../reports/embodied-ai-model-data-software/data/software_reuse_scenarios.csv)、[API 费用](../reports/embodied-ai-model-data-software/data/api_usage_scenarios.csv)。

**English quick start.** Copy the original workbook; change the assumptions in the input ranges above, not the recorded filings or output formulas. Start with delivered and accepted units when comparing operating economics; use actual receipts when measuring cash. The six examples cover cost per qualified wafer, break-even card acceptance and dilution, inference cost per million qualified output tokens, cost per accepted factory unit, make-or-buy decisions subject to yield and throughput, and data/API/multi-site software cost. The latter two compare equivalent qualified output; announced tariffs or contracts are not actual deployment costs. Values are illustrative, with currencies and physical units as indicated. See the [source-linked datasets](../datasets/README.md) for observations rather than scenarios.

**复核 / Verification.** 在仓库根目录运行 `python models/verify_examples.py`。脚本读取这六个 Excel 的实际输入及对应公式单元格，用独立算式核对上面的结果，并与原情景 CSV 对照。仅需 Python 3.8+，不调用网络，也不修改工作簿。这是指定算例和新增工作簿中多组情景的核验，不是对每个电子表格单元格的审计。

### 消费电子算例 / Consumer electronics examples

- [手机渠道情景](../reports/smartphone-premiumization/data/scenarios.csv)：在作者设定的直营渠道情景，含税成交价 6,328 元 ÷ 1.13 = 5,600 元不含税收入，扣除制造、履约、支付获客、退货和保修成本，单位贡献约 **2,118.26 元/保留售出台**。
- [AI PC 推理成本情景](../reports/ai-pc-commercialization/data/inference_tco.csv)：在每日 100 项任务、三年、240 工作日/年、80% 本地达标率的作者情景下，纯云端费用 46.80 美元，设备溢价、设置、支持、电费与回退合计的混合方案费用 **301.76 美元**。费率和运行条件为报告规定的比较口径。原报告[手机复现说明](../reports/smartphone-premiumization/REPRODUCE.md)、[AI PC 复现说明](../reports/ai-pc-commercialization/REPRODUCE.md)给出独立构建与核验命令；上方通用模型复算脚本保留此前六组研究验证，不会隐式修改新增工作簿。

- [智能眼镜经营情景](../reports/ai-smart-glasses/data/model_scenarios.csv)：基准作者情景中 1,000 个初始订单乘 92% 保留率再乘 80% 激活率，首月活跃当量 **736**；按 88% 月度留存复算逐月活跃量、服务成本与经营贡献。[复现说明](../reports/ai-smart-glasses/REPRODUCE.md)。
- [折叠屏良率情景](../reports/foldable-smartphones/data/yield_scenarios.csv)：基准作者情景设定 100,000 次初始投入，经三阶段良率及一次返工得到 **82,764 件预期合格产出**，在假设全部合格件售出的口径下核算贡献。[复现说明](../reports/foldable-smartphones/REPRODUCE.md)。

- [智能家居生命周期情景](../reports/smart-home-aiot-commercialization/data/lifecycle_scenarios.csv)：250,000 台保留销量的作者情景中，分别适配的生命周期成本为 **96.40 元/台**，共享架构为 **94.44 元/台**；由固定支持成本与不同物料成本复算。[复现说明](../reports/smart-home-aiot-commercialization/REPRODUCE.md)。
- [扫地机器人出口情景](../reports/robot-vacuum-globalization/data/model_scenarios.csv)：基准作者情景中 10,000 台初始订单、8% 退货率对应 9,200 台保留销量，扣除各项假设成本及固定费用后贡献 **677,680 美元**。现金缺口以逐月收支另行复算。[复现说明](../reports/robot-vacuum-globalization/REPRODUCE.md)。

- [智能穿戴与健康服务：模型与复现](../reports/smart-wearables-health-services/REPRODUCE.md)，含可编辑 Excel 和逐项 CSV 对照。本报告的作者情景与披露数据分别列示。

- [无线耳机功能与品牌溢价：模型与复现](../reports/wireless-earbuds-brand-premium/REPRODUCE.md)，含可编辑 Excel 和逐项 CSV 对照。本报告的作者情景与披露数据分别列示。

- [游戏主机与掌机：模型与复现](../reports/gaming-consoles-platform-economics/REPRODUCE.md)，含可编辑 Excel 和逐项 CSV 对照。本报告的作者情景与披露数据分别列示。

- [消费电子精密制造与供应链：模型与复现](../reports/consumer-electronics-supply-chain/REPRODUCE.md)，含可编辑 Excel 和逐项 CSV 对照。本报告的作者情景与披露数据分别列示。

### 半导体与具身智能专题 / Semiconductor and embodied intelligence models

- **HBM 与先进 DRAM / HBM and advanced DRAM**：[可编辑 Excel](../output/hbm-advanced-dram-model.xlsx) · [复现说明](../reports/hbm-advanced-dram/REPRODUCE.md) · [编号来源](../reports/hbm-advanced-dram/source_log.csv)。从服务器规格、产出与堆叠良率分析供给约束及实际交付能力。

- **功率半导体应用经济性 / Economics of power semiconductors**：[可编辑 Excel](../output/power-semiconductors-model.xlsx) · [复现说明](../reports/power-semiconductors/REPRODUCE.md) · [编号来源](../reports/power-semiconductors/source_log.csv)。对照碳化硅与氮化镓在汽车及电源应用中的设计、成本效率和客户采用。

- **仓储移动机器人部署价值 / Warehouse mobile robot deployment**：[可编辑 Excel](../output/warehouse-mobile-robots-model.xlsx) · [复现说明](../reports/warehouse-mobile-robots/REPRODUCE.md) · [编号来源](../reports/warehouse-mobile-robots/source_log.csv)。分解拣选吞吐、车队利用率、包装瓶颈和投资回收期。

- **柔性工业抓取商业化 / Flexible industrial picking**：[可编辑 Excel](../output/flexible-industrial-picking-model.xlsx) · [复现说明](../reports/flexible-industrial-picking/REPRODUCE.md) · [编号来源](../reports/flexible-industrial-picking/source_log.csv)。从抓取成功率、合格吞吐及异常接管推导单件合格交付成本。

### 公司研究 / Company Research

各研究使用原始披露货币，跨地区的统计口径及作者情景见各报告。

- **字节跳动B端：企业软件、模型与广告 / ByteDance Enterprise: Software, Models and Advertising**：[可编辑工作簿](../output/bytedance-enterprise-model.xlsx) · [编号来源](../reports/bytedance-enterprise/source_log.csv) · [研究正文](../reports/bytedance-enterprise/README.md) · [模型生成源](../reports/bytedance-enterprise/build_model.py)。
- **字节跳动C端：内容消费与交易 / ByteDance Consumer: Content and Commerce**：[可编辑工作簿](../output/bytedance-consumer-model.xlsx) · [编号来源](../reports/bytedance-consumer/source_log.csv) · [研究正文](../reports/bytedance-consumer/README.md) · [模型生成源](../reports/bytedance-consumer/build_model.py)。
- **华为企业市场：网络、云与迁移 / Huawei Enterprise: Networks, Cloud and Migration**：[可编辑工作簿](../output/huawei-enterprise-model.xlsx) · [编号来源](../reports/huawei-enterprise/source_log.csv) · [研究正文](../reports/huawei-enterprise/README.md) · [模型生成源](../reports/huawei-enterprise/build_model.py)。
- **华为终端：国内竞争与新加坡零售 / Huawei Consumer: Mainland Competition and Singapore Retail**：[可编辑工作簿](../output/huawei-consumer-model.xlsx) · [编号来源](../reports/huawei-consumer/source_log.csv) · [研究正文](../reports/huawei-consumer/README.md) · [模型生成源](../reports/huawei-consumer/build_model.py)。
- **新加坡航空：双品牌客运 / Singapore Airlines: Dual-Brand Passenger Economics**：[可编辑工作簿](../output/sia-model.xlsx) · [编号来源](../reports/sia/source_log.csv) · [研究正文](../reports/sia/README.md) · [模型生成源](../reports/sia/build_model.py)。
- **昇菘：社区超市覆盖与回收 / Sheng Siong: Neighbourhood Coverage and Store Payback**：[可编辑工作簿](../output/shengsiong-model.xlsx) · [编号来源](../reports/shengsiong/source_log.csv) · [研究正文](../reports/shengsiong/README.md) · [模型生成源](../reports/shengsiong/build_model.py)。
- **Shopee：平台收入与履约经济性 / Shopee Across Markets: Platform Revenue and Fulfilment**：[可编辑工作簿](../output/shopee-model.xlsx) · [编号来源](../reports/shopee/source_log.csv) · [研究正文](../reports/shopee/README.md) · [模型生成源](../reports/shopee/build_model.py)。
- **华住中国：酒店网络与单房收益 / H World China: Hotel Network and Room Revenue**：[可编辑工作簿](../output/hworld-model.xlsx) · [编号来源](../reports/hworld/source_log.csv) · [研究正文](../reports/hworld/README.md) · [模型生成源](../reports/hworld/build_model.py)。
- **泡泡玛特：角色组合与库存回收 / POP MART: Character Portfolios and Inventory Recovery**：[可编辑工作簿](../output/popmart-model.xlsx) · [编号来源](../reports/popmart/source_log.csv) · [研究正文](../reports/popmart/README.md) · [模型生成源](../reports/popmart/build_model.py)。
- **多邻国：学习习惯与订阅价值 / Duolingo: Learning Habits and Subscription Value**：[可编辑工作簿](../output/duolingo-model.xlsx) · [编号来源](../reports/duolingo/source_log.csv) · [研究正文](../reports/duolingo/README.md) · [模型生成源](../reports/duolingo/build_model.py)。
- **Grab东南亚配送与出行 / Grab: Southeast Asian Delivery and Mobility**：[可编辑工作簿](../output/grab-model.xlsx) · [编号来源](../reports/grab/source_log.csv) · [研究正文](../reports/grab/README.md) · [模型生成源](../reports/grab/build_model.py)。
- **瑞幸咖啡：新加坡本地经营 / Luckin Coffee: Singapore Store Economics**：[可编辑工作簿](../output/luckin-singapore-model.xlsx) · [编号来源](../reports/luckin-singapore/source_log.csv) · [研究正文](../reports/luckin-singapore/README.md) · [模型生成源](../reports/luckin-singapore/build_model.py)。
- **瑞幸咖啡：大陆市场扩店与盈利 / Luckin Coffee: Mainland China Expansion and Profitability**：[可编辑工作簿](../output/luckin-mainland-model.xlsx) · [编号来源](../reports/luckin-mainland/source_log.csv) · [研究正文](../reports/luckin-mainland/README.md) · [模型生成源](../reports/luckin-mainland/build_model.py)。

### 经营与产业专题 / Company and industry studies

- **比亚迪新能源汽车：产销、盈利与海外拓展 / BYD’s New Energy Vehicles: Sales, Profitability and Overseas Expansion**：[data.csv](../reports/byd-new-energy-vehicles/data/data.csv) · [来源 / Sources](../reports/byd-new-energy-vehicles/source_log.csv) · [Excel](../output/byd-new-energy-vehicles-model.xlsx) · [正文 / Report](../reports/byd-new-energy-vehicles/README.md)
- **台积电晶圆代工：先进制程、资本开支与经营表现 / TSMC’s Foundry Business: Advanced Nodes, Capital Spending and Operating Performance**：[exhibits.csv](../reports/tsmc-foundry-economics/data/exhibits.csv) · [来源 / Sources](../reports/tsmc-foundry-economics/source_log.csv) · [Excel](../output/tsmc-foundry-economics-model.xlsx) · [正文 / Report](../reports/tsmc-foundry-economics/README.md)
- **微软云与 AI：收入增长、算力投入与现金回收 / Microsoft Cloud and AI: Revenue Growth, Capacity Investment and Cash Flow**：[data.csv](../reports/microsoft-cloud-ai/data/data.csv) · [来源 / Sources](../reports/microsoft-cloud-ai/source_log.csv) · [Excel](../output/microsoft-cloud-ai-model.xlsx) · [正文 / Report](../reports/microsoft-cloud-ai/README.md)
- **美团本地生活：配送、到店与单位经济性 / Meituan Local Commerce: Delivery, In-Store Services and Unit Economics**：[data.csv](../reports/meituan-local-commerce/data/data.csv) · [来源 / Sources](../reports/meituan-local-commerce/source_log.csv) · [Excel](../output/meituan-local-commerce-model.xlsx) · [正文 / Report](../reports/meituan-local-commerce/README.md)

## 医疗科技 / Medical technology

- **直观医疗达芬奇手术机器人：美国手术需求与设备采购 / Intuitive Surgical’s da Vinci Systems: US Procedure Demand and Equipment Procurement**: [CSV](../reports/intuitive-da-vinci-us/data) · [来源 / Sources](../reports/intuitive-da-vinci-us/data/source_log.csv) · [Excel](../output/intuitive-da-vinci-us-model.xlsx) · [正文 / Report](../reports/intuitive-da-vinci-us/README.md)

## 能源基础设施 / Energy infrastructure

- [新加坡数据中心供电：能效与用电成本](../reports/singapore-data-centre-power/README.md) · [sg-datacentre-power-model.xlsx](../output/sg-datacentre-power-model.xlsx)
- [加州电网侧储能：装机增长与项目收益](../reports/california-grid-battery-economics/README.md) · [california-battery-economics.xlsx](../output/california-battery-economics.xlsx)
- [中国公共快充站：运营模式与盈亏平衡](../reports/china-public-fast-charging-economics/README.md) · [china-public-fast-charging.xlsx](../output/china-public-fast-charging.xlsx)
- [三个市场的补充情景 / Supplemental scenarios](../output/energy-infrastructure-scenario-supplement.xlsx) · Singapore（新元）、California（美元）、China（人民币）。


## 补充决策模型 / Supplemental decision models

- [补充测算工作簿：二供切换与扩产增量现金 / Supplemental calculations: supplier switching and expansion cash flow](../output/advanced-packaging-materials-decision-supplement.xlsx)
- [补充测算工作簿：采购成本、降价门槛与月内资金缺口 / Supplemental calculations: purchase cost, price thresholds and within-month funding gap](../output/china-ai-chips-decision-supplement.xlsx)


## 消费电子补充决策模型 / Consumer electronics supplemental models

- [补充测算工作簿：高端渠道份额与费用回收 / Supplemental calculations: premium-channel share and overhead recovery](../output/smartphone-premiumization-decision-supplement.xlsx)
- [补充测算工作簿：高价位出货与端侧推理人工成本 / Supplemental calculations: premium shipments and on-device inference labor cost](../output/ai-pc-commercialization-decision-supplement.xlsx)
- [补充测算工作簿：出货情景与现金回收门槛 / Supplemental calculations: shipment scenario and cash-recovery threshold](../output/foldable-smartphones-decision-supplement.xlsx)


## 消费电子补充决策模型 / Consumer electronics supplemental models

- [消费级眼镜、穿戴及耳机共享情景模型 / Shared consumer wearables & earbuds scenarios](../output/Batch5-R2-decision-calculations.xlsx) · G1 and G2 眼镜；W1 穿戴出货；W2 穿戴订阅；E2 耳机联动。


## 消费电子补充决策模型 / Consumer electronics supplemental models

- [补充测算工作簿：平台共享方案与业务毛利 / Supplemental calculations: shared platform economics and business gross profit](../output/smart_home_aiot_commercialization_review_supplement.xlsx)
- [补充测算工作簿：海外出货现金与折扣退货 / Supplemental calculations: export cash flow, discounts and returns](../output/robot_vacuum_globalization_review_supplement.xlsx)
- [补充测算工作簿：主机与内容组合情景 / Supplemental calculations: hardware and content mix scenarios](../output/gaming_consoles_platform_economics_review_supplement.xlsx)
- [补充测算工作簿：订单价格、生产现金与投资回报 / Supplemental calculations: order pricing, manufacturing cash flow and investment returns](../output/consumer_electronics_supply_chain_review_supplement.xlsx)

## 具身智能补充决策模型 / Embodied AI supplemental models

- [具身智能补充测算：工位经济性、模组采购、软件复用 / Embodied AI: supplemental workstation economics, component sourcing and software reuse](../output/Weltin-Embodied-R2-supplementary-calculations.xlsx) · industrial-humanoid-robots: I2; humanoid-components-cost: C1; C2; embodied-ai-model-data-software: S1; S2.
- [补充测算工作簿：货量与排班兑现门槛 / Supplemental calculations: volume and staffing-realisation thresholds](../output/warehouse-mobile-robots-supplement-r2.xlsx) · warehouse-mobile-robots: Decision.
- [补充测算工作簿：工位经济性与人工支出回收门槛 / Supplemental calculations: station economics and labour-cost recovery thresholds](../output/flexible-industrial-picking-supplement-r2.xlsx) · flexible-industrial-picking: Decision.

## 公司研究补充决策模型 / Company research supplemental models

- [瑞幸中国大陆：自提转单及优惠空间补充测算 / Luckin Mainland: pickup conversion and promotion headroom supplementary calculations](../output/luckin-mainland-supplement-r2.xlsx) · luckin-mainland: Scenario R2.
- [瑞幸新加坡：单杯回款、保本与促销新增需求补充测算 / Luckin Singapore: unit receipts, break-even and incremental campaign demand supplementary calculations](../output/luckin-singapore-supplement-r2.xlsx) · luckin-singapore: Scenario R2.
- [泡泡玛特：首批订货、清仓与现金回收补充测算 / Pop Mart: first-batch sell-through, clearance and cash recovery supplementary calculations](../output/popmart-supplement-r2.xlsx) · popmart: Scenario R2.
- [Grab、昇菘与新航：补充经营情景测算 / Grab, Sheng Siong and Singapore Airlines: supplemental operating scenarios](../output/batch10-scenario-supplement.xlsx) · grab: Grab; shengsiong: Sheng Siong; sia: SIA.
- [多邻国、华住与Shopee：产品试验、单店门槛及促销情景 / Duolingo, H World and Shopee: trial, property thresholds and promotion scenarios](../output/Batch11-decision-clarifications.xlsx) · duolingo: Duolingo; hworld: HWorld; shopee: Shopee.
- [华为与字节跳动：补充零售、迁移及增量情景测算 / Huawei and ByteDance: supplemental retail, migration and incremental scenarios](../output/batch12-reader-response-scenarios.xlsx) · huawei-consumer: Retail_Returns; huawei-enterprise: Retirement_Gate; bytedance-consumer: Incremental_Test; bytedance-enterprise: Matured_Orders; Upgrade_Baseline.

## Company and product studies · 业务与产品研究（2026-12）

- [兆易创新专用型存储芯片：销量、库存与单位毛利 / GigaDevice specialty memory: unit sales, stock and gross profit per chip](../reports/gigadevice-specialty-memory-unit-economics/) · [中文 PDF](../output/gigadevice-specialty-memory-unit-economics-report-zh.pdf) · [English PDF](../output/gigadevice-specialty-memory-unit-economics-report-en.pdf) · [Excel](../output/gigadevice-specialty-memory-unit-economics-model.xlsx) · [CSV](../reports/gigadevice-specialty-memory-unit-economics/data/) · [Sources](../reports/gigadevice-specialty-memory-unit-economics/source_log.csv)
- [思特威手机 CMOS 图像传感器：高端导入与销量证据 / SmartSens smartphone CMOS image sensors: premium adoption and shipment evidence](../reports/smartsens-smartphone-cis/) · [中文 PDF](../output/smartsens-smartphone-cis-report-zh.pdf) · [English PDF](../output/smartsens-smartphone-cis-report-en.pdf) · [Excel](../output/smartsens-smartphone-cis-model.xlsx) · [CSV](../reports/smartsens-smartphone-cis/data/) · [Sources](../reports/smartsens-smartphone-cis/source_log.csv)
- [lululemon 中国大陆：扩店、线上渠道与分部利润 / lululemon in China Mainland: Stores, Digital Channels and Segment Profit](../reports/lululemon-china-mainland/) · [中文 PDF](../output/lululemon-china-mainland-report-zh.pdf) · [English PDF](../output/lululemon-china-mainland-report-en.pdf) · [Excel](../output/lululemon-china-mainland-model.xlsx) · [CSV](../reports/lululemon-china-mainland/data/) · [Sources](../reports/lululemon-china-mainland/source_log.csv)
- [Spotify Premium：订阅人数、定价与毛利 / Spotify Premium: subscribers, pricing and gross profit](../reports/spotify-premium-subscription-economics/) · [中文 PDF](../output/spotify-premium-subscription-economics-report-zh.pdf) · [English PDF](../output/spotify-premium-subscription-economics-report-en.pdf) · [Excel](../output/spotify-premium-subscription-economics-model.xlsx) · [CSV](../reports/spotify-premium-subscription-economics/data/) · [Sources](../reports/spotify-premium-subscription-economics/source_log.csv)
- [新加坡住宅分体式空调换新：住户存量、年度需求与节电回报 / Replacing split air conditioners in Singapore homes: installed households, annual demand and bill savings](../reports/singapore-residential-ac-replacement/) · [中文 PDF](../output/singapore-residential-ac-replacement-report-zh.pdf) · [English PDF](../output/singapore-residential-ac-replacement-report-en.pdf) · [Excel](../output/singapore-residential-ac-replacement-model.xlsx) · [CSV](../reports/singapore-residential-ac-replacement/data/) · [Sources](../reports/singapore-residential-ac-replacement/source_log.csv)
- [美国住宅智能电表：哪些存量还需要首次升级？ / U.S. residential smart meters: where first upgrades remain](../reports/us-residential-ami-meter-upgrades/) · [中文 PDF](../output/us-residential-ami-meter-upgrades-report-zh.pdf) · [English PDF](../output/us-residential-ami-meter-upgrades-report-en.pdf) · [Excel](../output/us-residential-ami-meter-upgrades-model.xlsx) · [CSV](../reports/us-residential-ami-meter-upgrades/data/) · [Sources](../reports/us-residential-ami-meter-upgrades/source_log.csv)

## Company business-line studies · 企业业务线研究（2026-12）

- [盛美上海晶圆清洗设备：销量、单台收入与毛利](../reports/acm-shanghai-wafer-cleaning-equipment/README.md) · [English](../reports/acm-shanghai-wafer-cleaning-equipment/README.en.md) · [中文 PDF](../output/acm-shanghai-wafer-cleaning-equipment-report-zh.pdf) · [English PDF](../output/acm-shanghai-wafer-cleaning-equipment-report-en.pdf) · [Excel](../output/acm-shanghai-wafer-cleaning-equipment-model.xlsx) · [CSV](../reports/acm-shanghai-wafer-cleaning-equipment/data/) · [Sources](../reports/acm-shanghai-wafer-cleaning-equipment/source_log.csv)
- [晶晨通信与连接芯片：销量增长后，每颗芯片留下多少毛利](../reports/amlogic-connectivity-chips/README.md) · [English](../reports/amlogic-connectivity-chips/README.en.md) · [中文 PDF](../output/amlogic-connectivity-chips-report-zh.pdf) · [English PDF](../output/amlogic-connectivity-chips-report-en.pdf) · [Excel](../output/amlogic-connectivity-chips-model.xlsx) · [CSV](../reports/amlogic-connectivity-chips/data/) · [Sources](../reports/amlogic-connectivity-chips/source_log.csv)
- [安集科技：晶圆抛光液增量与每吨毛利](../reports/anji-cmp-slurry/README.md) · [English](../reports/anji-cmp-slurry/README.en.md) · [中文 PDF](../output/anji-cmp-slurry-report-zh.pdf) · [English PDF](../output/anji-cmp-slurry-report-en.pdf) · [Excel](../output/anji-cmp-slurry-model.xlsx) · [CSV](../reports/anji-cmp-slurry/data/) · [Sources](../reports/anji-cmp-slurry/source_log.csv)
- [爱齐科技隐形矫正业务：病例增长与每例确认收入](../reports/align-clear-aligner-case-revenue/README.md) · [English](../reports/align-clear-aligner-case-revenue/README.en.md) · [中文 PDF](../output/align-clear-aligner-case-revenue-report-zh.pdf) · [English PDF](../output/align-clear-aligner-case-revenue-report-en.pdf) · [Excel](../output/align-clear-aligner-case-revenue-model.xlsx) · [CSV](../reports/align-clear-aligner-case-revenue/data/) · [Sources](../reports/align-clear-aligner-case-revenue/source_log.csv)

## Company and infrastructure studies · 公司与基础设施研究（2026-12）

- [CSX 铁路多式联运：运量增长能带来多少收入？](../reports/csx-intermodal-volume-and-yield/README.md) · [English](../reports/csx-intermodal-volume-and-yield/README.en.md) · [中文 PDF](../output/csx-intermodal-volume-and-yield-report-zh.pdf) · [English PDF](../output/csx-intermodal-volume-and-yield-report-en.pdf) · [Excel](../output/csx-intermodal-volume-and-yield-model.xlsx) · [CSV](../reports/csx-intermodal-volume-and-yield/data/) · [Sources](../reports/csx-intermodal-volume-and-yield/source_log.csv)
- [Games Workshop 的战锤 IP 授权：收入何时变成现金？](../reports/games-workshop-ip-licensing-cash/README.md) · [English](../reports/games-workshop-ip-licensing-cash/README.en.md) · [中文 PDF](../output/games-workshop-ip-licensing-cash-report-zh.pdf) · [English PDF](../output/games-workshop-ip-licensing-cash-report-en.pdf) · [Excel](../output/games-workshop-ip-licensing-cash-model.xlsx) · [CSV](../reports/games-workshop-ip-licensing-cash/data/) · [Sources](../reports/games-workshop-ip-licensing-cash/source_log.csv)
- [新加坡组屋电梯安全改造：如何筛选可投项目](../reports/singapore-hdb-lift-enhancement/README.md) · [English](../reports/singapore-hdb-lift-enhancement/README.en.md) · [中文 PDF](../output/singapore-hdb-lift-enhancement-report-zh.pdf) · [English PDF](../output/singapore-hdb-lift-enhancement-report-en.pdf) · [Excel](../output/singapore-hdb-lift-enhancement-model.xlsx) · [CSV](../reports/singapore-hdb-lift-enhancement/data/) · [Sources](../reports/singapore-hdb-lift-enhancement/source_log.csv)
- [美国城市公交大巴更新：车龄与采购机会](../reports/us-urban-fixed-route-bus-replacement/README.md) · [English](../reports/us-urban-fixed-route-bus-replacement/README.en.md) · [中文 PDF](../output/us-urban-fixed-route-bus-replacement-report-zh.pdf) · [English PDF](../output/us-urban-fixed-route-bus-replacement-report-en.pdf) · [Excel](../output/us-urban-fixed-route-bus-replacement-model.xlsx) · [CSV](../reports/us-urban-fixed-route-bus-replacement/data/) · [Sources](../reports/us-urban-fixed-route-bus-replacement/source_log.csv)

## Company business-line studies · 企业业务线研究（2026-12）

- [恒玄科技智能蓝牙芯片：单颗收入、成本与毛利](../reports/bestechnic-smart-bluetooth-chips/README.md) · [English](../reports/bestechnic-smart-bluetooth-chips/README.en.md) · [中文 PDF](../output/bestechnic-smart-bluetooth-chips-report-zh.pdf) · [English PDF](../output/bestechnic-smart-bluetooth-chips-report-en.pdf) · [Excel](../output/bestechnic-smart-bluetooth-chips-model.xlsx) · [CSV](../reports/bestechnic-smart-bluetooth-chips/data/) · [Sources](../reports/bestechnic-smart-bluetooth-chips/source_log.csv)
- [寒武纪云端产品线：收入扩张与毛利变化](../reports/cambricon-cloud-product-line/README.md) · [English](../reports/cambricon-cloud-product-line/README.en.md) · [中文 PDF](../output/cambricon-cloud-product-line-report-zh.pdf) · [English PDF](../output/cambricon-cloud-product-line-report-en.pdf) · [Excel](../output/cambricon-cloud-product-line-model.xlsx) · [CSV](../reports/cambricon-cloud-product-line/data/) · [Sources](../reports/cambricon-cloud-product-line/source_log.csv)
- [士兰微碳化硅：从晶圆产能到主驱模块交付](../reports/silan-sic-capacity-and-delivery/README.md) · [English](../reports/silan-sic-capacity-and-delivery/README.en.md) · [中文 PDF](../output/silan-sic-capacity-and-delivery-report-zh.pdf) · [English PDF](../output/silan-sic-capacity-and-delivery-report-en.pdf) · [Excel](../output/silan-sic-capacity-and-delivery-model.xlsx) · [CSV](../reports/silan-sic-capacity-and-delivery/data/) · [Sources](../reports/silan-sic-capacity-and-delivery/source_log.csv)
- [直观医疗 Ion 肺部活检机器人：美国装机增长与医院采购](../reports/intuitive-ion-us-bronchoscopy/README.md) · [English](../reports/intuitive-ion-us-bronchoscopy/README.en.md) · [中文 PDF](../output/intuitive-ion-us-bronchoscopy-report-zh.pdf) · [English PDF](../output/intuitive-ion-us-bronchoscopy-report-en.pdf) · [Excel](../output/intuitive-ion-us-bronchoscopy-model.xlsx) · [CSV](../reports/intuitive-ion-us-bronchoscopy/data/) · [Sources](../reports/intuitive-ion-us-bronchoscopy/source_log.csv)

## Company business-line studies · 企业业务线研究（2026-12）

- [阿斯麦 EUV 设备销售：NXE与EXE的台数、组合和收入确认](../reports/asml-euv-system-sales/README.md) · [English](../reports/asml-euv-system-sales/README.en.md) · [中文 PDF](../output/asml-euv-system-sales-report-zh.pdf) · [English PDF](../output/asml-euv-system-sales-report-en.pdf) · [Excel](../output/asml-euv-system-sales-model.xlsx) · [CSV](../reports/asml-euv-system-sales/data/) · [Sources](../reports/asml-euv-system-sales/source_log.csv)
- [芯原股份：授权交付与量产版税](../reports/verisilicon-ip/README.md) · [English](../reports/verisilicon-ip/README.en.md) · [中文 PDF](../output/verisilicon-ip-report-zh.pdf) · [English PDF](../output/verisilicon-ip-report-en.pdf) · [Excel](../output/verisilicon-ip-model.xlsx) · [CSV](../reports/verisilicon-ip/data/) · [Sources](../reports/verisilicon-ip/source_log.csv)
- [中国新能源车主驱碳化硅模块：从新车登记到年度采购机会](../reports/china-nev-sic-traction-module-opportunity/README.md) · [English](../reports/china-nev-sic-traction-module-opportunity/README.en.md) · [中文 PDF](../output/china-nev-sic-traction-module-opportunity-report-zh.pdf) · [English PDF](../output/china-nev-sic-traction-module-opportunity-report-en.pdf) · [Excel](../output/china-nev-sic-traction-module-opportunity-model.xlsx) · [CSV](../reports/china-nev-sic-traction-module-opportunity/data/) · [Sources](../reports/china-nev-sic-traction-module-opportunity/source_log.csv)
- [AutoZone 美国商用汽配：网点与周销](../reports/autozone-us-commercial-parts/README.md) · [English](../reports/autozone-us-commercial-parts/README.en.md) · [中文 PDF](../output/autozone-us-commercial-parts-report-zh.pdf) · [English PDF](../output/autozone-us-commercial-parts-report-en.pdf) · [Excel](../output/autozone-us-commercial-parts-model.xlsx) · [CSV](../reports/autozone-us-commercial-parts/data/) · [Sources](../reports/autozone-us-commercial-parts/source_log.csv)
- [美国中心血透设备：登记站位与替换需求](../reports/us-incenter-dialysis-equipment-replacement/README.md) · [English](../reports/us-incenter-dialysis-equipment-replacement/README.en.md) · [中文 PDF](../output/us-incenter-dialysis-equipment-replacement-report-zh.pdf) · [English PDF](../output/us-incenter-dialysis-equipment-replacement-report-en.pdf) · [Excel](../output/us-incenter-dialysis-equipment-replacement-model.xlsx) · [CSV](../reports/us-incenter-dialysis-equipment-replacement/data/) · [Sources](../reports/us-incenter-dialysis-equipment-replacement/source_log.csv)
- [美国公用事业级光伏电站的逆变器更换机会](../reports/us-utility-scale-pv-inverter-replacement/README.md) · [English](../reports/us-utility-scale-pv-inverter-replacement/README.en.md) · [中文 PDF](../output/us-utility-scale-pv-inverter-replacement-report-zh.pdf) · [English PDF](../output/us-utility-scale-pv-inverter-replacement-report-en.pdf) · [Excel](../output/us-utility-scale-pv-inverter-replacement-model.xlsx) · [CSV](../reports/us-utility-scale-pv-inverter-replacement/data/) · [Sources](../reports/us-utility-scale-pv-inverter-replacement/source_log.csv)
