from collections import Counter,defaultdict
from itertools import product
from math import pi,hypot
from flint import arb as R,ctx
from z3 import Or,Real,Int,Solver,unsat,sat
ctx.prec=152
def out(tag,*values):
    print(tag,*(v.str(11) if isinstance(v,R) else v for v in values))
def check(name,expected,*hyp):
    s=Solver()
    s.add(*hyp)
    ans=s.check()
    out(name,ans)
    assert ans==expected
def inner(a,b):
    return sum(x*y for x,y in zip(a,b))
def dot(a,b):
    return sum(j*x*y for j,(x,y) in enumerate(zip(a,b),1))
def wave(ns,rows):
    return tuple(inner(ns,col) for col in zip(*rows))
orbits=[]
branches=[]
for q in [3,-3]:
    T=((q,1,1,1),(-1,q,1,-1),(-1,-1,q,1),(-1,1,-1,q))
    assert all(inner(a,b)==(12 if a==b else 0) for a,b in product(T,repeat=2))
    residues={tuple(x%12 for x in wave(a,T)) for a in product(range(12),repeat=4)}
    count=Counter(tuple(min(x,12-x) for x in v) for v in residues)
    assert len(residues)==144
    orbits.append(count)
    out('q, residues, orbits, multiplicity histogram',q,len(residues),len(count),sorted(Counter(count.values()).items()))
    shells=defaultdict(list)
    for a in product(range(-2,3),repeat=4):
        v=wave(a,T)
        if dot(v,v)<=52:shells[dot(v,v)].append(v)
    out('small shells',sorted((k,len(v)) for k,v in shells.items()))
    assert sorted(shells)[:3]==[0,18,26]
    assert all(len(shells[i])==2 for i in [18,26])
    A,B=shells[18],shells[26]
    out('shell representatives and |inner|',A[0],B[0],abs(dot(A[0],B[0])))
    norms=[]
    for a in [A[0],(0,0,0,0)]:
        levels=sorted(dot(v,v) for b in B for v in [tuple(x+y for x,y in zip(a,b))])
        norms.append(levels)
    assert norms[1]==[26,26]
    out('shift, null',norms)
    branches.append(norms[0])
assert orbits[0]==orbits[1]
assert branches==[[40,48],[36,52]]
obs=Real('four_times_reading')
check('shift overlap',unsat,*[Or(*[(4*i-obs)*(4*i-obs)<=1 for i in branch]) for branch in branches])
p=R.pi()
def freq(j,L):return (1+(j*p/L)**2).sqrt()
eps=R(1)/1000
def box(x):return x+R(0,eps.upper())
H=R(10)
F=H*freq(1,8)
G=H*freq(3,8)
rival=H*freq(1,12)
out('H F G rival and split',H,F,G,rival,F-rival)
T=p*box(H)
L=p/((box(F)/box(H))**2-1).sqrt()
pred=(9*box(F)**2-8*box(H)**2).sqrt()
projected3=3*p/((box(G)/box(H))**2-1).sqrt()
assert abs(projected3-8)<R(".012")
out("held out length from third",projected3)
out('mT, mL, held-out third line box',T,L,pred)
out('radii in mT mL G',T.rad(),L.rad(),pred.rad())
assert abs(T-10*p)<R('.00315') and abs(L-8)<R('.012') and F-rival>R('.1')
assert abs(G-pred)<R('.012')
assert pred.contains(G)
# With mL=8 known, an integer count error that survives both harmonics.
a,b=[hypot(1,j*pi/8) for j in (1,3)]
k=next(i for i in range(1,10**7) if abs(i*a-round(i*a))<.001 and abs(i*b-round(i*b))<.001)
errors=[k*freq(j,8)-round(k*u) for j,u in [(1,a),(3,b)]]
assert all(abs(e)<eps for e in errors)
out('wrapped rival extra turns, residuals',k,*errors)
j=Int('j')
x=Real('x')
# The tagged mode bounds mL. An unknown positive odd mode number r
# gives the same bound for mL/r. Do not supply the time or mode to a rival.
r=2*j+1
length=[j>=0,7988*r<=1000*x,1000*x<=8012*r]
check('wrong length for tagged line',unsat,*length,j==0,x==12)
check('untracked odd mode',sat,*length,j>0,x==24)
check('adjacent third line rejects alias',unsat,*length,j>0,
        7988*(r+2)<=3000*x,3000*x<=8012*(r+2))
out('L=24 next adjacent line minus target',H*freq(5,24)-G)
beta=Real('beta')
check('thermal spatial swap',sat,x+beta==20,x*beta==96,x>beta,beta>0)
out('two possible beta, mL pairs',(8,12),(12,8))
