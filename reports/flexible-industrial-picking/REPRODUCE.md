# Reproduction / 复现

本报告所用数据、正文及模型均留存在该目录。正式签版 PDF 和可编辑 Excel 工作簿位于 [output](output/)；验证摘要见 [verification.json](verification.json)。来源请见 [source_log.csv](source_log.csv) 及 [封面图片授权](PHOTO-CREDIT.md)。

Source configuration: [report.json](report.json), with numbered sources and chart/model ledgers. Rebuild a **separate working copy** from the repository root:

```sh
python -m pip install weasyprint==68.1 Pillow==13.0.0 openpyxl==3.1.5
python scripts/build_research_batch_20261224.py reports/flexible-industrial-picking/report.json
```

Reference environment: Python 3.11+, Noto Sans/Serif CJK SC, DejaVu Sans/Serif, and compatible system text-shaping libraries for WeasyPrint. Recalculate generated Excel in Excel or LibreOffice to populate cached formula values. Platform fonts and document identifiers may affect render bytes. Use the signed PDFs and workbook for exact comparison. The separate research-site builder reads the published Markdown and does not overwrite the signed edition.
