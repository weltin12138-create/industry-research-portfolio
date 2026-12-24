# 静态阅读站 / Public reading site

**入口：** [中文](https://weltin12138-create.github.io/industry-research-portfolio/) · [English](https://weltin12138-create.github.io/industry-research-portfolio/en/)

此目录维护展示逻辑，不是报告正文。正文与数据仍以各报告的 Markdown、SVG、CSV 和工作簿为准。网站只读取 `catalog.json` 明确列出且获准公开的六个专题，不会自动收录其他草稿或扫描用户目录。页面没有第三方分析工具、远程网页字体、CDN 脚本或访客计数；搜索仅在读者的浏览器内进行。分享带查询参数的目录链接时，地址中会包含主动输入的查询词。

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
- 相册以真实卡片三组副本实现连续双向循环，5秒自动切换；鼠标进入、键盘焦点、隐藏选项卡自动暂停，明确点击播放/暂停可覆盖当前悬停/焦点暂停。箭头、圆点、键盘及触摸控制翻动，中央与两侧可见照片均直接链接到其对应报告。减弱动画偏好默认暂停，关闭 JavaScript 时保留第一张可点击照片及下方全部报告索引。六张封面分别适用独立许可和裁切记录，首页和页尾提供集中图片权利入口。
- 数据选读读取已公开报告的 CSV，不为网页另外生成结果数据，以市场需求、模型离线基准、作者成本情景分组。每项公开真实口径与情景有明确标记，并有对应研究、CSV及原始公开来源（适用时）。无 JS 时三组全部显示。仅界面表现、布局和交互借鉴用户指定的参考方式，不引用其他网站品牌、文案、图片、代码、跟踪服务。
- 全量验收：`python scripts/research_site/verify.py` 验证报告正文 SHA、图表字节、封面许可及所有16网页；本地浏览器的 `check_browser.py`、`check_album.py`、`check_frontend.py` 分别验证全文阅读/筛选、相册真实交互、导航与数据选择。三类脚本接受 `CHROMIUM_BIN`，两种截图测试接受 `SITE_SCREENSHOTS`。运行记录仅为本地测试，不代表外部网站已部署状态。

