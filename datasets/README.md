# 研究数据入口 · Research datasets

选公司、比较口径，或沿着一行数据回到原始披露。以下 CSV 来自本仓库已发布的四份研究；不是实时数据库。先进封装、国产 AI 芯片两篇截至 **2026-12-01**；国产替代和工业人形机器人两篇截至 **2026-12-24**。资料入库时间不替代指标所属期间。[查看首次整理时的公开底表版本](https://github.com/weltin12138-create/industry-research-portfolio/tree/c14498d75ceaab3599e0518323480cf518fe3674/reports)。

| 数据集 / CSV | 用途 | 包含什么 |
|---|---|---|
| [半导体公司财务 · Semiconductor company financials](semiconductor-companies.csv) | 按公司、财年、报告币种筛选 | 29 家公司的集团收入、营业成本、归母净利润与经营现金流；12 家来自先进封装研究，17 家来自 AI 芯片研究 |
| [AI 芯片商业化 · Commercialization tracker](ai-chip-commercialization.csv) | 比较客户贡献、产品与授权业务，以及利润如何转化为现金 | 寒武纪、壁仞和地平线 105 项观察：69 项直接披露、33 项计算、3 项严格上限或下限；不收录压力情景 |
| [推理实测对照 · Inference benchmark](ai-inference-benchmarks.csv) | 在同一模型和并发条件下比较离线解码吞吐 | 两个平台 × 三种并发量，共 6 个原图近似读数；每行给出上下文、设备数、草稿接受率假设与固定版本的原图 |
| [出口管制时间线 · Export-control records](export-control-timeline.csv) | 区分规则、立法程序和公开表态 | 15 条官方记录，按文件发布或更新时间排序。生效时间、分条实施安排和报告截止时的状态另列 |
| [机器人市场与工厂案例 · Robotics evidence](robotics-evidence.csv) | 将现场结果同市场背景、企业财务对照 | 26 项选录：4 项行业背景，16 项客户或现场证据，6 项 Agility 集团财务数据；试点、合同、累计作业和未来意向分别标识 |

**怎么读一行。** 五张表都有 `input_file`（从仓库根目录起的底表路径）、`input_record`（CSV 中从 1 起算的记录号，不计表头）、`source_id`、`source_url` 和 `source_locator`。前两项能找回编表输入，后两项指向公开文件及页码、财务报表或章节。来源编号只在本篇报告或本张底表内有效，不要跨报告按 S01 等编号合并。

### 使用口径 · Reading the fields

- **财务数据：** 每行对应一个 `ticker + fiscal_year_end`。金额的 `unit=billion` 是 **十亿报告币种**：CNY、USD、JPY 不换算，不相加。成本继承各公司报表的 cost of sales / cost of revenue 分类。归母净利润和经营现金流是两个不同指标；集团收入也不是产品销售额。空白代表原比较表未收录，不是零，例如 Broadcom 的归母净利润格。两份报告若增加同一证券、同一财年的记录，生成器会报错，需先核对是否同一主体、重列或不同范围。
- **商业化：** `scope` 区分集团、汽车业务、持续经营业务，`period` 区分全年、半年、前九个月与时点。金额以该行 `unit` 为准；`calculation` 保留计算依据。先看 `relation`：`eq` 为表列值，`<` 或 `>` 为严格界限。例：壁仞对客户 F 的 FY2025 收入 **小于** 103,461,400 元，不是收入恰好等于该值。寒武纪客户复购压力测试留在原报告的情景材料，不混入事实表。
- **推理：** `requests_per_dp_rank` 是每个数据并行副本的请求数；吞吐以**每台解码设备每秒输出的词元数**表示，来自离线测试，不以线上服务达标为条件。原基准每个平台各用 64 台设备解码，预填充设备数不同。75% 是原基准对草稿接受率的设定。不要把读数当作线上延迟承诺、整机柜吞吐或训练性能。
- **政策：** 一行是一份官方记录，不是一条新增禁令。P11–P13 是同一法案的程序记录、点名表决和议定文本；外交表态不是许可范围变更。以 `checked_as_of` 为时点读状态。时间线不含企业对销售影响的财报披露；该披露仍在[原政策证据表](../reports/semiconductor-substitution/data/policy_evidence.csv)。
- **机器人：** 先按 `series` 区分行业、现场、集团。市场安装量不是人形机器人销量；站点累计作业量不能除以供应商跨客户总时数。计量词中保留“超过 / 约 / 最多”，空值表示定性事件没有数量。相同案例只选一种主要证据；意向上限保留其阶段，不计作已部署数量。可回看[完整市场底表](../reports/industrial-humanoid-robots/data/market_evidence.csv)或[公司披露底表](../reports/industrial-humanoid-robots/data/company_evidence.csv)。

**两种查法。** 在财务表按证券代码筛选 `688256.SH` 看寒武纪集团财务；在商业化表改按 `company=Cambricon`，选 `Net cash from operating activities` 和所需期间，看同一企业的年度与前九个月数据。若要比较芯片性能，另开推理表，按同一个请求数筛两行，不把集团财务并到性能指标中。

### Reuse and verify

Start with the CSV that matches your question, then filter by period, entity, units and scope. All amounts in the company table are billions **of the reporting currency**; blank does not mean zero. In the commercial tracker, filter `evidence_type` to separate filings from calculations, and retain the comparison sign when using bounds. Benchmark observations are approximate offline chart readings for one checkpoint. Legislative records are a dated snapshot and the robotics table distinguishes planned sites from actual use. The inputs and original source locator are retained for every row.

From the repository root, run with Python 3.8 or newer (standard library only):

```sh
python datasets/build.py --check
python models/verify_examples.py
```

To regenerate the five views after reviewing changes to the underlying **published** reports, run `python datasets/build.py` and inspect the Git diff. English/Chinese reports are two versions of one research sample; their numbers are included once. Primary documents remain at their publishers' links. For editable scenarios, use the [model guide](../models/README.md); for blank worksheets, use the [research toolkit](../templates/research-toolkit.md).
