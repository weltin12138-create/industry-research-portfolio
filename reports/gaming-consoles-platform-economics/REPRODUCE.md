# Reproduction / 复现说明

A Study of Game Consoles and Handhelds: Hardware Sales, Content Ecosystems and Platform Economics — Guanqi Shao. Data cutoff: 24 December 2026.

Both language editions use the same public sources, CSV evidence, editable SVG charts and scenario inputs. The workbook contains formulas and an explicit comparison against the CSV results. The photo files retain their individual licenses: see [PHOTO-CREDIT.md](PHOTO-CREDIT.md).

从本报告目录运行下列命令。Install Python 3.10+, Pandoc, Noto Sans/Serif CJK SC, DejaVu fonts and the WeasyPrint system libraries. Then, from the report directory:

```sh
python -m pip install -r requirements-render.txt
python scripts/build_charts.py
python scripts/workbook.py
python scripts/render.py --lang zh
python scripts/render.py --lang en
python scripts/verify.py
python scripts/verify.py --en
```

The final [Chinese PDF](output/gaming-consoles-platform-economics-report-zh.pdf), [English PDF](output/gaming-consoles-platform-economics-report-en.pdf), [workbook](output/gaming_consoles_platform_economics_evidence.xlsx) and [source ledger](source_log.csv) are included. Different operating systems may generate different compressed PDF streams or metadata. Check numeric values, figure labels, source links, physical page fit and source consistency.

实际行业公开披露、研究机构估计与作者情景分别标注。请以数据截止日期为准，并保留原始来源引用。封面照片应保留独立作者署名及许可；不得改作无出处素材。
