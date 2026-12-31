"""Late response to Agent B #1071. Thresholds are scenarios, not pole-mass fits."""
from math import pi,log,exp,ceil
from response import kernel
f=[("e",1,1,.000511),("mu",1,1,.10566),("tau",1,1,1.777),
   ("u",3,4/9,.0022),("d",3,1/9,.0047),("s",3,1/9,.095),
   ("c",3,4/9,1.27),("b",3,1/9,4.18),("t",3,4/9,172.7)]
S=sum(n*q for _,n,q,m in f)
assert abs(S-8)<1e-12
b=2/(3*pi); target=137.036
def logval(L):return sum(b*n*q*log(L/m) for _,n,q,m in f)
def dirac(M,L):return pi*kernel(M/L,24)[0]
for L in (1.22e19,2e16):
    base=logval(L)
    lat=sum(n*q*dirac(m,L) for _,n,q,m in f)
    delta=(lat-base)/8
    print('cutoff %.6g log %.9g corrected %.9g fourfold %.9g shift_per_unit %.9g'%(L,base,lat,lat*4,delta))
    print('fitted log cutoff %.9g'%(L*exp((target-base)/(b*S))))
    for n in (4,8):
        for M in (172.7,1000):
            v=base+n*b*log(L/M)
            a=lat+n*dirac(M,L)
            print('n %d mass %g log %.9g residual %.9g corrected %.9g residual %.9g'%(n,M,v,v-target,a,a-target))
    for s,x in [('log',0.),('lattice',delta)]:
        short=target-base-8*x
        for bound in (730.,1140.):
            print(s,'floor',bound,'min_total_extra',ceil(short/(b*log(L/bound)+x)))
        for n in [4,8,44]:
            fit=L*exp((x-short/n)/b)
            print('%s n %d fitted common mass GeV %.8g'%(s,n,fit))
            if n<=8 and x:assert abs(lat+n*dirac(fit,L)-target)<1e-7
    if L==1.22e19:
        assert 77<base<78
        print("52 electron copies %.9g"%(52*dirac(.000511,L)))
        print("8 extra 1 TeV log cutoff required %.9g"%(L*exp((target-base-8*b*log(L/1000))/(16*b))))
    else:assert 66<base<67
