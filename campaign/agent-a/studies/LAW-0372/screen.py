from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0371/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0371','campaign/agent-a/studies/LAW-0371/README.md','','','Proper clocks, common cone, boost, preferred matter, finite estimator'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,372)]
lines=Path('../../../../docs/evidence-law-0371.md').read_text().splitlines()
tags={"stress":r"trace|tensor|conserv|stress|gravity|gravit|momentum|mass fraction","cone":r"speed|relativ|cone|boost|Lorentz|moving|dispersion|loop|frame","action":r"quantum of action|Planck|ℏ|hbar|action scale|phase|recoil|transition|Ramsey|redshift|transfer","matter":r"QCD|QED|nucle|abelian|photon|electr|binding|thermal|clock|ruler|decay|measurement"}
with open('history.tsv','w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
