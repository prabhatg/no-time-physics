"""Independent finite-horizon upper and lower certificates using integer arithmetic."""
from math import isqrt,comb
from fractions import Fraction as F

N=24
S=10**30 # units of fixed point
def up(a,b):return (a+b-1)//b
def show(lo,hi):
    # Decimal rationals rounded outwards. Python floats never enter the test.
    U=10**15
    def rep(k):return '%d.%015d'%divmod(k,U)
    return '[%s,%s]'%(rep(lo*U//S),rep(up(hi*U,S)))
def solve(l,want):
    # Integer l>0 denotes penalty lambda=l/S.
    v=[int(j>=want)*S for j in range(N+1)]
    policy=[]
    for i in range(N-1,-1,-1):
        w=[]; row=[]
        for j in range(i+1):
            a,b=v[j:j+2]
            d=b-a
            assert d>=0
            R=isqrt(l*l+d*d)
            # Upper certificate on the continuation payoff. The optimized
            # Bellman operator is monotone in both continuation values.
            w.append(up(a+b+R+1-l,2))
            # Physical lower certificate. Pair amplitude ratio t/T. Success q=A/B,
            # energy e=C/B per endpoint. Avoid square roots in the policy.
            T=l+R
            t=d
            A=(T+t)**2; B=2*(T*T+t*t); C=2*t*t
            assert 2*A>=B and A<=B and 2*C<=B
            assert (2*A-B)**2==4*C*(B-C)
            row.append((A,B,C))
        policy.append(row);v=w
    # Forward, using interval propagation. 'mass' contains the win-count law.
    mass=[(S,S)]
    total=0;epk=0
    for i,row in enumerate(reversed(policy)):
        if i==N-1:before=mass
        nxt=[[0,0] for _ in range(i+2)]
        for j,((lo,hi),(A,B,C)) in enumerate(zip(mass,row)):
            total+=up(hi*C,B)
            epk=max(epk,up(C*S,B))
            for idx,z in [(j,B-A),(j+1,A)]:
                nxt[idx][0]+=lo*z//B;nxt[idx][1]+=up(hi*z,B)
        mass=nxt
        assert sum(x[0] for x in mass)<=S<=sum(x[1] for x in mass)
    tail=sum(x[0] for x in mass[want:])
    # Swap phase on the final pair by pi/2, giving q=1/2 in the same protocol
    # without affecting the joint energy distribution up to the last readout.
    control=sum(x[0] for x in before[want:])+before[want-1][0]//2
    ctrlhi=sum(x[1] for x in before[want:])+up(before[want-1][1],2)
    return v[0],total,tail,epk,control,ctrlhi

def certify(e,want):
    assert (N*S*e).denominator==1
    budget=int(N*S*e)
    lo,hi=1,1000*S
    assert solve(lo,want)[1]>budget and solve(hi,want)[1]<=budget
    while hi-lo>1:
        m=(lo+hi)//2
        if solve(m,want)[1]<=budget:hi=m
        else:lo=m
    v,total,tail,epk,ctrl,ctrlhi=solve(hi,want)
    ub=v+up(hi*budget,S)
    assert total<=budget and 0<=ub-tail<10**11
    # Independent constant-q binomial reference via rational bracketing of sqrt.
    r=e*(1-e)*S*S
    x=isqrt(r.numerator//r.denominator)
    def bin_tail(p):
        return sum(comb(N,j)*p**j*(S-p)**(N-j) for j in range(want,N+1))
    a=bin_tail(S//2+x)//S**(N-1)
    b=up(bin_tail(S//2+x+1),S**(N-1))
    assert b<tail
    print('e',e,'target',want,'supremum',show(tail,ub),'iid',show(a,b))
    print('lambda',show(hi,hi),'peak e upper',show(epk,epk),'final quadrature control',show(ctrl,ctrlhi))
    return ub
for avg in [F(1,10000),F(1,1000)]:
    for k in (17,18,19):
        certify(avg,k)
# Sufficient/violating sides of the size cutoff. Error checks use exact bounds.
for want,alpha in [(17,F(1,20)),(17,F(1,25))]:
    def bound(l):
        # At dual price, compute a feasible upper value of the energy threshold
        # by finding a primal strategy reaching the requested probability.
        return solve(l,want)
    lo,hi=1,1000*S
    goal=int(alpha*S)
    assert bound(lo)[2]>goal>bound(hi)[2]
    while hi-lo>1:
        m=(hi+lo)//2
        if bound(m)[2]>goal:lo=m
        else:hi=m
    v,e_up,tail,_,_,_=bound(lo)
    avg_safe=(goal-v)*S//(lo*N)
    avg_fail=up(e_up,N)
    assert tail>goal and 0<=avg_fail-avg_safe<10**11
    print('target',want,'alpha',alpha,'critical average e',show(avg_safe,avg_fail))
