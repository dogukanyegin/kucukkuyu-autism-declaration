"""Publish only a manually reviewed export. Never place private CSV in the repo."""
import csv,json,sys,os,tempfile
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit('Usage: python tools/publish_signatories.py PATH_TO_REVIEWED_CSV_OUTSIDE_REPO')
root=Path(__file__).resolve().parents[1]; source=Path(sys.argv[1]).resolve()
if source.is_relative_to(root): raise SystemExit('Private input must be outside repository.')
required={'name','country','affiliation','verified','endorsement','public_consent','approved','withdrawn'}
public=[]; seen=set()
with source.open(encoding='utf-8-sig',newline='') as f:
    r=csv.DictReader(f)
    if not required.issubset(r.fieldnames or []): raise SystemExit('Missing columns: '+str(required-set(r.fieldnames or [])))
    for row in r:
        if any(row[k].strip().lower()!='yes' for k in ('verified','endorsement','public_consent','approved')) or row['withdrawn'].strip().lower()!='no': continue
        item={k:row[k].strip() for k in ('name','country','affiliation')}
        if not item['name'] or not item['country'] or any(len(v)>160 or any(ord(c)<32 for c in v) or '@' in v for v in item.values()): raise SystemExit('Invalid public field; review CSV.')
        key=tuple(v.casefold() for v in item.values())
        if key not in seen: public.append(item); seen.add(key)
public.sort(key=lambda x:(x['name'].casefold(),x['country'].casefold()))
output=root/'assets/signatories.js'
with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=output.parent,delete=False) as tmp:
    tmp.write('// Approved public fields only.\nwindow.KAD_SIGNATORIES = '+json.dumps(public,ensure_ascii=True,indent=2)+';\n'); name=tmp.name
os.replace(name,output)
print(f'Published {len(public)} reviewed public entries to local file. Review before committing.')
