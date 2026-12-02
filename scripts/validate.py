"""Check local links, expected features, draft/template leakage and source artifacts."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path(__file__).resolve().parents[1] / '_site'
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.urls=[]
    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k in ('href','src') and v: self.urls.append(v)
errors=[]
pages=list(root.rglob('*.html'))
for page in pages:
    parser=Links(); parser.feed(page.read_text())
    for url in parser.urls:
        parts=urlsplit(url)
        if parts.scheme or parts.netloc or not parts.path: continue
        target=(root / unquote(parts.path).lstrip('/')) if parts.path.startswith('/') else page.parent / unquote(parts.path)
        if not target.exists(): errors.append(f'{page.relative_to(root)}: missing {url}')
search=(root/'search.json').read_text()
if 'draft-check' in search or 'DRAFT_SENTINEL' in search: errors.append('Draft indexed')
for name in ['index.html','knowledge/index.html','research/index.html','software/index.html','publications/index.html','journal/index.html','about.html','taste/index.html','search.json']:
    if not (root/name).exists(): errors.append('Missing '+name)
for page in pages:
    if 'DRAFT_SENTINEL_NEVER_PUBLISH' in page.read_text(): errors.append('Draft leaked: '+str(page))
for path in root.rglob('*'):
    if path.is_file() and (path.suffix in ('.qmd','.ipynb','.bib','.py') or 'templates' in path.relative_to(root).parts): errors.append('Source leaked: '+str(path))
home=(root/'index.html').read_text()
for needle in ['quarto-search', 'quarto-dark']:
    if needle not in home: errors.append('Missing HTML feature '+needle)
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages; local links, search and theme hooks and no source/draft leakage.')
