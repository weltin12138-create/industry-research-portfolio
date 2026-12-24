# Guanqi Research · Industry Research Portfolio

[中文](README.md) | **English** | [Online research site](https://weltin12138-create.github.io/industry-research-portfolio/en/)

**Independent industry research · Public-source data · Reproducible financial models**

A personal research portfolio by Guanqi Shao. The work examines industry development and commercialization through company disclosures, regulatory filings and other public sources, connecting technical capabilities with customer procurement, cost structures and cash flow.

The portfolio currently contains **four bilingual studies, eight PDFs and four editable Excel workbooks**, with traceable sources, original charts and editable report text. Five standalone CSV datasets contain 181 records.

**Browse by industry:** [Semiconductors](industries/semiconductors/README.en.md) · [Embodied intelligence](industries/embodied-intelligence/README.en.md)

**Research tools:** [Datasets](datasets/README.md) · [Financial models](models/README.md) · [Due-diligence toolkit](templates/research-toolkit.md) · [Versioned downloads](https://github.com/weltin12138-create/industry-research-portfolio/releases)

## Featured research

### 01　Domestic semiconductor substitution in China

**Why might a system that costs 25% less to buy still have higher costs per million qualified output tokens?**

This study follows export controls, supply-chain capabilities and computing gaps into a same-workload comparison of migration effort, effective throughput and delivery conditions. **Illustrative author scenario (not company operating results):** CNY 15.00 per million qualified output tokens for the incumbent system, compared with CNY 20.30 in the domestic candidate’s first year and CNY 17.21 after migration.

![Illustrative scenario: unit inference costs for two systems](reports/semiconductor-substitution/assets/tech-model-cost.en.svg)

[English PDF · 21 pp.](output/semiconductor-substitution-report-en.pdf) · [中文 PDF · 14 页](output/semiconductor-substitution-report-zh.pdf) · [Editable English text](reports/semiconductor-substitution/README.en.md) · [中文正文](reports/semiconductor-substitution/README.md) · [Excel model](output/semiconductor_substitution_evidence.xlsx) · [Numbered sources](reports/semiconductor-substitution/source_log.csv)

### 02　China’s domestic AI accelerators

**When four new large customers contribute nearly 70% of sales, how can investors evaluate repeat procurement and funding needs?**

Cambricon reported that four new major customers collectively made up about 69.6% of 2025 annual sales. The report connects customer mix, acceptance, inventory and collection with operating cash flow, comparing commercialization stages, delivery break-even conditions and equity-return models across Cambricon, Horizon Robotics and Biren. Disclosed facts and illustrative scenarios are kept separate.

![Cambricon 2025 sales by customer group](reports/china-ai-chips/assets/cohort.en.svg)

[English PDF · 26 pp.](output/china-ai-chips-report-en.pdf) · [中文 PDF · 20 页](output/china-ai-chips-report-zh.pdf) · [Editable English text](reports/china-ai-chips/README.en.md) · [中文正文](reports/china-ai-chips/README.md) · [Excel model](output/china_ai_chips_company_comparison.xlsx) · [Numbered sources](reports/china-ai-chips/source_log.csv)

### 03　Advanced packaging materials

**Why can gross margins move in opposite directions for two product lines at the same materials supplier?**

Aisen’s plating solutions and related reagents margin fell from 44.82% to 38.79% between 2024 and 2025, while photoresists and related reagents rose from 22.21% to 35.51%. The study examines product mix, consolidation scope and costs, using Aisen, Darbond and Huahai Chengke to explore customer qualification, capacity expansion and cash conversion.

![Gross margins for two Aisen product categories](reports/advanced-packaging-materials/assets/mix.en.svg)

[English PDF · 21 pp.](output/advanced-packaging-materials-report-en.pdf) · [中文 PDF · 19 页](output/advanced-packaging-materials-report-zh.pdf) · [Editable English text](reports/advanced-packaging-materials/README.en.md) · [中文正文](reports/advanced-packaging-materials/README.md) · [Excel model](output/company_comparison.xlsx) · [Numbered sources](reports/advanced-packaging-materials/source_log.csv)

### 04　Industrial humanoid robots

**If accepted output and annual operating contribution stay unchanged, how does a longer collection period affect funding requirements?**

The report starts from real factory deployments, same-task economics, delivery acceptance and supplier financing. **Illustrative author scenario (not company operating results):** changing payment from one month to three months after acceptance raises the peak month-end funding deficit from CNY 15.9 million to CNY 27.1 million while annual contribution from accepted equipment remains CNY 2.4 million.

![Illustrative scenario: supplier cash position under alternative payment delays](reports/industrial-humanoid-robots/assets/supplier-cash-scenarios.en.svg)

[English PDF · 23 pp.](output/industrial-humanoid-robots-report-en.pdf) · [中文 PDF · 19 页](output/industrial-humanoid-robots-report-zh.pdf) · [Editable English text](reports/industrial-humanoid-robots/README.en.md) · [中文正文](reports/industrial-humanoid-robots/README.md) · [Excel model](output/industrial_humanoid_robots_evidence.xlsx) · [Numbered sources](reports/industrial-humanoid-robots/source_log.csv)

## Reusable research resources

- [Semiconductor company financials](datasets/semiconductor-companies.csv) (29 companies) and [AI chip commercialization](datasets/ai-chip-commercialization.csv) (105 observations)
- [Inference benchmark readings](datasets/ai-inference-benchmarks.csv) (6 approximate chart observations), [export-control records](datasets/export-control-timeline.csv) (15 records) and [robotics evidence](datasets/robotics-evidence.csv) (26 observations)
- [Editable financial models and four worked checks](models/README.md): material qualification economics, card acceptance and equity return, inference unit costs, and factory-task TCO
- [Investment research toolkit](templates/research-toolkit.md): due-diligence checklist, investment memo, source log and company comparison

The datasets are dated, source-linked research snapshots, not live market feeds. Each row retains its evidence locator and definitions. Run `python datasets/build.py --check` and `python models/verify_examples.py` to reproduce dataset outputs and model examples offline.

## Evidence and reproducibility

Each report directory contains its authoritative editable Markdown, numbered public sources, editable charts and CSV evidence. Excel workbooks distinguish disclosed data and documented scenario assumptions, with editable inputs and formulas. Data cutoff: 1 December 2026 for advanced packaging materials and AI accelerators; 24 December 2026 for domestic semiconductor substitution and industrial humanoid robots.

- Install Python 3.10+, Pandoc, Noto CJK and DejaVu fonts. Run `python -m pip install -r requirements-render.txt`.
- Run `npm run build` (or `python scripts/render_editorial_pdfs.py` followed by `python scripts/build_workbooks.py`).
- Report-specific instructions: [Semiconductor substitution](reports/semiconductor-substitution/复现说明.md) · [Industrial humanoid robots](reports/industrial-humanoid-robots/REPRODUCE.md).

Scenario inputs are illustrative, not disclosed operating results or forecasts. The research is for learning and discussion, not investment advice. Third-party filings, disclosures and other referenced materials remain subject to their original rights and terms; this repository grants no additional license to those materials.
