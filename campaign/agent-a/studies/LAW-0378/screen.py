from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0377/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0377','campaign/agent-a/studies/LAW-0377/README.md','','','Signed species, vacuum amplitude, six conditional windows, rare jumps, bead forces and pitch'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,378)]
lines=Path('../../../../docs/evidence-law-0377.md').read_text().splitlines()
tags={"current":r"unimodular|non.?conserv|four.form|henneaux|josset|sudarsky|diffusion|exchange current|vacuum transfer","collapse":r"collapse|CSL|D[ií][oó]si|Penrose|LISA|heating|germanium|cantilever|spontaneous radiation","process":r"bridge|covariance|everpresent|four.volume|brownian|fluctuation|stochastic|poisson|cumulant|jump|mark(ed|s )|conditional|overlap","readout":r"third|tritter|triple|photon|order clock|clock and|gap|charge conservation|ranging|spatial distance|sign record","phase":r"circul|gradient|baryon|plasma|phase|weak|nuclear|thermal|charge|current|dephas"}
with open('history.tsv' ,'w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
