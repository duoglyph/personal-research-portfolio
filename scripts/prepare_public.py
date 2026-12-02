"""Export website source without drafts, local outputs or build logs. Never uploads."""
from pathlib import Path
import argparse, re, shutil, subprocess, sys
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);args=p.parse_args()
dest=Path(args.output).resolve()
if dest.exists() or dest.is_relative_to(root):p.error('Choose a new empty path outside the website project.')
subprocess.run([sys.executable,str(root/'scripts/privacy_check.py')],check=True)
roots={'_quarto.yml','_quarto-preview.yml','_variables.yml','.gitignore','README.md','PUBLISHING.md','CONTRIBUTING.md','ARCHITECTURE.md','reviewed-assets.json'}
dirs={'knowledge','research','software','publications','journal','taste','templates','bibliography','assets','scripts','.github'}
selected=[];drafts=[]
for f in root.rglob('*'):
 if not f.is_file() or f.is_symlink():continue
 rel=f.relative_to(root)
 if rel.parts[0] not in dirs and str(rel) not in roots and str(rel) not in ['index.qmd','about.qmd']:continue
 if any(part.startswith('.') and part!='.github' for part in rel.parts[:-1]) or f.name=='.DS_Store' or '__pycache__' in rel.parts:continue
 if f.suffix in ['.pyc','.log','.aux','.out','.blg']:continue
 if f.suffix=='.qmd' and rel.parts[0]!='templates':
  text=f.read_text();meta=text.split('---',2)[1] if text.startswith('---') else ''
  if re.search(r'^draft:\s*true\s*$',meta,re.M):drafts.append(str(rel));continue
 selected.append((f,rel))
dest.mkdir(parents=True)
for f,rel in selected:
 target=dest/rel;target.parent.mkdir(parents=True,exist_ok=True)
 if str(rel)=='_quarto-preview.yml':
  target.write_text('project:\n  output-dir: _preview\nwebsite:\n  draft-mode: visible\n')
 else:shutil.copyfile(f,target)
print(f'Exported {len(selected)} source files; excluded {len(drafts)} draft pages. No upload or Git operation performed.')
print('Review the exported directory and build it independently before remote submission.')
