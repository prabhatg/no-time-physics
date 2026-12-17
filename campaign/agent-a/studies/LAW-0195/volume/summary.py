import csv,sys
from decimal import Decimal
data=list(csv.DictReader(open('rescore.csv')))
boost=list(csv.DictReader(open('diagnostics.csv')))
assert len(data)==len(boost)==96
print('weight X cap h_inv n localized speed oldGap gap clock periodic minRatio maxRatio')
old=list(csv.DictReader(open('inputs.csv')))
for z in sorted(set((a['weight'],a['X'],a['cap'],a['invH']) for a in data)):
    rows=[i for i,a in enumerate(data) if tuple(a[k] for k in ('weight','X','cap','invH'))==z]
    R=[data[i] for i in rows]
    print(*z,len(R),sum(a['regime']=='localized' for a in R),sum(int(a['speedPass']) for a in R),sum(int(old[i]['gapPass']) for i in rows),*[sum(int(a[k+'Pass']) for a in R) for k in ('gap','clock','periodic')],min(Decimal(a['ratioLo']) for a in R),max(Decimal(a['ratioHi']) for a in R))
print('negative corrected residuals',sum(int(a['boostHi1e9'])<0 for a in boost))
print('overall speed',sum(int(a['speedPass']) for a in data))
