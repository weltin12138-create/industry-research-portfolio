# Reproduce this report

Install Python 3.12+, Pillow, xlsxwriter, playwright and PyMuPDF; keep Chrome/Chromium available (or set CHROME_EXECUTABLE), then run python build_report.py from this folder. On Windows the canonical renders use Microsoft YaHei/SimSun, Georgia and Arial. HTML, Markdown, CSV, both PDFs and the Excel workbook are generated from report.json and build_report.py. In Excel, changing the input assumptions recalculates the scenarios. Published PDF and XLSX checksums describe these exact files; rendering and software versions can change binary output.
