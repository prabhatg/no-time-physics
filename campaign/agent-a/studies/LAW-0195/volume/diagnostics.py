import csv,itertools,sys
from fractions import Fraction as F
raw=list(csv.DictReader(open(sys.argv[1])))
test=list(csv.DictReader(open(sys.argv[2])))
data=[]
print('W,L,invH,X,weight,cap,boostLo1e9,boostHi1e9,gammaClockLo1e6,gammaClockHi1e6')
from math import isqrt
for a,b in zip(raw,test,strict=True):
    for k in ('W','L','X','invH','cap','weight'):assert a[k]==b[k]
    def val(k):return F(a[k])/10**10
    x=val('E2Lo')**2-val('T2Hi')**2+val('T0Lo')**2
    y=val('E2Hi')**2-val('T2Lo')**2+val('T0Hi')**2
    if b['regime']=='localized':
        x-=val('E0Hi')**2
        y-=val('E0Lo')**2
    else:
        x+=4-(F(b['upper1e11'])/10**11)**2
        y+=4-(F(b['lower1e11'])/10**11)**2
    assert x<=y
    lo=(val('T0Lo')-val('E0Hi'))/(val('T2Hi')-val('E2Lo'))
    hi=(val('T0Hi')-val('E0Lo'))/(val('T2Lo')-val('E2Hi'))
    r=[a[t] for t in ('W','L','invH','X','weight','cap')]
    print(*r,x*10**9//1,-(-y*10**9//1),isqrt(lo*10**12//1),isqrt(hi*10**12//1)+1,sep=',')
