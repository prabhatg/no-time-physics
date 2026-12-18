"""Full L²K² square coefficient with shared neutral chord."""
import itertools as it
from collections import Counter
from fractions import Fraction as F
import sympy as s
import z3
import numpy as np

def query(name,goal,*rules):
    t=z3.Solver()
    t.add(*rules)
    status=t.check()
    print(name,status)
    assert status==goal
a,b,x,y=z3.Ints('a b x y')
# a,b volumes on the two centers, x,y whether R is center-rooted
rules=[a>=0,b>=0,0<=x,x<=1,0<=y,y<=1,a>=2-x,b>=2-y]
query('one volume insufficient',z3.unsat,*rules,a+b<=1)
query('old R excluded',z3.unsat,*rules,a+b<=2,x+y<2)
query('shared square allowed',z3.sat,*rules,a+b==2,x+y==2)

# Coordinates doubled. Neighbor faces via distances only.
def d2(x,y):return sum((a-b)**2 for a,b in zip(x,y))
def old(v):return all(j%2==0 for j in v) and sum(v)%4==2
u=(2,0,0,0);v=(0,2,0,0)
centers=[c for c in it.product(range(-2,5),repeat=4) if d2(c,u)==d2(c,v)==4]
def faces(c):
    z=[p for p in it.product(range(-4,7,2),repeat=4) if old(p) and
        d2(p,c)==4 and d2(p,u)==d2(p,v)==8]
    return [set([i,j]) for i,j in it.combinations(z,2) if d2(i,j)==8]
T={c:faces(c) for c in centers}
assert len(T)==6 and all(len(t)==4 for t in T.values())
pairs=Counter()
for c,d in it.combinations(centers,2):
    count=Counter(len(U&V) for U in T[c] for V in T[d])
    pairs[d2(c,d),tuple(count[i] for i in range(3))]+=1
print('center distance² doubled units, overlaps, multiplicity',sorted(pairs.items()))
assert pairs==Counter({(4,(9,6,1)):12,(8,(16,0,0)):3})

# Clifford contraction and Haar moment. All nonzero values have integral
# real/imaginary parts, and the small powers of two are exact in binary64.
J=1j
I=np.eye(2,dtype=complex)
Q=[I,np.array([[0,J],[J,0]]),np.array([[0,1],[-1,0]]),np.diag([J,-J])]
g=[np.block([[0*I,q],[q.conj().T,0*I]]) for q in Q]
B=[sign*q for q in Q for sign in (1,-1)]
group=np.array([np.block([[u,0*I],[0*I,v]]) for u,v in it.product(B,repeat=2)])
eps=np.zeros((4,)*4,dtype=int)
for p in it.permutations(range(4)):
    eps[p]=(-1)**sum(i>j for i,j in it.combinations(p,2))
P=group.conj().transpose(0,2,1)
H=-np.einsum('abcd,bij,cjk,wki->wad',eps,g,g,P)/2
T=np.einsum('abcd,wcd->wab',eps,H)
for a,b in it.product(range(4),repeat=2):
    if a!=b:assert np.array_equal(T[:,a,b],-2*np.einsum('ij,wji->w',g[a]@g[b],P))
M=np.einsum('wab,wij->abij',T,group)/64
for a in range(4):
    assert np.array_equal(sum(g[b]@M[a,b] for b in range(4)),3*g[a])
for a,e in it.product(range(4),repeat=2):
    assert np.array_equal((g[a]@g[e])@(g[e]@g[a]),np.eye(4))
print('open color contractions',len(group),'Haar points; factor',9*16)

# Check each chiral block directly. Mixed derivative of
# det[X I - (Y+s I)(Y†+u I)]. Test zero phase and quarter phase.
for phase in [1,J]:
    for r,t in [(1,0),(1,1),(2,3)]:
        X=13
        R=r*r+t*t
        const=mixed=left=0
        for U,V in it.product(B,repeat=2):
            Y=r*U+t*phase*V
            det=Y[0,0]*Y[1,1]-Y[0,1]*Y[1,0]
            const+=X**2-X*np.trace(Y@Y.conj().T)+det*det.conjugate()
            mixed+=-2*X+Y.trace()*Y.trace().conjugate()
            left+=-X*Y.trace().conjugate()+Y.trace()*det.conjugate()
        assert left==0
        assert mixed/64==-2*X+R
        assert const/64==X**2-2*X*R+r**4+t**4+(1+2*phase**2)*r*r*t*t
print('chiral square and spectator phase check passed')
a,b,c,d=s.symbols('a b c d')
def coefficient(h,cosine):
    X=(1+a+b)*(1+c+d)
    p=a*c if h>=1 else 0
    q=b*d if h>=2 else 0
    R=p+q
    M=p*p+q*q+(1+2*cosine)*p*q
    term=s.expand(2*(-2*X+R)*(X**2-2*X*R+M))
    raw=int(term.coeff(a*b*c*d))
    # Two orientations, 16 vector pairs, 3² Clifford reduction,
    # four spectator traces times 2 each.
    return F(raw*2*16*9*2**4,(120*30)**2)
A=[coefficient(h,0) for h in range(3)]
assert A==[F(-288,5625),F(-208,5625),F(-152,5625)]
assert (coefficient(2,1)+coefficient(2,-1))/2==A[2]
print('overlap 0,1,2 projected coefficients',*A)
print('overlap 2 at neutral and quarter spectator phase',coefficient(2,1),coefficient(2,-1))
for d2,count in sorted(pairs):
    print('distance²',F(d2,4),'log Z cosine',sum(v*c for v,c in zip(A,count)))
