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
