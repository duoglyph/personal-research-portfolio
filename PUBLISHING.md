# Website content submission

These are **local website authoring commands**, distinct from journal submission. Run them from the website project folder. No command here commits, pushes or deploys. A page marked ready will enter the next generated public site, so review first.

## 1. Create a draft

```sh
python3 scripts/content.py new knowledge conditional-probability-notes --title "Conditional probability notes"
python3 scripts/content.py new research project-name --title "Project title"
python3 scripts/content.py new software tool-name --title "Tool title"
python3 scripts/content.py new publication report-title --title "Authorized publication title"
python3 scripts/content.py new journal research-note --title "Research note"
python3 scripts/content.py new taste note-title --title "Note title"
python3 scripts/content.py new pdf-report technical-report --title "Technical report"
```

Choose the command appropriate to your content, not all commands. Output is `<section>/posts/<slug>/index.qmd`. Existing files are never overwritten. Index listings are enabled automatically the first time an entry is created; title/date/category summaries come from the article itself. Knowledge uses its existing recursive listing. New entries start `draft: true`; genuinely private material belongs outside this repository.

## 2. Write and preview

Edit title, description, content, date and language (`en` or `zh`). Use a single category when useful and free tags for detail. Knowledge categories: Mathematics, Statistics, Computer Science, Physics, Engineering, Economics & Business, Humanities. Taste categories: Fashion, Music, Cinema, Design, Art, Literature, Life. Taste does not require research headings or an academic status.

```sh
python3 scripts/preview.py
```

Preview shows drafts. It is local development output, not a release artifact. Stop preview with Ctrl+C before clean-building to avoid output conflicts. Mathematics uses `$...$` / `$$...$$`, equation references use `{#eq-name}` and `@eq-name`, and bibliography keys use `@key`. Root BibTeX is inherited. Keep links relative; from a post directory the project root is three parent levels away.

Research proposals should say Planned; implementations, preliminary results and independent validation must each have specific evidence. Article completion is not scientific validation. Publication entries require authorized records only. Templates are authoring prompts; remove unused prompts before release.

## 3. PDF reports and images

Build a report using the separate tested LaTeX submission kit, or copy the website report template to an independent local folder with its bibliography. Do not compile private reports inside the future public repository. Review the finished PDF before attaching it.

After reviewing **all** metadata, visible content and rights:

```sh
python3 scripts/content.py attach /absolute/path/reviewed-report.pdf --name technical-report-v1.pdf --metadata-rights-reviewed --review-note "Author/title metadata and document content reviewed; public-release rights confirmed."
```

This copies the reviewed file into `assets/downloads/` and records its SHA-256 in `reviewed-assets.json`. The review flag is your explicit attestation, not an automatic EXIF or copyright check. New image files need GPS/EXIF, backgrounds, faces, reflections, location clues and license review. Never attach a private source just because its filename is safe. Attachments are copied into site output even before an article links them: attach only public-approved files.

For a post at `publications/posts/technical-report/index.qmd`:

```markdown
[Download PDF](../../../assets/downloads/technical-report-v1.pdf)
```

Hash review applies only to those exact bytes; edits require re-review and a new versioned attachment. PDFs are not embedded in the search index; their landing-page summary is searchable. Remove sensitive originals outside the repository as appropriate; this tool never changes them. Do not commit unwanted attachment history.

## 4. Review and mark ready

```sh
python3 scripts/content.py check knowledge/posts/conditional-probability-notes/index.qmd
python3 scripts/content.py ready knowledge/posts/conditional-probability-notes/index.qmd --public-review-complete
python3 scripts/build.py
```

`check` runs scoped privacy checks and reports draft status; it does not judge research truth or publication rights. `ready` requires explicit review, changes draft to false and Draft to In Progress, then the next clean build includes the page. Taste has no academic status. It never assigns Validated. For a planned research project, retain the visible Planned label and use `status: Planned` in metadata. A successful build confirms files/links, not scientific correctness. Stop any preview process before clean build; inspect `_site/` after building. To withdraw an article, set `draft: true` and clean-build again; remove any separately published attachments too. Remote copies require a later authorized redeployment.

## 5. Remote release is separate

Review source diff, metadata, output and Git identity/history. Only after explicit owner authorization, push to the intended public repository and invoke the configured manual Pages workflow. No public GitHub account or domain has been supplied. Local readiness is not authorization for a remote push, deployment or journal submission.


Draft preview uses `python3 scripts/preview.py` at http://127.0.0.1:8766 and renders all HTML into ignored `_preview/`, separate from release `_site/`. It shows drafts locally. Never publish `_preview/`. Existing `quarto preview` without an initial render can reuse empty release draft stubs; use the wrapper instead. Run only one preview process.
