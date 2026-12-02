"""Local website content authoring; never commits, pushes or deploys."""
from pathlib import Path
from datetime import date
import argparse, re, subprocess, sys, shutil, json, hashlib
root=Path(__file__).resolve().parents[1]
sections={'knowledge':'knowledge','research':'research','software':'software','publication':'publications','journal':'journal','taste':'taste','pdf-report':'publications'}
parser=argparse.ArgumentParser(description=__doc__)
sub=parser.add_subparsers(dest='command',required=True)
n=sub.add_parser('new');n.add_argument('kind',choices=sections);n.add_argument('slug');n.add_argument('--title',required=True)
c=sub.add_parser('check');c.add_argument('path')
r=sub.add_parser('ready');r.add_argument('path');r.add_argument('--public-review-complete',action='store_true',required=True)
a=sub.add_parser('attach');a.add_argument('source');a.add_argument('--name',required=True);a.add_argument('--review-note',required=True);a.add_argument('--metadata-rights-reviewed',action='store_true',required=True)
args=parser.parse_args()
def safe_path(value):
 p=(root/value).resolve()
 if not p.is_relative_to(root):parser.error('Path must be inside this website project.')
 return p
if args.command=='new':
 if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',args.slug):parser.error('Use a lowercase hyphenated slug.')
 if '\n' in args.title or '\r' in args.title:parser.error('Title must be one line.')
 section=sections[args.kind];target=root/section/'posts'/args.slug/'index.qmd'
 if target.exists():parser.error('An entry with this slug already exists.')
 text=(root/'templates'/f'{args.kind}.qmd').read_text().replace('"TITLE"',json.dumps(args.title,ensure_ascii=False)).replace('DATE',date.today().isoformat())
 target.parent.mkdir(parents=True);target.write_text(text)
 # Native listings are enabled only when the first real draft is created.
 index=root/section/'index.qmd';s=index.read_text()
 if 'listing:' not in s:
  listing='\nlisting:\n  contents: "posts/**/index.qmd"\n  sort: date desc\n  categories: true\n  fields: [title, description, date, categories]\n'
  end=s.index('\n---',3);index.write_text(s[:end]+listing+s[end:])
 print(target.relative_to(root));print('Draft created. Keep genuinely private material outside this project.')
elif args.command=='attach':
 src=Path(args.source).resolve()
 if src.suffix.lower() not in ['.pdf','.jpg','.jpeg','.png']:parser.error('Only PDF/JPG/PNG public attachments are supported.')
 if not re.fullmatch(r'[a-z0-9][a-z0-9._-]*',args.name) or Path(args.name).suffix.lower()!=src.suffix.lower():parser.error('Use a safe lowercase filename with matching extension.')
 dest=root/'assets'/'downloads'/args.name
 if dest.exists():parser.error('Attachment already exists; choose another versioned filename.')
 if not args.review_note.strip():parser.error('Explain the completed metadata/content/rights review.')
 dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
 manifest=root/'reviewed-assets.json';data=json.loads(manifest.read_text()) if manifest.exists() else {}
 data[str(dest.relative_to(root))]={'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'review_note':args.review_note,'reviewed_on':date.today().isoformat()}
 manifest.write_text(json.dumps(data,indent=2)+'\n');print(dest.relative_to(root));print('Review recorded for these exact bytes; attachment is now eligible for the next local build.')
else:
 path=safe_path(args.path)
 if path.suffix!='.qmd' or not path.is_file() or path.relative_to(root).parts[0] not in set(sections.values()):parser.error('Choose a content QMD file.')
 text=path.read_text()
 if args.command=='ready':
  if not re.search(r'^draft: true$',text,re.M):parser.error('Entry must currently have draft: true.')
  if '"TITLE"' in text:parser.error('Replace the template title.')
  if re.search(r'^status: Validated$',text,re.M):parser.error('Set validated status only after a separate evidence review.')
  subprocess.run([sys.executable,str(root/'scripts/privacy_check.py')],check=True)
  text=re.sub(r'^draft: true$','draft: false',text,flags=re.M)
  text=re.sub(r'^status: Draft$','status: In Progress',text,flags=re.M)
  path.write_text(text)
  index=root/path.relative_to(root).parts[0]/'index.qmd'
  summary=index.read_text()
  for empty in ['No publications listed yet.', 'No software releases listed yet.', 'No public research updates yet.', 'No public research projects listed yet.', 'No public knowledge articles yet.']:
   summary=summary.replace(empty, '')
  index.write_text(summary)
  print('Eligible for next public build; no upload, commit or deployment performed.')
 else:
  print('Draft:',bool(re.search(r'^draft: true$',text,re.M)))
  print('Review prose, claims, references, linked accounts and attachments before release.')
  subprocess.run([sys.executable,str(root/'scripts/privacy_check.py')],check=True)
