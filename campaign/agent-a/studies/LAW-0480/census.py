"""Summarize human coding, validate historical hashes and optional full corpus.
python census.py --refresh /path/to/studies # underlying Markdown, all 100 directories
python census.py                         # offline replay from the metadata
"""
import csv,hashlib,re,sys
from pathlib import Path
tags='GNPDCOQFTR'
labels=dict(G="inferred geometry",N="nonlinear response",P="extra fields",D="dimension selection",C="calibration variation",O="noncausal games",Q="electric assignments",F="amplitude field",T="internal tick",R="relational length")
queries=[r'\bSorkin\b|Kauten|higher.order interference|three.path interference|third.order interference|spectator.path|triple.slit|Born.s rule|Born rule|shutter',
         r'Pauli exclusion|exclusion principle|parastatistic|quon statistics|violat.{0,30}Pauli|spin.statistics']
sha=lambda b:hashlib.sha256(b).hexdigest()
if len(sys.argv)>1:
    assert sys.argv[1]=='--refresh'
    root=Path(sys.argv[2])
    with open('corpus.tsv','w') as f:
        f.write("law\tfile\tsha256\tinterference_hits\tstatistics_hits\n")
        for i in range(380,480):
            for path in sorted((root/f'LAW-{i:04}').rglob('*.md')):
                b=path.read_bytes()
                hits=[','.join(str(j) for j,s in enumerate(b.decode().splitlines(),1)
                       if re.search(rx,s,re.I)) or '-' for rx in queries]
                print(f'{i:04}',path.relative_to(root),sha(b),*hits,sep='\t',file=f)
with open('corpus.tsv') as f: rec=list(csv.DictReader(f,delimiter='\t'))
assert len(rec)==len({x['file'] for x in rec})==810
assert all(re.fullmatch('[a-f0-9]{64}',x['sha256']) for x in rec)
rows=[]
for j,line in enumerate(Path("coding.txt").read_text().splitlines(),380):
    code,result=line.split(' | ')
    i,flags=code.split()
    assert int(i)==j and (flags=='-' or set(flags)<=set(tags)) and result.strip()
    md=[x for x in rec if int(x['law'])==j]
    assert sum(x['file']==f'LAW-{j:04}/README.md' for x in md)==1
    rows.append((j,flags,result,len(md)))
assert len(rows)==100 and sum(x[-1] for x in rows)==810
print("100 primary reports plus 710 other Markdown files")
out=['# Census of 100 reports','','Manual positive codes. Dashes mean no entry in this narrow codebook. Full definitions in [census notes](census-notes.md). Links resolve in the repository.','',
     '|LAW|Files|Codes|Key test or outcome|','|---|---:|---|---|']
for i,flags,result,n in rows:
    out.append(f'|[{i:04}](../LAW-{i:04}/README.md)|{n}|{flags}|{result}|')
Path("catalogue.md").write_text('\n'.join(out)+'\n')
for t in tags:
    ids=[str(i) for i,flags,_,_ in rows if t in flags]
    print(t,labels[t],len(ids),','.join(ids))
for k in ['interference_hits','statistics_hits']:
    found=[x for x in rec if x[k]!='-']
    print('candidate files before reading',k,len(found),sorted(set(x['law'] for x in found)))
