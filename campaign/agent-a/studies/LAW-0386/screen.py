"""Review screen. Use the repository at parent #815 and claims.tsv from #810 as argv[1]."""
import csv,re,collections,hashlib,sys
from pathlib import Path
c=Path(sys.argv[1])
assert hashlib.sha256(c.read_bytes()).hexdigest()=='ed857ad036d567b9b15a17aefcf9ef29dd71839676bc6984d9bada4bd1824f36'
claims=collections.defaultdict(list)
for row in list(csv.reader(c.open(),delimiter='\t',quoting=csv.QUOTE_NONE))[1:]:claims[row[0]].append(' '.join(row))
rows=list(csv.reader(Path('../LAW-0385/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0385','campaign/agent-a/studies/LAW-0385/README.md','','','degree five loop, signed force, singular reader, spectral obstruction'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,386)]
idx=Path('../../../../docs/evidence-law-0385.md').read_text().splitlines()
terms=dict(order='ancestor|minim(al|um)|clock|past cone|distance|time|order|radar|antichain',focus='conformal|FLRW|focusing|curvature|optical|expansion|Hubble|Friedmann|redshift',field='Green|Pauli|retard|spectral|Källén|positive|propagat|layer|stabil|inverse|spectr|quantum|link',survey=r'torsion|Yukawa|52\.|DESI|BAO|acceleration|coasting|Hubble',matter='mass|adjoint|gauge|charge|proton|matter|vacuum|nuclear',noise='noise|shot|Poisson|thinn|covariance|therm|likelihood|reversal')
with open('history.tsv','w') as out:
 print('id','path','index lines','matches','prior summary','B claims',sep='\t',file=out)
 for key,path,_,_,desc,*_ in rows:
  lines=[l for l in idx if key in l]
  body=' '.join([desc]+lines+claims[key])
  tags=[k for k,v in terms.items() if re.search(v,body,re.I)]
  print(key,path,len(lines),','.join(tags) or 'other',desc,len(claims[key]),sep='\t',file=out)
print(len(rows),sum(len(v) for v in claims.values()))
