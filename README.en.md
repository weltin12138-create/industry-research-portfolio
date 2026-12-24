# Industry Research Portfolio

[中文](README.md) | **English**

Independent industry research by Guanqi Shao, based on public disclosures. Data cutoff: 1 December 2026 for advanced packaging materials and AI accelerators; 24 December 2026 for domestic semiconductor substitution and industrial humanoid robots.

## Browse by industry

- [Semiconductors](industries/semiconductors/README.en.md)
- [Embodied intelligence](industries/embodied-intelligence/README.en.md)

## Semiconductors

| Area | Report | PDF | Editable source | Evidence and models |
|---|---|---|---|---|
| Advanced packaging materials | [Commercialization Quality and the Value of Capacity Expansion in Advanced Packaging Materials](reports/advanced-packaging-materials/README.en.md) | [中文 · 19页](output/advanced-packaging-materials-report-zh.pdf) · [English · 21 pp.](output/advanced-packaging-materials-report-en.pdf) | [中文](reports/advanced-packaging-materials/README.md) · [English](reports/advanced-packaging-materials/README.en.md) | [Excel](output/company_comparison.xlsx) · [Source log](reports/advanced-packaging-materials/source_log.csv) |
| AI accelerators | [Commercialization Quality of China's Domestic AI Accelerators](reports/china-ai-chips/README.en.md) | [中文 · 20页](output/china-ai-chips-report-zh.pdf) · [English · 26 pp.](output/china-ai-chips-report-en.pdf) | [中文](reports/china-ai-chips/README.md) · [English](reports/china-ai-chips/README.en.md) | [Excel](output/china_ai_chips_company_comparison.xlsx) · [Source log](reports/china-ai-chips/source_log.csv) |
| Domestic semiconductor substitution | [Domestic Semiconductor Substitution in China: Export Controls, AI Computing Gaps and Industry Strategies](reports/semiconductor-substitution/README.en.md) | [中文 · 14页](output/semiconductor-substitution-report-zh.pdf) · [English · 21 pp.](output/semiconductor-substitution-report-en.pdf) | [中文](reports/semiconductor-substitution/README.md) · [English](reports/semiconductor-substitution/README.en.md) | [Excel](output/semiconductor_substitution_evidence.xlsx) · [Source log](reports/semiconductor-substitution/source_log.csv) |

## Embodied intelligence

| Area | Report | PDF | Editable source | Evidence and models |
|---|---|---|---|---|
| Industrial humanoid robots | [Commercializing Industrial Humanoid Robots: From Factory Trials to Delivery at Scale](reports/industrial-humanoid-robots/README.en.md) | [中文 · 19页](output/industrial-humanoid-robots-report-zh.pdf) · [English · 23 pp.](output/industrial-humanoid-robots-report-en.pdf) | [中文](reports/industrial-humanoid-robots/README.md) · [English](reports/industrial-humanoid-robots/README.en.md) | [Excel](output/industrial_humanoid_robots_evidence.xlsx) · [Source log](reports/industrial-humanoid-robots/source_log.csv) |

## Rebuild

Install Python 3.10+, Pandoc, Noto CJK and DejaVu fonts. Run `python -m pip install -r requirements-render.txt` and `npm run build` (or `python scripts/render_editorial_pdfs.py` and `python scripts/build_workbooks.py`). Markdown contains the authoritative report text; PDF, vector exhibits and CSV/Excel data are bundled for independent verification. Scenario inputs and formulas are illustrative, not disclosed operating results.

See the [Industrial humanoid robots reproduction guide](reports/industrial-humanoid-robots/REPRODUCE.md) for report-specific chart and model reproduction, including the dependency versions used.

The research is for learning and discussion, not investment advice.

Third-party filings, disclosures and other referenced materials remain subject to their original rights and terms of use; this repository grants no additional license to those materials.
