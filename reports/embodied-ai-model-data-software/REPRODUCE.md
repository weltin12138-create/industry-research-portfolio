# Reproduce this bilingual report

**Commercializing Embodied AI Models, Training Data, and Software Platforms** — Weltin Shao. Research data cutoff: 24 December 2026.

The two editable Markdown reports share the same source ledger, CSV evidence, model assumptions, and formula-based workbook. Public disclosures, author experiments, and author-designed scenarios are distinguished in the reports. The original research data and Chinese PDF were kept unchanged when the English edition was added. The cover photograph is retained under its own license; see [PHOTO-CREDIT.md](PHOTO-CREDIT.md) for the original author, publication URL, exact crop and license.

Install Python 3.10+, Pandoc, Noto Sans/Serif CJK SC, DejaVu fonts, and the system libraries required by WeasyPrint. From this report directory:

```sh
python -m pip install -r requirements-render.txt
python scripts/build_charts.py
python scripts/localize_charts.py
python scripts/workbook.py
python scripts/render.py --lang zh
python scripts/render.py --lang en
python scripts/verify.py --en
```

The Chinese and English PDFs are available in [output/具身智能模型与数据软件研究_中文版.pdf](output/具身智能模型与数据软件研究_中文版.pdf) and [output/embodied-ai-software-report-en.pdf](output/embodied-ai-software-report-en.pdf). Use the numbered [source ledger](source_log.csv) and [editable workbook](output/具身智能模型与数据软件_研究底表与情景复算.xlsx) to verify figures. Different systems may create different PDF metadata or compressed font streams; numerical results, layouts and citations must be checked. Retain the original photograph's independent license.

Research materials are provided for learning and discussion, and are not investment advice.
