# 研究数据入口 · Research datasets

选公司、比较口径，或沿着一行数据回到原始披露。以下 CSV 来自本仓库已发布的研究；不是实时数据库。数据截至 **2026 年 12 月**。资料入库时间不替代指标所属期间。[查看首次整理时的公开底表版本](https://github.com/weltin12138-create/industry-research-portfolio/tree/c14498d75ceaab3599e0518323480cf518fe3674/reports)。

| 数据集 / CSV | 用途 | 包含什么 |
|---|---|---|
| [半导体公司财务 · Semiconductor company financials](semiconductor-companies.csv) | 按公司、财年、报告币种筛选 | 29 家公司的集团收入、营业成本、归母净利润与经营现金流；12 家来自先进封装研究，17 家来自 AI 芯片研究 |
| [AI 芯片商业化 · Commercialization tracker](ai-chip-commercialization.csv) | 比较客户贡献、产品与授权业务，以及利润如何转化为现金 | 寒武纪、壁仞和地平线 105 项观察：69 项直接披露、33 项计算、3 项严格上限或下限；不收录压力情景 |
| [推理实测对照 · Inference benchmark](ai-inference-benchmarks.csv) | 在同一模型和并发条件下比较离线解码吞吐 | 两个平台 × 三种并发量，共 6 个原图近似读数；每行给出上下文、设备数、草稿接受率假设与固定版本的原图 |
| [出口管制时间线 · Export-control records](export-control-timeline.csv) | 区分规则、立法程序和公开表态 | 15 条官方记录，按文件发布或更新时间排序。生效时间、分条实施安排和报告截止时的状态另列 |
| [机器人市场与工厂案例 · Robotics evidence](robotics-evidence.csv) | 将现场结果同市场背景、企业财务对照 | 26 项选录：4 项行业背景，16 项客户或现场证据，6 项 Agility 集团财务数据；试点、合同、累计作业和未来意向分别标识 |
| [核心零部件与成本 · Humanoid components](humanoid-components.csv) | 比较原材料采购、销售成本、实际产销、供应商财务与商业阶段 | 174 项披露、复算和状态记录；集团采购、人形产品成本、执行器分类及其他产品分别保留 |
| [具身模型、数据与软件 · Embodied AI commercial and technical evidence](embodied-ai-software-evidence.csv) | 跟踪模型试验范围、数据采购合同、研发投入、API 费率与软件经营 | 87 项证据；模型规模化试验成功率另列，删除市场/技术底表中重复披露与管理层示例报价 |
| [具身模型试验 · Embodied AI model benchmarks](embodied-ai-model-benchmarks.csv) | 同一模型试验设计下比较两个本体、四档联合训练数据量 | 8 个成功率读数；任务数、试次分母、成功次数、数据小时、原图和表的定位同列 |

**怎么读一行。** 八张表都有 `input_file`（从仓库根目录起的底表路径）、`input_record`（CSV 中从 1 起算的记录号，不计表头）、`source_id`、`source_url` 和 `source_locator`。前两项能找回编表输入，后两项指向公开文件及页码、财务报表或章节。来源编号只在本篇报告或本张底表内有效，不要跨报告按 S01 等编号合并。

### 使用口径 · Reading the fields

- **财务数据：** 每行对应一个 `ticker + fiscal_year_end`。金额的 `unit=billion` 是 **十亿报告币种**：CNY、USD、JPY 不换算，不相加。成本继承各公司报表的 cost of sales / cost of revenue 分类。归母净利润和经营现金流是两个不同指标；集团收入也不是产品销售额。空白代表原比较表未收录，不是零，例如 Broadcom 的归母净利润格。两份报告若增加同一证券、同一财年的记录，生成器会报错，需先核对是否同一主体、重列或不同范围。
- **商业化：** `scope` 区分集团、汽车业务、持续经营业务，`period` 区分全年、半年、前九个月与时点。金额以该行 `unit` 为准；`calculation` 保留计算依据。先看 `relation`：`eq` 为表列值，`<` 或 `>` 为严格界限。例：壁仞对客户 F 的 FY2025 收入 **小于** 103,461,400 元，不是收入恰好等于该值。寒武纪客户复购压力测试留在原报告的情景材料，不混入事实表。
- **推理：** `requests_per_dp_rank` 是每个数据并行副本的请求数；吞吐以**每台解码设备每秒输出的词元数**表示，来自离线测试，不以线上服务达标为条件。原基准每个平台各用 64 台设备解码，预填充设备数不同。75% 是原基准对草稿接受率的设定。不要把读数当作线上延迟承诺、整机柜吞吐或训练性能。
- **政策：** 一行是一份官方记录，不是一条新增禁令。P11–P13 是同一法案的程序记录、点名表决和议定文本；外交表态不是许可范围变更。以 `checked_as_of` 为时点读状态。时间线不含企业对销售影响的财报披露；该披露仍在[原政策证据表](../reports/semiconductor-substitution/data/policy_evidence.csv)。
- **机器人：** 先按 `series` 区分行业、现场、集团。市场安装量不是人形机器人销量；站点累计作业量不能除以供应商跨客户总时数。计量词中保留“超过 / 约 / 最多”，空值表示定性事件没有数量。相同案例只选一种主要证据；意向上限保留其阶段，不计作已部署数量。可回看[完整市场底表](../reports/industrial-humanoid-robots/data/market_evidence.csv)或[公司披露底表](../reports/industrial-humanoid-robots/data/company_evidence.csv)。
- **零部件：** 先按 `entity, period, metric` 和 `series`（采购、产销或财务成本）筛选；人民币元与万元等单位保持原披露，不做隐式换算。宇树原材料采购是公司范围，不是某一款机器人 BOM；人形平均销售成本是产品成本除以产品销量，也不是 BOM。订单、产能、小批交付与销售收入各有口径，汇川技术预计年度规模仍是管理层展望。
- **具身软件：** 先按 `series` 分模型与数据证据、采购、软件财务、研发费用、费率及权利。中标不表示已收款，法定招股书未填的费用留空；API 费率区分截至 2026 年末与已公布的未来费率。前述两项不是用户真实运行费用。机器人模型实验、不同商业场景的成功率不能直接比较。
- **具身模型试验：** 8 行分别为 GE-Act 2.0 的 G1-OP 和 G2-90D 在 300、1,200、5,000、30,000 小时共同训练数据时的同本体作者实验结果。每个点 100 项任务 × 10 次尝试；`successful_trials / total_trials × 100` 是表列成功率。训练数据池、每个本体的独立数据量与全厂良率不是同一个量。


**两种查法。** 在财务表按证券代码筛选 `688256.SH` 看寒武纪集团财务；在商业化表改按 `company=Cambricon`，选 `Net cash from operating activities` 和所需期间，看同一企业的年度与前九个月数据。若要比较芯片性能，另开推理表，按同一个请求数筛两行，不把集团财务并到性能指标中。

仅八张标准化 CSV 中 Weltin Shao 的原创编排和注释按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权；第三方数据和其余文件不在该授权范围内。[适用文件及中英文授权声明 / Covered files and bilingual license notice](standardized-csv-license-v1.txt)。

### Reuse and verify

Start with the CSV that matches your question, then filter by period, entity, units and scope. All amounts in the company table are billions **of the reporting currency**; blank does not mean zero. In the commercial tracker, filter `evidence_type` to separate filings from calculations, and retain the comparison sign when using bounds. Benchmark observations are approximate offline chart readings for one checkpoint. Legislative records are a dated snapshot and the robotics table distinguishes planned sites from actual use. The inputs and original source locator are retained for every row.

From the repository root, run with Python 3.8 or newer (standard library only):

```sh
python datasets/build.py --check
python models/verify_examples.py
```

To regenerate the eight views after reviewing changes to the underlying **published** reports, run `python datasets/build.py` and inspect the Git diff. English/Chinese reports are two versions of one research sample; their numbers are included once. In the embodied AI tables, repeated commercial observations in the two source ledgers are omitted; benchmark results live in the dedicated view. Use company/period/metric and source scope together; the same amount in different series may represent different concepts. Primary documents remain at their publishers' links. For editable scenarios, use the [model guide](../models/README.md); for blank worksheets, use the [research toolkit](../templates/research-toolkit.md).

### 消费电子原始底表 / Consumer electronics report data

新增专题的原始公开证据与情景底表可直接复用。上述标准化 CSV 视图保持原样，未将下列报告的记录另行合并或重复计数。

- 智能手机高端化：[证据底表](../reports/smartphone-premiumization/data/evidence.csv)、[渠道情景](../reports/smartphone-premiumization/data/scenarios.csv)、[编号来源](../reports/smartphone-premiumization/source_log.csv)、[可复算 Excel](../output/smartphone_premiumization_evidence.xlsx)。
- AI PC：[证据底表](../reports/ai-pc-commercialization/data/evidence.csv)、[PC 出货统计](../reports/ai-pc-commercialization/data/pc_shipments.csv)、[推理成本情景](../reports/ai-pc-commercialization/data/inference_tco.csv)、[编号来源](../reports/ai-pc-commercialization/source_log.csv)、[可复算 Excel](../output/ai_pc_commercialization_evidence.xlsx)。

- AI 智能眼镜：[证据底表](../reports/ai-smart-glasses/data/evidence.csv)、[经营情景](../reports/ai-smart-glasses/data/model_scenarios.csv)、[逐月模型](../reports/ai-smart-glasses/data/model_monthly.csv)、[编号来源](../reports/ai-smart-glasses/source_log.csv)、[可复算 Excel](../output/ai_smart_glasses_evidence.xlsx)。
- 折叠屏手机：[证据底表](../reports/foldable-smartphones/data/evidence.csv)、[市场资料](../reports/foldable-smartphones/data/foldable_market.csv)、[良率情景](../reports/foldable-smartphones/data/yield_scenarios.csv)、[库存情景](../reports/foldable-smartphones/data/inventory_scenarios.csv)、[编号来源](../reports/foldable-smartphones/source_log.csv)、[可复算 Excel](../output/foldable_smartphones_evidence.xlsx)。

- 智能家居与AIoT：[证据底表](../reports/smart-home-aiot-commercialization/data/evidence.csv)、[生态指标](../reports/smart-home-aiot-commercialization/data/xiaomi_ecosystem.csv)、[生命周期情景](../reports/smart-home-aiot-commercialization/data/lifecycle_scenarios.csv)、[编号来源](../reports/smart-home-aiot-commercialization/source_log.csv)、[可复算 Excel](../output/smart_home_aiot_commercialization_evidence.xlsx)。
- 扫地机器人：[证据底表](../reports/robot-vacuum-globalization/data/evidence.csv)、[出口订单情景](../reports/robot-vacuum-globalization/data/model_scenarios.csv)、[逐月现金流](../reports/robot-vacuum-globalization/data/model_monthly.csv)、[编号来源](../reports/robot-vacuum-globalization/source_log.csv)、[可复算 Excel](../output/robot_vacuum_globalization_evidence.xlsx)。

- 智能穿戴与健康服务：[evidence.csv](../reports/smart-wearables-health-services/data/evidence.csv)、[scenarios.csv](../reports/smart-wearables-health-services/data/scenarios.csv)、[cohort_monthly.csv](../reports/smart-wearables-health-services/data/cohort_monthly.csv)、[编号来源](../reports/smart-wearables-health-services/source_log.csv)、[可复算 Excel](../output/smart_wearables_health_services_evidence.xlsx)。

- 无线耳机功能与品牌溢价：[evidence.csv](../reports/wireless-earbuds-brand-premium/data/evidence.csv)、[model_scenarios.csv](../reports/wireless-earbuds-brand-premium/data/model_scenarios.csv)、[edifier_financial.csv](../reports/wireless-earbuds-brand-premium/data/edifier_financial.csv)、[编号来源](../reports/wireless-earbuds-brand-premium/source_log.csv)、[可复算 Excel](../output/wireless_earbuds_brand_premium_evidence.xlsx)。

- 游戏主机与掌机：[evidence.csv](../reports/gaming-consoles-platform-economics/data/evidence.csv)、[scenario_summary.csv](../reports/gaming-consoles-platform-economics/data/scenario_summary.csv)、[scenario_monthly.csv](../reports/gaming-consoles-platform-economics/data/scenario_monthly.csv)、[编号来源](../reports/gaming-consoles-platform-economics/source_log.csv)、[可复算 Excel](../output/gaming_consoles_platform_economics_evidence.xlsx)。

- 消费电子精密制造与供应链：[evidence.csv](../reports/consumer-electronics-supply-chain/data/evidence.csv)、[scenario_summary.csv](../reports/consumer-electronics-supply-chain/data/scenario_summary.csv)、[scenario_monthly.csv](../reports/consumer-electronics-supply-chain/data/scenario_monthly.csv)、[编号来源](../reports/consumer-electronics-supply-chain/source_log.csv)、[可复算 Excel](../output/consumer_electronics_supply_chain_evidence.xlsx)。

### 半导体与具身智能专题底表 / Semiconductor and embodied intelligence datasets

- HBM 与先进 DRAM：[Cash_reconciliation.csv](../reports/hbm-advanced-dram/data/Cash_reconciliation.csv)、[Delivery_scenarios.csv](../reports/hbm-advanced-dram/data/Delivery_scenarios.csv)、[Platform_content.csv](../reports/hbm-advanced-dram/data/Platform_content.csv)、[Stack_density.csv](../reports/hbm-advanced-dram/data/Stack_density.csv)、[Wafer_mix.csv](../reports/hbm-advanced-dram/data/Wafer_mix.csv)、[exhibits-en.csv](../reports/hbm-advanced-dram/data/exhibits-en.csv)、[exhibits-zh.csv](../reports/hbm-advanced-dram/data/exhibits-zh.csv)、[编号来源](../reports/hbm-advanced-dram/source_log.csv)、[可复算 Excel](../output/hbm-advanced-dram-model.xlsx)。

- 功率半导体应用经济性：[Buyer-payback.csv](../reports/power-semiconductors/data/Buyer-payback.csv)、[OBC-test.csv](../reports/power-semiconductors/data/OBC-test.csv)、[Project-yield.csv](../reports/power-semiconductors/data/Project-yield.csv)、[Server-PFC.csv](../reports/power-semiconductors/data/Server-PFC.csv)、[Supplier-financials.csv](../reports/power-semiconductors/data/Supplier-financials.csv)、[Voltage.csv](../reports/power-semiconductors/data/Voltage.csv)、[exhibits-en.csv](../reports/power-semiconductors/data/exhibits-en.csv)、[exhibits-zh.csv](../reports/power-semiconductors/data/exhibits-zh.csv)、[编号来源](../reports/power-semiconductors/source_log.csv)、[可复算 Excel](../output/power-semiconductors-model.xlsx)。

- 仓储移动机器人部署价值：[Capacity.csv](../reports/warehouse-mobile-robots/data/Capacity.csv)、[Payback.csv](../reports/warehouse-mobile-robots/data/Payback.csv)、[Sensitivity.csv](../reports/warehouse-mobile-robots/data/Sensitivity.csv)、[exhibits-en.csv](../reports/warehouse-mobile-robots/data/exhibits-en.csv)、[exhibits-zh.csv](../reports/warehouse-mobile-robots/data/exhibits-zh.csv)、[编号来源](../reports/warehouse-mobile-robots/source_log.csv)、[可复算 Excel](../output/warehouse-mobile-robots-model.xlsx)。

- 柔性工业抓取商业化：[Cost.csv](../reports/flexible-industrial-picking/data/Cost.csv)、[Flow.csv](../reports/flexible-industrial-picking/data/Flow.csv)、[Sensitivity.csv](../reports/flexible-industrial-picking/data/Sensitivity.csv)、[exhibits-en.csv](../reports/flexible-industrial-picking/data/exhibits-en.csv)、[exhibits-zh.csv](../reports/flexible-industrial-picking/data/exhibits-zh.csv)、[编号来源](../reports/flexible-industrial-picking/source_log.csv)、[可复算 Excel](../output/flexible-industrial-picking-model.xlsx)。

### 公司研究 / Company Research

各研究使用原始披露货币，跨地区的统计口径及作者情景见各报告。

- **字节跳动B端：企业软件、模型与广告 / ByteDance Enterprise: Software, Models and Advertising**：[数据 CSV](../reports/bytedance-enterprise/data/data.csv) · [编号来源](../reports/bytedance-enterprise/source_log.csv) · [研究正文](../reports/bytedance-enterprise/README.md)。
- **字节跳动C端：内容消费与交易 / ByteDance Consumer: Content and Commerce**：[数据 CSV](../reports/bytedance-consumer/data/data.csv) · [编号来源](../reports/bytedance-consumer/source_log.csv) · [研究正文](../reports/bytedance-consumer/README.md)。
- **华为企业市场：网络、云与迁移 / Huawei Enterprise: Networks, Cloud and Migration**：[数据 CSV](../reports/huawei-enterprise/data/data.csv) · [编号来源](../reports/huawei-enterprise/source_log.csv) · [研究正文](../reports/huawei-enterprise/README.md)。
- **华为终端：国内竞争与新加坡零售 / Huawei Consumer: Mainland Competition and Singapore Retail**：[数据 CSV](../reports/huawei-consumer/data/data.csv) · [编号来源](../reports/huawei-consumer/source_log.csv) · [研究正文](../reports/huawei-consumer/README.md)。
- **新加坡航空：双品牌客运 / Singapore Airlines: Dual-Brand Passenger Economics**：[数据 CSV](../reports/sia/data/data.csv) · [编号来源](../reports/sia/source_log.csv) · [研究正文](../reports/sia/README.md)。
- **昇菘：社区超市覆盖与回收 / Sheng Siong: Neighbourhood Coverage and Store Payback**：[数据 CSV](../reports/shengsiong/data/data.csv) · [编号来源](../reports/shengsiong/source_log.csv) · [研究正文](../reports/shengsiong/README.md)。
- **Shopee：平台收入与履约经济性 / Shopee Across Markets: Platform Revenue and Fulfilment**：[数据 CSV](../reports/shopee/data/data.csv) · [编号来源](../reports/shopee/source_log.csv) · [研究正文](../reports/shopee/README.md)。
- **华住中国：酒店网络与单房收益 / H World China: Hotel Network and Room Revenue**：[数据 CSV](../reports/hworld/data/data.csv) · [编号来源](../reports/hworld/source_log.csv) · [研究正文](../reports/hworld/README.md)。
- **泡泡玛特：角色组合与库存回收 / POP MART: Character Portfolios and Inventory Recovery**：[数据 CSV](../reports/popmart/data/data.csv) · [编号来源](../reports/popmart/source_log.csv) · [研究正文](../reports/popmart/README.md)。
- **多邻国：学习习惯与订阅价值 / Duolingo: Learning Habits and Subscription Value**：[数据 CSV](../reports/duolingo/data/data.csv) · [编号来源](../reports/duolingo/source_log.csv) · [研究正文](../reports/duolingo/README.md)。
- **Grab东南亚配送与出行 / Grab: Southeast Asian Delivery and Mobility**：[数据 CSV](../reports/grab/data/data.csv) · [编号来源](../reports/grab/source_log.csv) · [研究正文](../reports/grab/README.md)。
- **瑞幸咖啡：新加坡本地经营 / Luckin Coffee: Singapore Store Economics**：[数据 CSV](../reports/luckin-singapore/data/data.csv) · [编号来源](../reports/luckin-singapore/source_log.csv) · [研究正文](../reports/luckin-singapore/README.md)。
- **瑞幸咖啡：大陆市场扩店与盈利 / Luckin Coffee: Mainland China Expansion and Profitability**：[数据 CSV](../reports/luckin-mainland/data/data.csv) · [编号来源](../reports/luckin-mainland/source_log.csv) · [研究正文](../reports/luckin-mainland/README.md)。

### 经营与产业专题 / Company and industry studies

- **比亚迪新能源汽车：产销、盈利与海外拓展 / BYD’s New Energy Vehicles: Sales, Profitability and Overseas Expansion**：[data.csv](../reports/byd-new-energy-vehicles/data/data.csv) · [来源 / Sources](../reports/byd-new-energy-vehicles/source_log.csv) · [Excel](../output/byd-new-energy-vehicles-model.xlsx) · [正文 / Report](../reports/byd-new-energy-vehicles/README.md)
- **台积电晶圆代工：先进制程、资本开支与经营表现 / TSMC’s Foundry Business: Advanced Nodes, Capital Spending and Operating Performance**：[exhibits.csv](../reports/tsmc-foundry-economics/data/exhibits.csv) · [来源 / Sources](../reports/tsmc-foundry-economics/source_log.csv) · [Excel](../output/tsmc-foundry-economics-model.xlsx) · [正文 / Report](../reports/tsmc-foundry-economics/README.md)
- **微软云与 AI：收入增长、算力投入与现金回收 / Microsoft Cloud and AI: Revenue Growth, Capacity Investment and Cash Flow**：[data.csv](../reports/microsoft-cloud-ai/data/data.csv) · [来源 / Sources](../reports/microsoft-cloud-ai/source_log.csv) · [Excel](../output/microsoft-cloud-ai-model.xlsx) · [正文 / Report](../reports/microsoft-cloud-ai/README.md)
- **美团本地生活：配送、到店与单位经济性 / Meituan Local Commerce: Delivery, In-Store Services and Unit Economics**：[data.csv](../reports/meituan-local-commerce/data/data.csv) · [来源 / Sources](../reports/meituan-local-commerce/source_log.csv) · [Excel](../output/meituan-local-commerce-model.xlsx) · [正文 / Report](../reports/meituan-local-commerce/README.md)

## 医疗科技 / Medical technology

- **直观医疗达芬奇手术机器人：美国手术需求与设备采购 / Intuitive Surgical’s da Vinci Systems: US Procedure Demand and Equipment Procurement**: [CSV](../reports/intuitive-da-vinci-us/data) · [来源 / Sources](../reports/intuitive-da-vinci-us/data/source_log.csv) · [Excel](../output/intuitive-da-vinci-us-model.xlsx) · [正文 / Report](../reports/intuitive-da-vinci-us/README.md)

## 能源基础设施 / Energy infrastructure

- [新加坡数据中心供电：能效与用电成本](../reports/singapore-data-centre-power/README.md) · [CSV 底表 / Data](../reports/singapore-data-centre-power/data/) · [来源日志 / Source register](../reports/singapore-data-centre-power/source_log.csv)
- [加州电网侧储能：装机增长与项目收益](../reports/california-grid-battery-economics/README.md) · [CSV 底表 / Data](../reports/california-grid-battery-economics/data/) · [来源日志 / Source register](../reports/california-grid-battery-economics/source_log.csv)
- [中国公共快充站：运营模式与盈亏平衡](../reports/china-public-fast-charging-economics/README.md) · [CSV 底表 / Data](../reports/china-public-fast-charging-economics/data/) · [来源日志 / Source register](../reports/china-public-fast-charging-economics/source_log.csv)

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
