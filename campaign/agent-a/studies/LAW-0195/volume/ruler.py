"""Cross-check the conditional length response against the measured energy dilation."""
from fractions import Fraction as Q
import csv,sys
print('W,L,invH,X,weight,cap,kappaLeq0p5,gammaTimeLo,gammaTimeHi,expansionLo,expansionHi,ratioLo,ratioHi,clockLengthPass')
for a,b in zip(csv.DictReader(open(sys.argv[1])),csv.DictReader(open(sys.argv[2])),strict=True):
    labels=['W','L','invH','X','weight','cap']
    assert all(a[k]==b[k] for k in labels)
    def get(t):return Q(a[t])
    tl=get('T2Lo')/get('T0Hi')
    th=get('T2Hi')/get('T0Lo')
    ll=(get('T0Lo')-get('E0Hi'))/(get('T2Hi')-get('E2Lo'))/th
    lh=(get('T0Hi')-get('E0Lo'))/(get('T2Lo')-get('E2Hi'))/tl
    r,l=ll/th,lh/tl
    assert 0<r<=l
    code=1 if r>=Q(99,100) and l<=Q(101,100) else 0 if l<Q(99,100) or r>Q(101,100) else '?'
    def pp(a,b):return a*10**6//1,-(-b*10**6//1)
    print(*[a[k] for k in labels],int(Q(b['kappaLhi'])<=Q(1,2)),*pp(tl,th),*pp(ll,lh),*pp(r,l),code,sep=',')
