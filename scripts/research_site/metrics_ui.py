"""Server-independent markup. Empty API configuration means no synthetic counts."""
from html import escape
def row(slug,lang):
    zh=lang=='zh'; na='统计服务尚未连接' if zh else 'Statistics not connected'
    eye='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="2.8"/></svg>'
    down='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>'
    heart='<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.65" fill="none" aria-hidden="true"><path stroke-linejoin="round" d="M12 20.4 3.9 12.8C-.3 8.6 2.8 3.1 7.3 3.6c2 .1 3.7 1.3 4.7 3 1-1.7 2.7-2.9 4.7-3 4.5-.5 7.6 5 3.4 9.2Z"/></svg>'
    return f'<span class="report-metrics" hidden data-report-metrics="{escape(slug)}"><span class="report-views" data-metric-views title="{na}" aria-label="{("阅读量" if zh else "Reads")}: {na}">{eye}<span data-count>—</span></span><span class="report-downloads" data-metric-downloads title="{na}" aria-label="{("PDF 下载点击" if zh else "PDF download clicks")}: {na}">{down}<span data-count>—</span></span><button class="report-like" type="button" data-metric-like disabled aria-pressed="false" title="{na}" aria-label="{("喜欢" if zh else "Likes")}: {na}">{heart}<span data-count>—</span></button><span class="sr-only" aria-live="polite" data-metric-status></span></span>'

