# 行业研究报告作品集

**中文** | [English](README.en.md)

邵观奇的个人行业研究作品集，以公开披露为依据。先进封装材料、AI 加速器报告的数据截止日期为2026年12月1日；半导体国产替代报告的数据截止日期为2026年12月24日。

## 行业分类

- [半导体行业研究](industries/semiconductors/README.md)

## 半导体

| 行业方向 | 报告 | PDF | 可编辑正文 | 证据与复算模型 |
|---|---|---|---|---|---|
| 先进封装材料 | [先进封装材料的商业化质量与扩产价值研究](reports/advanced-packaging-materials/README.md) | [中文 · 19页](output/advanced-packaging-materials-report-zh.pdf) · [English · 21 pp.](output/advanced-packaging-materials-report-en.pdf) | [中文](reports/advanced-packaging-materials/README.md) · [English](reports/advanced-packaging-materials/README.en.md) | [Excel](output/company_comparison.xlsx) · [Source log](reports/advanced-packaging-materials/source_log.csv) |
| AI加速器 | [国产 AI 加速器的商业化质量研究](reports/china-ai-chips/README.md) | [中文 · 20页](output/china-ai-chips-report-zh.pdf) · [English · 26 pp.](output/china-ai-chips-report-en.pdf) | [中文](reports/china-ai-chips/README.md) · [English](reports/china-ai-chips/README.en.md) | [Excel](output/china_ai_chips_company_comparison.xlsx) · [Source log](reports/china-ai-chips/source_log.csv) |
| 半导体国产替代 | [半导体国产替代研究：出口管制、算力差距与产业路径](reports/semiconductor-substitution/README.md) | [中文 · 14页](output/semiconductor-substitution-report-zh.pdf) · [English · 21 pp.](output/semiconductor-substitution-report-en.pdf) | [中文](reports/semiconductor-substitution/README.md) · [English](reports/semiconductor-substitution/README.en.md) | [Excel](output/semiconductor_substitution_evidence.xlsx) · [Source log](reports/semiconductor-substitution/source_log.csv) |

## 离线重建

安装 Python 3.10+、Pandoc、Noto CJK 及 DejaVu 字体。运行 `python -m pip install -r requirements-render.txt`，再执行 `npm run build`（亦可依次执行 `python scripts/render_editorial_pdfs.py`、`python scripts/build_workbooks.py`）。Markdown 为权威可编辑正文，随附 PDF、SVG、CSV/Excel 证据底表及公式。作者情景为可复算假设，并非公司实绩。

研究仅用于学习及交流，不构成投资建议。

引用的第三方财报、公告及其他资料仍适用其原有权利及使用条款；本仓库不另行授予第三方资料的许可。
