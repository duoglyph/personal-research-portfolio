# Duoglyph — Research & Knowledge

Quarto 科研网站 MVP；不包含真实论文清单、联系方式、软件发布或研究结果。所有示例均明确标记。实现状态见 VALIDATION.md。

## 环境与运行

安装 Quarto 1.11.9（https://quarto.org/docs/get-started/），Python 3.9+。无 Node 或数据库依赖。

```sh
python3 scripts/build.py
python3 scripts/preview.py
```

浏览器访问终端给出的 localhost 地址。注意 `quarto preview` 会展示草稿，不能把该开发预览目录直接部署；发布前必须重新执行构建脚本。`_site/` 是完整静态网站。构建默认不执行 Python 或 Notebook，避免意外读取数据。网页 MathJax 按 Quarto 默认加载，首次数学显示需要网络。

## 个人信息

编辑 `_variables.yml` 的显示名称、研究摘要；编辑 `about.qmd` 添加经批准的教育背景、GitHub、邮箱与 CV。网站标题在 `_quarto.yml`。CV PDF 放 `assets/` 后手动添加链接。没有信息时保留非链接占位项。

## 写文章

复制 `templates/article.qmd` 到适当 `knowledge/<subject>/slug.qmd`。编辑标题、日期、`date-modified`、`categories`、`tags`、`lang`、`status` 等元数据。Quarto 原生分类字段为 **categories**；不使用单数 category。栏目和首页列表自动收集文章；无需重复录入摘要。数学使用 `$...$` / `$$...$$`，公式标签使用 `{#eq-name}`，引用 `@eq-name`。

先保持 `draft: true`。准备公开时手动删除该字段并更改状态；Validated 需要在正文给出验证证据，不根据写作完成自动赋予。使用构建脚本清空旧输出，防止已撤回页面遗留。模板全部位于渲染范围之外。**真正私有草稿必须放在网站仓库之外**；draft 不能保护 Git 历史。公开仓库不应存放私有笔记、Notebook 输出或未发表附件。

短文章可删除不适用的模板章节。内容类型可选 Note / Tutorial / Technical Report / Experiment / Research Article / Review；状态可选 Draft / In Progress / Reviewed / Validated / Archived。自定义元数据由作者维护，正文应明确展示研究状态。

## 新建研究项目与软件

复制 `templates/research.qmd` 到 `research/<slug>/index.qmd`，再向 `research/index.qmd` 添加条目。研究与软件代码放独立仓库。软件条目在 `software/` 创建 QMD 并链接，记录版本、安装、示例、测试、适用范围、限制、changelog、license 和 citation。无真实成果时不创建虚假项目。

## 文献与语言

在 `bibliography/references.bib` 添加真实 BibTeX，用 `@citation-key` 引用。网页和报告共用文献库。论文列表仅放本人核实的真实成果。

文章用 `lang: zh` 或 `lang: en`，导航保持英文。双语版本使用独立 QMD，互相增加相对链接，不要求全站翻译。关联知识、项目和日志使用相对 `.qmd` 链接，Quarto 自动改写 HTML 地址。

## LaTeX / PDF

网页由 MathJax 处理常见 LaTeX 数学语法。PDF 模板位于 `templates/report.qmd`，默认使用 XeLaTeX + article；中文可另选 ctexart。安装完整 TeX Live 或 TinyTeX 与所需中文包/字体后运行：

```sh
quarto render templates/report.qmd --to pdf
```

PDF 是按需构建，不进入网站默认渲染。正式论文可继续使用期刊 `.tex` 工程，网页链接到获准发布的 PDF；不保证任意 TeX 宏包自动转网页。Notebook 可供独立复现实验；只有完成输出审查后才手动接入网站，默认不会执行或复制 Notebook。

## GitHub Pages（尚未部署）

创建并审查专用仓库后，手动推送本项目；不要把其他项目复制进来。在 GitHub Settings → Pages 选择 GitHub Actions。`.github/workflows/pages.yml` **仅手动触发**，默认只构建。Actions 页面运行工作流并明确勾选 deploy 才部署。仓库管理员可配置环境审批。首次发布前在 `_quarto.yml` 的 website 下设置自己的 `site-url`，例如 `https://USERNAME.github.io/REPO/`。

