from fractions import Fraction as Q
import csv
D=list(csv.DictReader(open('rescore.csv')))
R=list(csv.DictReader(open('ruler.csv')))
assert len(D)==len(R)==64
print('weight invH n speed gap periodic small-pass small-unknown small-boxes lower upper (relative to regime target)')
for m in (2,3,4):
 for j in (16,4,2,1):
  rows=[(a,b) for a,b in zip(D,R) if int(a['weight'])==m and int(a['invH'])==j]
  if not rows:continue
  small=[b for a,b in rows if int(b['kappaLeq0p5'])]
  print(m,j,len(rows),*[sum(a[f]=="1" for a,b in rows) for f in ('speedPass','gapPass','periodicPass')],sum(b["clockLengthPass"]=="1" for b in small),sum(b["clockLengthPass"]=="?" for b in small),len(small),
    min(a['ratioLo'] for a,b in rows),max(a['ratioHi'] for a,b in rows))
  if j==1:assert len(rows)==2 and all(a['regime']=='localized' for a,b in rows)
