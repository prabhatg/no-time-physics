from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0379/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0379','campaign/agent-a/studies/LAW-0379/README.md','','','Joint identification test, shot records, finite cloud ambiguity in recoil and force, passive pressure'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,380)]
lines=Path('../../../../docs/evidence-law-0379.md').read_text().splitlines()
tags={"boundary":r"quartic|Higgs|gauge|QCD|boundary|cutoff|renormal|Planck|census|anomal","gravity":r"grav|fifth.force|yukawa|tidal|torsion|geodesic|newton","order":r"causal|duration|ruler|count|clock|pitch|conformal","scale":r"scale|dilat|similar|rescal|dimensionless|feedback|density","transfer":r"pulse|recoil|interfer|transfer|source|momentum|mirror|force|wavefront|range","record":r"gain|identifi|loss|coherence|phase|field|thermal"}
with open('history.tsv' ,'w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
