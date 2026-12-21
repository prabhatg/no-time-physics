from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0378/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0378','campaign/agent-a/studies/LAW-0378/README.md','','','Exact heat current, cyclic moments, zero endpoint physical volume, compensated duration and width'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,379)]
lines=Path('../../../../docs/evidence-law-0378.md').read_text().splitlines()
tags={"pressure":r"pressure|stress|momentum|acoustic|wave|fluid","scalar":r"scalar|vacuum|unimodular|cold dark|chaplygin|diffusion|transfer","relax":r"dwell|relax|passiv|bath|thermal|loss|heating|dissip|response|FDT|fluctuat","lab":r"laser|proton|ionization|nuclear|recoil|beam|clock|compression","order":r"order|ruler|pitch|tag|record|causal"}
with open('history.tsv' ,'w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