如需以后每次 push 自动部署，由仓库所有者明确启用 push 触发器；当前保持手动以避免未经授权公开。构建产物仅上传 `_site/`，不会上传源码目录。本次未创建远程仓库、提交或部署。

## 日常维护

新增内容 → 运行构建与校验 → 本地预览 → 检查代码输出/附件/元数据/数据许可 → 审查 Git diff 与历史 → 手动发布。只提交允许公开的内容。Git 忽略规则不能撤销曾经提交的秘密。新增图片需提供替代文本；日期与更新时间由作者维护。

暂缓 RSS、自动更新时间、推荐、PDF 自动部署、图谱、在线算法演示和其他 P2 功能。Zenodo 仅在成果成熟且明确授权后配置。


## V2 public identity and privacy

The only default author is **Duoglyph**. About uses the approved Shandong University doctoral-background wording; degree conferral, real name, contact, public GitHub account and domain are not inferred. Existing public pages stay English; `lang: zh` remains supported per article without duplicating every page.

Run `python3 scripts/privacy_check.py` to check both source and rendered output. The normal clean build runs it automatically. It checks common tokens/key headers, local paths, internal programme markers, unexpected HTML authors and tracking domains. New PDF/image/Notebook/source-map files require explicit manual metadata/output review and will fail the conservative check until reviewed. Do not include logs containing machine paths. No global Git settings are changed. If this directory becomes a Git repository, review its local author/history with the check and use Duoglyph plus an authorized GitHub noreply address. No configured GitHub account exists yet.

The tutorials are illustrative educational content, labelled Tutorial / In Progress. Research is a proposal, not a validated contribution. Keep internal planning outside this directory. Default-private content must not enter repository history; draft flags protect neither Git history nor local preview output.


## V2.2 — Taste and minimal taxonomy

Knowledge uses a flat category vocabulary: Mathematics, Statistics, Computer Science, Physics, Engineering, Economics & Business, Humanities. Pick one suitable category if useful; express narrower topics as free tags. Existing folder paths are retained to preserve URLs and do not impose public subcategories. Only categories with actual articles appear in the native listing. Research and Software are organized by actual projects; Publications by actual output type; Journal by descending date when entries exist.

Taste is an independent editorial space sharing the site's navigation, fonts, colors and themes. Allowed categories: Fashion, Music, Cinema, Design, Art, Literature, Life. No fixed structure, posting schedule, social counters or academic assessment status is required. Start with `templates/taste.qmd`, save under `taste/<slug>.qmd`, write freely, and review before removing `draft: true`. Use ordinary Markdown images with alt text; group images with Quarto layout divs when needed. No personal notes have been invented; Taste currently contains only its editorial introduction. No empty category pages or homepage Taste module is created. Add a short homepage selection only when real public notes exist.

For the first actual Taste post, add the standard native listing to `taste/index.qmd` front matter:

```yaml
listing:
  contents:
    - "*.qmd"
    - "!index.qmd"
  sort: date desc
  categories: true
  fields: [title, description, date, categories]
```

Before adding any photograph, review EXIF/GPS, visible faces, reflections, location clues, private relationships and copyright/license. Store originals outside the public repository; export a reviewed public copy. The conservative privacy checker deliberately flags new image/PDF attachments for manual review. Do not globally bypass this gate: after reviewing specific files, add an exact-file hash allowlist only when images are actually needed. No image upload workflow or separate CMS is introduced.


## Local TeX environment

TinyTeX (TeX Live 2026) is installed and XeLaTeX/BibTeX commands are on PATH. The separate `latex-submission-kit` deliverable includes tested native LaTeX and Quarto report starters plus a local source-package command. Neither is automatically published by the website. Chinese ctex compilation is not yet tested.


## Website submission templates

See [PUBLISHING.md](PUBLISHING.md) for creating Knowledge, Research, Software, Publications, Journal, Taste and PDF-report landing pages. The local content CLI creates drafts, records reviewed attachments by hash, and marks explicitly reviewed entries eligible for a local build. It never pushes, uploads or deploys.


Draft preview uses `python3 scripts/preview.py` at http://127.0.0.1:8766 and renders all HTML into ignored `_preview/`, separate from release `_site/`. It shows drafts locally. Never publish `_preview/`. Existing `quarto preview` without an initial render can reuse empty release draft stubs; use the wrapper instead. Run only one preview process.
