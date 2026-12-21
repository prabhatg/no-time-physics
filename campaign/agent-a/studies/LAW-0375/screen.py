from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0374/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0374','campaign/agent-a/studies/LAW-0374/README.md','','','Finite plane wave diamond, differential fall, clocks and ruler, thresholds and vacuum'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,375)]
lines=Path('../../../../docs/evidence-law-0374.md').read_text().splitlines()
tags={"pole":r"response matrix|rank.one|fifth.force|spectral|Yukawa|single pole|pair potential|torsion|inverse.square|mediat|Källén|Hankel|composition|reciprocity|Compton","unit":r"dilaton|scale field|transmutation|composition|Weyl|anomaly|MICROSCOPE|free fall|clock rate|equivalence principle|conformal|varying constants|mass ratio|fifth force|local unit","radiation":r"collinear|soft theorem|decay|missing energy|inclusive|recoil|radiati|graviton|brems|cut |stress", "order":r"diamond|order|sprinkl|duration|distance|length|ruler|angle|count","stress":r"trace|tensor|conserv|stress|gravity|gravit|momentum|mass fraction","cone":r"speed|relativ|cone|boost|Lorentz|moving|dispersion|loop|frame","action":r"quantum of action|Planck|ℏ|hbar|action scale|phase|recoil|transition|Ramsey|redshift|transfer","matter":r"QCD|QED|nucle|abelian|photon|electr|binding|thermal|clock|ruler|decay|measurement"}
with open('history.tsv','w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
