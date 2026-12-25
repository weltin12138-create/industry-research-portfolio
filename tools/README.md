# Rebuild the company research reports

The editable report JSON includes both languages, all figures and the cropped source photo. The approved PDF and spreadsheet are retained as supplied, with SHA-256 checksums in the publication manifest.

- Run `python -m pip install weasyprint pillow xlsxwriter openpyxl` in a virtual environment. PDF rendering also needs Pango and Noto Sans/Serif CJK SC, Liberation Sans/Serif fonts.
- From the repository root, `python tools/render_company_report.py reports/<slug>/report.json` rebuilds the two PDFs.
- `python reports/<slug>/build_model.py` rebuilds the workbook; see its data directory, source log and model source. Excel formula outputs recalculate with edited inputs.

Each cover photograph has its own license; see the respective PHOTO-CREDIT.md and assets/cover-photo-license.json. Do not apply the repository's text/software license to the photographs. Report scenarios are illustrative, not investment recommendations.
