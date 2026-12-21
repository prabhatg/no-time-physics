from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0370/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0370','campaign/agent-a/studies/LAW-0370/README.md','','','Stationary exchange, instability, clock choice, preferred frame and gain'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,371)]
lines=Path('../../../../docs/evidence-law-0370.md').read_text().splitlines()
tags={"frame":r"moving|preferred|boost|aether|æther|dragging|PPN|speed|Lorentz|foliation|shift|khron|motion|velocity","layer":r"layer|gate|induced|lapse|stationary|Mellin|diamond|interval volume|proper time","response":r"retard|conserv|pressure|radiat|tensor|polariz|stress|scalar|causal response|positiv","record":r"clock|count|therm|heat|recoil|photon|record|ruler|echo|binding|phase|nuclear"}
with open('history.tsv','w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
