"""Server-independent markup. Empty API configuration means no synthetic counts."""
import hashlib
import re
from html import escape

_HEART_D = (
    'M12 20.3'
    'C10.8 19.35 3.4 14.65 3.4 9.2'
    'C3.4 6.1 5.85 3.9 8.55 3.9'
    'C10.2 3.9 11.45 4.85 12 6.2'
    'C12.55 4.85 13.8 3.9 15.45 3.9'
    'C18.15 3.9 20.6 6.1 20.6 9.2'
    'C20.6 14.65 13.2 19.35 12 20.3Z'
)


def _heart_ids(slug, lang):
    raw = str(slug)
    safe = re.sub(r'[^a-zA-Z0-9_-]+', '-', raw).strip('-').lower()[:40] or 'item'
    digest = hashlib.sha256(f'{lang}:{raw}'.encode('utf-8')).hexdigest()[:8]
    return f'wr-heart-fill-{safe}-{digest}', f'wr-heart-sheen-{safe}-{digest}'


def _heart_svg(fill_id, sheen_id):
    return (
        '<svg class="report-like-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<defs>'
        f'<linearGradient id="{fill_id}" x1="20%" y1="8%" x2="82%" y2="96%">'
        '<stop offset="0%" class="wr-heart-stop-hi" stop-color="#f25f7c"/>'
        '<stop offset="44%" class="wr-heart-stop-mid" stop-color="#cf2447"/>'
        '<stop offset="100%" class="wr-heart-stop-lo" stop-color="#8c1430"/>'
        '</linearGradient>'
        f'<radialGradient id="{sheen_id}" cx="34%" cy="30%" r="46%">'
        '<stop offset="0%" stop-color="#ffffff" stop-opacity="0.62"/>'
        '<stop offset="55%" stop-color="#ffd9e1" stop-opacity="0.16"/>'
        '<stop offset="100%" stop-color="#ffd9e1" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
        f'<path class="heart-fill" d="{_HEART_D}" fill="url(#{fill_id})"/>'
        f'<path class="heart-sheen" d="{_HEART_D}" fill="url(#{sheen_id})"/>'
        '<path class="heart-spec" d="M5.8 8.5C5.85 6.85 6.95 5.95 8.3 5.85" '
        'fill="none" stroke="#ffffff" stroke-width="1.25" stroke-linecap="round"/>'
        f'<path class="heart-outline" d="{_HEART_D}" '
        'fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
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
    new_label = '新上线' if zh else 'New'
    like_label = '喜欢' if zh else 'Like'
    like_aria = '喜欢' if zh else 'Likes'
    fill_id, sheen_id = _heart_ids(slug, 'zh' if zh else 'en')
    heart = _heart_svg(fill_id, sheen_id)
    slug_attr = escape(str(slug), quote=True)
    return (
        f'<span class="report-metrics" data-report-metrics="{slug_attr}">'
        f'<span class="report-views" data-metric-views title="{na}" aria-label="{views_aria}: {na}">'
        f'<span class="report-views-label">{views_label}</span>{views_sep}<span data-count>—</span><span class="report-views-empty" hidden>{new_label}</span>'
        '</span>'
        f'<button class="report-like" type="button" data-metric-like disabled aria-pressed="false" '
        f'title="{na}" aria-label="{like_aria}: {na}">'
        f'<span class="report-like-icon" aria-hidden="true">'
        f'{heart}'
        f'<span class="report-like-burst" aria-hidden="true">{_BURST_SVG}</span>'
        '</span>'
        f'<span class="report-like-label">{like_label}</span> <span data-count>—</span>'
        '</button>'
        '<span class="sr-only" aria-live="polite" data-metric-status></span>'
        '</span>'
    )

