# Sources and reproducibility

The accepted December 2026 release PDF files and formula workbook are preserved, unmodified, under `../../output/`. Use `data/source_log.csv` to trace disclosures; all nine CSV files are original research inputs or model exports. The inputs to charts appear in `source/charts.json`. Corresponding standalone, language-specific SVG charts appear in `assets/`.

The original bilingual text inputs, structured content, print styles and renderer are in `source/`. Run `python source/make_charts.py`, then `python source/build.py --out generated-pdfs` from this report folder if you wish to reproduce the PDF content locally. Rendering uses Playwright/Chromium, PyMuPDF, fontTools, and a Noto Serif SC variable font (see `NOTO_SERIF_SC_FONT`). The released binaries, not re-renderings that may vary across software versions, are the reference edition; hashes are in [the download manifest](../../output/SHA256SUMS.txt).

[Cover license](PHOTO-CREDIT.md) · [font license](source/assets/serif-heading-font-OFL.txt).
