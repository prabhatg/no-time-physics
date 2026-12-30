"""LAW-0490 independent deterministic audit. Python standard library."""
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement
from math import sqrt

# Determine rank of constraints on a symmetric 4x4 form vanishing
# on Minkowski-null rays. Each test is v^T Q v = 0.
pairs=list(combinations_with_replacement(range(4),2))
directions=[]
for i in range(3):
    for sign in (-1,1):
        v=[1,0,0,0]
        v[i+1]=sign
        directions.append(v)
for i,j in combinations(range(1,4),2):
    v=[5,0,0,0]
    v[i],v[j]=3,4
    directions.append(v)
rows=[[F(v[i]*v[j]*(1+(i!=j))) for i,j in pairs] for v in directions]
assert all(v[0]**2==sum(c*c for c in v[1:]) for v in directions)
rank=0
for col in range(len(pairs)):
    pivot=next((j for j in range(rank,len(rows)) if rows[j][col]),None)
    if pivot is None: continue
    rows[rank],rows[pivot]=rows[pivot],rows[rank]
    base=rows[rank]
    for j in range(rank+1,len(rows)):
        k=rows[j][col]/base[col]
        rows[j]=[x-k*y for x,y in zip(rows[j],base)]
    rank+=1
assert rank==9
print("Null form constraints:",rank,"independent, leaving",len(pairs)-rank)
# Sender-independent quartic travel time at unit separation:
# parallelogram law gives 2 sqrt(2) versus 4.
print("Quartic squared norm parallelogram sides %.8f vs 4"%(2*sqrt(2)))
assert 2*sqrt(2) < 4
# Jacobi signs in all generator triples. J0...J2, K0...K2, P0...P2, H.
def bracket(i,j,mu,nu):
    if i>j:
        k,c=bracket(j,i,mu,nu)
        return k,-c
    x,a=divmod(i,3)
    y,b=divmod(j,3)
    if x==0 and y<3 and a!=b:
        return 3*y+3-a-b, (1 if (b-a)%3==1 else -1)
    if x==y==1 and a!=b:
        return 3-a-b, mu*(1 if (b-a)%3==1 else -1)
    if x==1 and y==2 and a==b: return 9,nu
    if x==1 and y==3: return 6+a,1
    return 0,0
def bad(mu,nu):
    n=0
    for x,y,z in product(range(10),repeat=3):
        acc=[0]*10
        for a,b,c in ((x,y,z),(y,z,x),(z,x,y)):
            mid,r=bracket(b,c,mu,nu)
            out,t=bracket(a,mid,mu,nu)
            acc[out]+=r*t
        n+=any(acc)
    return n
tests={(m,n):bad(m,n) for m,n in product(range(-2,3),repeat=2)}
assert all((v==0)==(m==-n) for (m,n),v in tests.items())
print("Signed bracket: 1000 triples x",len(tests),"pairs, pass iff mu = -nu")
# A common carrier in 3D, material-dependent probe rates.
# On one ray n, Doppler emission/reception ratio is F_B(n)/F_A(n),
# F_A(n) = R_A/(1 - n dot velocity_A), with R in medium ticks.
probes=[(F(1),[0,0,0]),(F(4,5),[F(3,5),0,0]),(F(1),[0,F(3,5),0])]
def response(i,d):
    r,v=probes[i]
    return r/(1-sum(F(a,d[0])*b for a,b in zip(d[1:],v)))
def ratio(i,j,d): return response(j,d)/response(i,d)
for d in directions:
    for a,b,c in product(range(3),repeat=3):
        assert ratio(a,b,d)*ratio(b,c,d)==ratio(a,c,d)
assert ratio(0,1,[1,1,0,0])==ratio(1,0,[1,-1,0,0])==2
assert ratio(0,2,[1,0,1,0])==F(5,2)
assert ratio(2,0,[1,0,-1,0])==F(8,5)
print("Ray relay",27*len(directions),"checks. Like scale 2,2. Absolute counter 5/2,8/5.")
# Matched parallel and serial renewal clocks and a common-rate rival.
rates=[F(1,2),F(4,5),F(1),F(5,4)]
weights=[F(1,4),F(1,2),F(3,4)]
for r,s,w in product(rates,rates,weights):
    A=w*r+(1-w)*s
    H=1/(w/r+(1-w)/s)
    assert A-H==w*(1-w)*(r-s)**2/((1-w)*r+w*s)
    p=w*r/A
    assert p*(1-w)/((1-p)*w)==r/s
    assert (A==H)==(r==s)
    if (r,s,w)==(F(1),F(5,4),F(1,2)):
        print("Mixed benchmark, parallel",A,"serial",H,"first label",p,"common-rate label",w)
print("Mixtures:",len(weights)*len(rates)**2)
