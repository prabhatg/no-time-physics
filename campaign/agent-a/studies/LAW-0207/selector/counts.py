from guard import sorter
from flint import arb as A,ctx
from math import comb
ctx.prec=200
def ar(x):return A(x.numerator)/x.denominator
def tick(x):return int((x*10**12).floor().unique_fmpz())
def show(tag,*args):print(tag,*map(tick,args))
def tail(n,k,p):return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k))
def majority(p):return p*p*(3-2*p)
def prob(j,b=1,h=1):
    S=[8,32-j,32+j]
    weights=[1024,32-j,32+j]
    rates=[w*A(50-s)*A(50-s).sqrt() for w,s in zip(weights,S)]
    labels=[tuple(map(ar,sorter(s))) for s in S]
    return [sum(w*K[c]*(b if s==8 else h) for w,K,s in zip(rates,labels,S))/sum(rates)
            for c in range(2)]
p,a=prob(0);q,b=prob(7)
show('LAW0206 fractions and efficiency mimic',p,q,q/p)
show('original 318 target and split errors',tail(318,2,p),1-tail(318,2,q))
assert tail(318,2,p)<A(1)/40 and 1-tail(318,2,q)<A(1)/40
# Without a port symmetry condition, three independent attenuations
# make all recorded labels (and hence also silent trials) identical.
for U,V in zip([p,a,1-p-a],[q,b,1-q-b]):
    assert 0<U<1 and 0<V<1
    show('mimic yield with swapped efficiencies',U*V)
for j in (0,7):
    u,v=prob(j)
    r,s=prob(j,1,A(1)/2)
    z=r/(r+s)
    if j==0:err=1-majority(z)
    else:err=majority(z)
    show('target' if j==0 else 'split',u,v,u/(u+v),z,err)
    for N in (318,2048):
        failure=tail(N,3,(u+v)/2)
        show('N timeout and union upper '+str(N),failure,err+failure)
        if N==2048:assert err+failure<A(1)/40
        if N==318:assert failure>A(1)/40
    for N in range(3,2049):
        if err+tail(N,3,(u+v)/2)<A(1)/40:
            print('first N within union certificate (exploratory)',N)
            break
# Exploratory impossibility: reveal the exact emitted t for every surviving
# quantum, but no mass information (including waiting time) on loss.
def heavy(j):
    w=sum(s*A(50-s)*A(50-s).sqrt() for s in [32-j,32+j])
    return w/(w+1024*A(42)*A(42).sqrt())
H=heavy(0)
assert H>heavy(7)
mass=1-H/2
show('heavy fractions and 318 worst-error lower bound',H,heavy(7),mass**318/2)
assert mass**318/2>A(1)/40
for n in range(1,2049):
    if mass**n/2<A(1)/40:
        assert mass**(n-1)/2>A(1)/40
        print('necessary N under ideal observed mass and half throughput',n)
        break
for j in (0,7):
    u,v=prob(j)
    a,b=prob(j,1,A(1)/2)
    z=a/(a+b)
    E=(1-majority(z)) if j==0 else majority(z)
    assert E+tail(873,3,(u+v)/2)<A(1)/40
    if j==7:assert E+tail(872,3,(u+v)/2)>A(1)/40
    show('exploratory N=873 timeout-inclusive upper',E+tail(873,3,(u+v)/2))
