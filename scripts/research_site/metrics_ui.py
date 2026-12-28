"""Server-independent markup. Empty API configuration means no synthetic counts."""
from html import escape

_HEART_D = (
    'M12 20.5C10.6 19.5 2.6 13.9 2.6 8.9'
    'C2.6 5.9 4.8 3.7 7.8 3.7C9.5 3.7 10.9 4.6 12 6.1'
    'C13.1 4.6 14.5 3.7 16.2 3.7C19.2 3.7 21.4 5.9 21.4 8.9'
    'C21.4 13.9 13.4 19.5 12 20.5Z'
)
_HEART_SVG = (
    '<svg class="report-like-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    f'<path d="{_HEART_D}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)


_BURST_SVG = ''.join(
    f'<svg class="burst-heart p{i}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    f'<path d="{_HEART_D}"/>'
    '</svg>'
    for i in range(1, 7)
)


def row(slug, lang):
    zh = lang == 'zh'
    na = '统计服务尚未连接' if zh else 'Statistics not connected'
    views_label = '阅读量：' if zh else 'Reads:'
    views_sep = '' if zh else ' '
    views_aria = '阅读量' if zh else 'Reads'
    like_label = '喜欢' if zh else 'Like'
    like_aria = '喜欢' if zh else 'Likes'
    slug_attr = escape(str(slug), quote=True)
    return (
        f'<span class="report-metrics" data-report-metrics="{slug_attr}">'
        f'<span class="report-views" data-metric-views role="group" title="{na}" aria-label="{views_aria}: {na}">'
        f'<span class="report-views-label">{views_label}</span>{views_sep}<span data-count>—</span>'
        '</span>'
        f'<button class="report-like" type="button" data-metric-like disabled aria-pressed="false" '
        f'title="{na}" aria-label="{like_aria}: {na}">'
        f'<span class="report-like-icon" aria-hidden="true">'
        f'{_HEART_SVG}'
        f'<span class="report-like-burst" aria-hidden="true">{_BURST_SVG}</span>'
        '</span>'
        f'<span class="report-like-label">{like_label}</span> <span data-count>—</span>'
        '</button>'
        '<span class="sr-only" aria-live="polite" data-metric-status></span>'
        '</span>'
    )

