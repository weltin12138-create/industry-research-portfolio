# 静态阅读站 / Public reading site

**入口：** [中文](https://weltinresearch.cn/) · [English](https://weltinresearch.cn/en/)

此目录维护展示逻辑，不是报告正文。正文与数据仍以各报告的 Markdown、SVG、CSV 和工作簿为准。网站只读取 `catalog.json` 明确列出且获准公开的专题，不会自动收录其他草稿或扫描用户目录。页面没有第三方分析工具、远程网页字体、CDN 脚本或访客计数；搜索仅在读者的浏览器内进行。分享带查询参数的目录链接时，地址中会包含主动输入的查询词。

## 修改与重建

从仓库根目录运行。需要 Python 3.10+、Pandoc（已验证 3.1.11.1）和 Inkscape（渲染原创文字与线图组成的分享卡片，不将第三方照片纳入分享卡）。正文渲染直接使用 Pandoc 的 GFM 输入，不需要额外 Python 依赖。正文发生变更时应在同一提交重建站点；一般访客不需要安装任何软件。

```sh
python scripts/build_research_site.py
python scripts/research_site/verify.py
```

- 编辑原报告，而不是手改 `docs/**/*.html`。目录中短标题、简介、索引词和截止日期由 `catalog.json` 管理。图、来源名、正式标题、关键词直接来自批准的报告。V13 站点封面使用各报告已批准的 `cover-photo.jpg`，以 `PHOTO-CREDIT.md` 与 `assets/cover-photo-license.json` 为权利元数据；读取时先核对裁切图 SHA-256。图片旁与文末标明作者、许可、原作及裁切说明；原摄影作品适用其原许可，不改变仓库许可。旧 SVG 封面链接不删。首页精选为目录首条；首页数据选读示例明确绑定工业机器人安装量底表及 IFR 出处。
- `docs/` 是 GitHub Pages 的专用发布目录。核验器核对引用编号、章节数、表格数、SVG、下载路径和完整站点清单；任何不属于公开名单的额外文件都会阻止通过检验。撤下项目时同时删除其旧的生成文件并重新验证。已公开 Git 历史、缓存或下载不因撤下而消失。
- 稳定数据入口：`datasets/README.md`、`models/README.md` 和 `templates/research-toolkit.md`。PDF/Excel 取自 `output/` 中官方版本的 raw 下载地址，不再生成一套副本。阅读页不联网也能显示全部文字、表格与本地图表；原始披露与下载链接需要联网。
- 修改域名或仓库名时，一并检查脚本中的 `CANON`、`REPO` 和 `RAW`，以及验证脚本中的目标、站点目录前缀和已生成的 sitemap。站点内相对链接支持 GitHub Pages 项目子路径。

## 本地验收与发布

从仓库根目录执行 `python -m http.server --directory docs 8000` 可本地浏览。可选浏览器测试依赖 Python Playwright 和 Chromium：

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/research_site/check_browser.py
```

指定浏览器可执行文件时设置 `CHROMIUM_BIN`；如需截图，设置 `SITE_SCREENSHOTS` 到测试输出目录。浏览器测试在本机回环地址模拟真实仓库前缀，不需要 GitHub 账户；覆盖 360、768、1440 像素视口、语言切换、无结果反馈、引文定位、图像解码、无 JavaScript 阅读和整页越界。

GitHub Settings → Pages → **Deploy from a branch → main /docs**。发布时提交 `docs/` 及相应源文件，并在真实站点核对两个首页、文章、资源下载和 sitemap。站点的 `docs/robots.txt` 是项目内说明文件；GitHub Pages 项目站无法代替域名根路径管理全站爬虫策略。静态部署本身不保证收录、流量或 Google Scholar 资格。


## Weltin Research 网页交互

- 浏览器原生的分组导航通过 `nav.js` 增强悬停、键盘 Escape、点击及退出行为；关闭 JavaScript 时仍可用原生 details/summary 展开。
- 相册以真实卡片三组副本实现连续双向循环，5秒自动切换；鼠标进入、键盘焦点、隐藏选项卡自动暂停，明确点击播放/暂停可覆盖当前悬停/焦点暂停。箭头、圆点、键盘及触摸控制翻动，中央与两侧可见照片均直接链接到其对应报告。减弱动画偏好默认暂停，关闭 JavaScript 时保留第一张可点击照片及下方全部报告索引。各研究封面分别适用独立许可和裁切记录，首页和页尾提供集中图片权利入口。
- 数据选读读取已公开报告的 CSV，不为网页另外生成结果数据，以市场需求、模型离线基准、作者成本情景分组。每项公开真实口径与情景有明确标记，并有对应研究、CSV及原始公开来源（适用时）。无 JS 时三组全部显示。仅界面表现、布局和交互借鉴用户指定的参考方式，不引用其他网站品牌、文案、图片、代码、跟踪服务。
- 全量验收：`python scripts/research_site/verify.py` 验证报告正文 SHA、图表字节、封面许可及全部中英文阅读页；本地浏览器的 `check_browser.py`、`check_album.py`、`check_frontend.py` 分别验证全文阅读/筛选、相册真实交互、导航与数据选择。三类脚本接受 `CHROMIUM_BIN`，两种截图测试接受 `SITE_SCREENSHOTS`。运行记录仅为本地测试，不代表外部网站已部署状态。


## Editorial layout and background layer

The home hero uses an owner-supplied background artwork subsequently edited with Doubao and AI-assisted image tools; AI-assisted decorative imagery is disclosed generally on the footer-linked image credits pages as a decorative illustration, not a research chart or measured evidence. The separate `data-hero-backdrop` layer selects distinct optimized light/dark artwork with a contrast-preserving responsive full-bleed treatment. No tracking or external font is used. The report photographs retain separate licensing records in the existing credit pages. The cover album uses overlapped adjacent photographs with arrows placed beside the deck, direct report links, a five-second rotation interval and a 950 ms easing transition. Flat report images use CSS-only image zoom and an approximately 680 ms dwell delay before revealing a concise description. Keyboard focus provides the same description; touch/mobile exposes a native expandable description. Reduced-motion visitors receive immediate, non-animated state changes.
 
`python scripts/research_site/check_editorial.py` checks the category-only unboxed report layout, visible summaries and links, keyboard focus, no-JS touch disclosure and narrow screens. All pre-existing website build, link and reading tests remain supported.


## Appearance and background / 外观与背景

- `mark.svg` 是原创新品牌图标：W 与右侧铅笔，深蓝至青绿双色渐变，同时用于页眉、favicon。源文件应保留为可缩放的 SVG。
- 全站支持跟随系统（默认）、浅色、深色。原生选择器可用键盘及触屏操作，选择的主题在同一站点的各语言和页面间保持；硬刷新在首帧前恢复设置。跟随系统会随系统主题改变；关闭 JavaScript 时仍按系统偏好显示。
- 网站只在本地存储明确的主题偏好，不传输、统计或识别访客。报告获批的彩色图表 SVG、照片、PDF 与 Excel 源文件保持不变；深色模式的图表保持白底、避免改动数据颜色或文字。
- `hero-background.webp`（浅色）和 `hero-background-dark.webp`（深色）分别来自网站作者提供的对应图片，经豆包和 AI 图像工具辅助编辑；页脚链接的图片来源页统一说明 AI 辅助编辑装饰素材的视觉示意用途。背景图中的曲线、图表仅装饰，不是研究数据。
- `theme.css` 独立处理浅深主题的背景、字体、表格、菜单、数据选读、相册控件和打印样式；不改报告文章内容或原版式。
- 主题回归：安装 Playwright + Chromium 后运行 `python scripts/research_site/check_theme.py`，可用 `CHROMIUM_BIN` 指定浏览器。校验四种屏宽、所有双语文章、主题持久化、跨标签同步、系统偏好变化、无 JS 及正文对比度。另运行 `check_theme_edges.py`，测试 14 屏宽（包含布局断点及中间桌面宽度）的实际图像背景像素对比度、展开菜单边界，以及完整报告目录中的相册圆点控件。

对于采用正文 [n] 与独立编号资料来源列表的报告，网站生成器仅在 HTML 中增加对应引用链接；已签版 Markdown 与原始报告 PDF 不作改写。未裁切的封面在集中的图片权利信息中明确区分。


## 完整公开作品集：迁移与访问指标

线上作品集保持双语全文、PDF、工作簿和来源开放。当前署名为 **Weltin Shao**，旧 Release 是原发行版本。

- GitHub Pages 保持 `main /docs`；只迁移网站时，不需要重排源仓库。
- 独立域名：执行 `python scripts/prepare_static.py --site-url https://实际域名/ --out build/site`。该目录直接包含首页，且 PDF、Excel 和证据 CSV 自动复制至同一站点，不依赖跨境 raw GitHub 下载。开启 HTTPS 并为子目录启用 index.html。域名生效后核对 canonical、sitemap.xml、/en/、报告下载与移动端。
- 共享阅读量与喜欢次数：发布真实服务后在 `assets/engagement-config.js` 配置同源前缀（例如 `/api/v1`），并只在服务器保管密钥与持久数据库。未配置时数字显示“—”，不计零、不伪造互动。当前服务契约：GET /reports 读取匿名访问者的累计数据；POST /reports/:slug/view 以 event_id（UUIDv4）上报实际阅读；PUT /reports/:slug/like 设置想要的点赞状态。浏览器仅以服务器响应更新数字，支持撤销。

阅读含主动展开并看到简介、停留至悬浮简介完整显示，或进入可见正文；只展示卡片不计；同一浏览器主动关闭后重看、再次访问或刷新正文均可新增阅读。连续看同一份简介/同一页的技术重复上报不会计多次。下载量指在站点点击本篇中文或英文 PDF，不是传输完成；重复真实点击允许重新计数，网络重发按同一 event_id 幂等，直接从GitHub或复制直链下载不计。POST /reports/:slug/download 的 JSON 参数为 language（zh 或 en）及 event_id（UUIDv4），返回值与列表另含 downloads。

### Crawlability and citations

- Public article URLs stay language-specific and reciprocal. Each includes its full title, author, evidence cutoff month and self-canonical URL in selectable plain text; the Copy button needs no external service. The cutoff is *not* a publication date.
- Set a catalog entry’s `updated_on` after a meaningful editorial update. Only explicit values are used for sitemap `lastmod` and Article `dateModified`; never use the build date. New entries without evidence need no invented date.
- Only the eight individually documented standardized CSVs receive Dataset markup. They point to actual input tables and same-origin downloadable files. No license is asserted for third-party source material.
- The public verifier meta belongs to the exact registered homepage only. The existing robots policy is unchanged; no separate training-bot policy is implied.
- For metadata-only releases, `WELTIN_REUSE_VERIFIED_ARTICLES=1 WELTIN_KEEP_EXISTING_SOCIAL=1 python scripts/build_research_site.py` preserves the already-rendered article bodies when their Markdown digests match. Rebuild changed report content with the usual Pandoc path. Run `python scripts/research_site/verify.py` and `python scripts/research_site/check_discovery.py`; add `--compare-base <commit>` to the latter for an exact article-body equivalence check.
- GEO pilot: one existing finding is enriched on five audited reports without altering their source, charts, PDF or workbook. `geo_content.py` binds the wording to resolved section and bibliography anchors; the Luckin link additionally identifies the same issuer transcript at the issuer's alternate domain.
- The semiconductor-financials dataset is discoverable through `/data/semiconductor-companies/` and its English counterpart. It retains the existing DataCatalog entry and the historic `/data/#dataset-semiconductor-companies` identity, unchanged CSV bytes and explicit scoped license. The sample compares same-year CNY group margins, not product profitability.
- After applying this source patch to the actual current release baseline, build with the verified-article and existing-social options above; run `verify.py`, then `check_geo.py --compare-base CURRENT_RELEASE [--browser]`. Set `CHROMIUM_BIN` if the configured local Chromium is not available. Browser tests isolate production traffic; they are not a search-engine indexing check.
- The separate thematic enhancement defines three substantive bilingual studies in `topic_content.py`, with direct report section links derived from the approved article headings, original source links and explicitly separated case data/assumptions. The navigation uses existing research menus and no new styling. It does not change research Markdown, PDFs, workbooks, datasets or production interaction metrics. Apply only after the GEO pilot source patch; build then run `verify.py` and `check_topics.py --compare-base CURRENT_RELEASE [--browser]`.
