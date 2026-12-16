from scan import *
import single
import csv
from collections import Counter
lines=list(csv.DictReader(open('scan.csv')))
assert len(lines)==23760
counts=Counter()
for a,b in zip(lines,lines[1:]):
 if a['sign']==b['sign'] or a['k']!=b['k']:continue
 cat=(a['shape'],a['charge_code'],a['eta_percent'])
 counts[cat]+=1
print('sign-changing adjacent pairs',sum(counts.values()),sorted(counts.items()))
for key in [0,1]:
 print('panel',key,'k N M_GeV U V kc/MP kg/MP rel_excess')
 selected=[]
 D={}
 for k in list(range(5,25))+[32,43,48,64,96,107,128,192,235,256]:
  d=calc(k,'G',1,1,21,21+k) if key==0 else single.one(k)
  g=crossing(d)
  excess=pc(d)/g-1
  pr(str(k)+' '+str(21+k),d[0],d[-1][0][1],d[1],pc(d)/MP,g/MP,excess)
  if abs(excess)<A('.01'):selected.append(k)
  else:assert abs(excess)>A('.01')
  D[21+k]=pc(d),g
 print('passes',selected)
 for i in (32,64,128):
  p,q=D[i];r,s=D[2*i]
  pr('doubling '+str(i)+' exponents pc pg and relative species residual',(r/p).log()/A(2).log(),(s/q).log()/A(2).log(),A(2).sqrt()*s/q-1)
