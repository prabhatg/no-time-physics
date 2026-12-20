from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0369/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0369','campaign/agent-a/studies/LAW-0369/README.md','','','Separated growth, conserved probes, optical pump and prior windows'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,370)]
lines=Path('../../../../docs/evidence-law-0369.md').read_text().splitlines()
tags={'response':r'causal|retard|pole|inverse|volterra|propagat|spacelike|unstable|in-in','stationary':r'Hessian|Einstein|[Gg]ravit|momentum|slip|dragging|conformal|curvature|static','instrument':r'echo|clock|duration|interval|ruler|gain|radar','source':r'conserv|pressur|[Ss]tress|binding|thermal|nuclear|vacuum|massive|matter','phase':r'interfer|pump|phase|photon|gauge|coheren|conversion'}
with open('history.tsv','w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
