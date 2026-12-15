"""Targeted follow-up. Protect the first photon exactly and bound all higher sectors."""
from flint import arb,ctx
from math import floor
import csv
assert __debug__
ctx.prec=128
a=arb.pi()/4
L=16
e=arb(1)/8
V=(L*a)**3
theta=[2*arb.pi()*j/L for j in range(L)]
k2=[2*(1-x.cos())/(a*a) for x in theta]
w=[(3*(a.cosh()+2)/(2+x.cos())-2).acosh()/a for x in theta]
o=[(9/(2+x.cos())-2).acosh()/a if j else arb(0) for j,x in enumerate(theta)]
assert all(x>o[1] for j,x in enumerate(o) if 1<j<15)
for j in range(1,L):
    for k in range(1,L):
        assert o[j]+o[k]>o[(j+k)%L]
assert (o[15]-o[1]).contains(0)
def mult(i):
    return 1 if i in (0,8) else 2
mode=[]
for j in range(L):
    block=[]
    for y in range(9):
        for z in range(9):
            if j+y+z==0:
                continue
            s=k2[y]+k2[z]
            freq=(o[j]**2+o[y]**2+o[z]**2).sqrt()
            block.append((freq,mult(y)*mult(z)*e*s/(2*V*(k2[j]+s)*freq)))
    mode.append(block)
def current(p,j):
    if j:
        d=w[p]-w[(p-j)%L]
        return d*d/k2[j]
    v=(2+(a*w[p]).cosh())*theta[p].sin()/((2+theta[p].cos())*(a*w[p]).sinh())
    return v*v
M=[sum(current(p,j)*sum(g/d for d,g in b) for j,b in enumerate(mode)) for p in range(L)]
t=arb(1)/5
def allowed(p,E):
    f=w[p]-E
    for j,b in enumerate(mode):
        l=(p-j)%L
        d=w[l]-M[l]/t-E
        if not (d+(1-t)*o[j]>0 or d+2*(1-t)*o[1]>0):
            return False
        if not all(d+om>0 for om,g in b):
            return False
        f-=current(p,j)*sum(g/(d+om) for om,g in b)
    return f>0
def lower(p):
    lo=0
    hi=4000000
    while hi-lo>1:
        mid=(hi+lo)//2
        if allowed(p,arb(mid)/10**6):
            lo=mid
        else:
            hi=mid
    assert allowed(p,arb(lo)/10**6)
    return arb(lo)/10**6
with open('readings.csv') as f:
    r=next(r for r in csv.DictReader(f) if [r[k] for k in ('face','W','L','e2x8','eta')]==['1','8','16','1','0'])
def val(k):
    return arb(r[k])+arb(0,arb(1)/10**7)
line=[lower(p)+val('offset')+val('C') for p in range(L)]
for P,T,key in [(0,arb(2),'trial0'),(4,val('edge'),'trial2')]:
    candidates=[line[u]+line[v]+o[(P-u-v)%L] for u in range(L) for v in range(L)]
    bound=floor(min(map(float,candidates))*10**6)-1
    assert all(x>arb(bound)/10**6 for x in candidates)
    gap=arb(bound)/10**6-T+val(key)
    assert gap>(arb(484) if P==0 else arb(263))/100000
    assert all(2*(1+val('offset'))-4*m>1 for m in M)
    weight=gap/(arb(bound)/10**6-1)
    assert weight>arb(1)/1000
    assert bound>=(1999976 if P==0 else 2826374)
    print('P',P//2,'all-photon cluster lower in micro-units',bound,'weight > 0.001')
lo=arb(2826374)/10**6
hi=arb(1999976)/10**6
assert lo*lo-4>(o[4]*99/100)**2
assert val('edge')**2-hi*hi<(o[4]*101/100)**2
print('All-photon cluster speed within 1%')
