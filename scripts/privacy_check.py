"""Scoped, dependency-free publication checks; never prints matched secrets."""
from pathlib import Path
import re, subprocess, json, hashlib
root=Path(__file__).resolve().parents[1]
patterns={
 'local-user-path':r'/(?:Users|home)/[A-Za-z0-9_.-]+/',
 'GitHub-token':r'(?:ghp_|github_pat_)[A-Za-z0-9_]{16,}',
 'private-key':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
 'internal-programme':r'REBUILD[ -]?180',
 'tracking-script':r'googletagmanager\.com|google-analytics\.com|connect\.facebook\.net',
}
manifest=root/'reviewed-assets.json'
reviewed=json.loads(manifest.read_text()) if manifest.exists() else {}
issues=[];count=0
for f in root.rglob('*'):
 if not f.is_file() or '.quarto' in f.parts or '.git' in f.parts or '_preview' in f.relative_to(root).parts:continue
 rel=f.relative_to(root)
 if f.suffix.lower() in ['.pdf','.jpg','.jpeg','.png','.ipynb','.map']:
  key=str(rel)
  if rel.parts[0]=='_site': key=str(Path(*rel.parts[1:]))
  record=reviewed.get(key,{})
  if not key.startswith('assets/') or not record.get('review_note') or record.get('sha256')!=hashlib.sha256(f.read_bytes()).hexdigest():
   issues.append(f'{rel}: binary/notebook/source-map requires explicit metadata/output review')
  continue
 if f.suffix not in ['.qmd','.html','.json','.yml','.yaml','.svg','.bib','.txt','.md']:continue
 text=f.read_text(errors='replace');count+=1
 for label,pattern in patterns.items():
  if re.search(pattern,text,re.I):issues.append(f'{rel}: {label}')
 if rel.parts[0]=='_site' and 'DRAFT_SENTINEL_NEVER_PUBLISH' in text:issues.append(f'{rel}: draft-content')
 if f.suffix=='.html' and re.search(r'<meta[^>]+name=["\']author["\'][^>]+content=["\'](?!Duoglyph["\'])',text,re.I):issues.append(f'{rel}: unexpected page author')
if (root/'.git').exists():
 # Inspect only this site's local repository, never global configuration or parent history.
 r=subprocess.run(['git','-C',str(root),'log','--format=%an <%ae>'],capture_output=True,text=True)
 if r.returncode:issues.append('Git history could not be checked')
 elif any(not row.startswith('Duoglyph <') or not row.endswith('@users.noreply.github.com>') for row in r.stdout.splitlines()):issues.append('Git history: identity requires owner review')
else:print('Git identity/history: not applicable; no repository initialized in site directory.')
if issues:raise SystemExit('\n'.join(issues))
print(f'PASS: {count} text source/output files scanned; no configured privacy patterns found.')
print('Scope limits: not an anonymity guarantee; review new prose, attachments and accounts manually.')
