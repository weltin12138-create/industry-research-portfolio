# Industrial humanoid robots: evidence and reproduction

Author: Weltin Shao  
Data cutoff: 24 December 2026

- [English editable report](README.en.md) and [Chinese original](README.md)
- [English PDF](output/industrial-humanoid-report-en.pdf) and [Chinese PDF](output/工业人形机器人研究_中文版.pdf)
- [Numbered public-source log](source_log.csv) and [shared editable evidence/model workbook](output/工业人形机器人_研究底表与情景复算.xlsx)
- `data/`: original public evidence and assumptions. Per-topic evidence IDs and original public URLs remain in the records; the numbered bibliography maps the sources used in the report. Market statistics, customer deployments, and consolidated company disclosures retain their original definitions and scopes. The TCO and supplier-sales scenarios are illustrative.
- `assets/`: a common original factory-cell cover illustration and four editable data charts for each language, with identical numerical and graphical values.
- `scripts/`: chart generation, English chart-label translation, scenario workbook formulas, Markdown-to-PDF rendering, and PDF verification.
- `report.json` and `theme.json`: layout configuration and the shared slate-gold theme.

Requirements: Python 3.10+, Pandoc 3.x, Noto Sans/Serif CJK SC and DejaVu fonts. Install dependencies using `pip install -r requirements-render.txt`. Use Excel or LibreOffice to independently recalculate the workbook.

From this directory, run:

```sh
python scripts/build_charts.py
python scripts/localize_charts.py
python scripts/workbook.py
python scripts/render.py --lang zh
python scripts/verify.py
python scripts/render.py --lang en
python scripts/verify.py --en
```

Yellow workbook cells are editable scenario inputs; green cells are calculated. Compare solutions only when they meet the same task, acceptance criteria, safety requirements and delivery demand. The supplier model concerns equipment sales, not recurring robot-as-a-service fees. Refer to the specified data cutoff and preserve citations to the original sources. The Chinese original and the English report share the same data and workbook.
