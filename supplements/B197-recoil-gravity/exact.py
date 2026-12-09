"""Post-score independent rational audit of two launch moments and the mass ledger."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import csv,json
rows=list(csv.DictReader(open("inputs/G564-trial-ledger.csv")))
red,blue=[int(next(r['positive'] for r in rows if r['case']=='2' and r['profile']==p)) for p in ('0','1')]
W=Q(4);E=Q(12,100);M=Q(72,100);core=Q(18,100);mid=Q(36,100)
a,b,t=Q(24,10),Q(35,10),-Q(147,100)
gr,gb=Q(9,10),Q(11,10);gain=E/(gr*red+gb*blue)
def moment(shape,index,x):
    n,m=shape
    coeff={2:6,5:630}[n]
    return coeff*sum((-1)**j*comb(m-1,j)*x**(n+j+index)/(n+j+index) for j in range(m))
data={}
for route,R,B in (('reference',gain*gr*red,gain*gb*blue),('swapped',gain*gb*blue,gain*gr*red)):
    def I(k,v):return W**k*(R*moment((2,2),k,v/W)+B*moment((5,5),k,v/W))
    def mass(v):return mid+I(0,v)
    balance=M-mass(t+b)+I(0,t+b)-I(0,t+a)+mass(t+a)-core
    assert I(0,W)==E and I(1,W)==2*E and balance==M-core
    data[route]={key:str(value) for key,value in {'debit':E,'centroid':I(1,W)/E,'budget_sum':balance,'budget_exact_error':balance-(M-core),'mass_in_flight':I(0,t+b)-I(0,t+a)}.items()}
data['reference_minus_swapped_mass_in_flight']=str(Q(data['reference']['mass_in_flight'])-Q(data['swapped']['mass_in_flight']))
Path('exact-budget.json').write_text(json.dumps(data,indent=2)+'\n')
