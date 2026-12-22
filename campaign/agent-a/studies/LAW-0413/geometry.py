"""Direct CMI reconstruction and exact full-box certificates."""
import itertools as it
from collections import Counter
import numpy as np
import z3 as z
from data import interp
P=range(6)
psi=np.zeros([3]*6)
for s,r,t in it.product(range(3),repeat=3):
    psi[r,(r+s)%3,(r-s)%3,t,(t+s)%3,(t-s)%3]=1/np.sqrt(27)
entropy={}
for mask in range(64):
    a=[j for j in P if mask>>j&1]
    b=[j for j in P if j not in a]
    q=np.linalg.svd(psi.transpose(a+b).reshape(3**len(a),-1),compute_uv=False)**2
    q=q[q>1e-16]
    v=-q@np.log(q)/np.log(3)
    i,j=len(set(a)&{0,1,2}),len(set(a)&{3,4,5})
    assert abs(v-((i in (1,2))+(j in (1,2))+int((i>1)!=(j>1))))<1e-12
    entropy[tuple(a)]=round(v)
def S(*s):return entropy[tuple(sorted(s))]
def dist(i,j):
    return 3-max(S(i,k)+S(j,k)-S(k)-S(i,j,k) for k in P if k not in (i,j))/2
D=np.array([[dist(i,j) if i!=j else 0 for j in P] for i in P])
print('verified 64 reductions. Distances',D.astype(int).tolist())
assert all(S(i,j)==S(i)+S(j) for i,j in it.combinations(P,2))
shapes=Counter(tuple(sorted(int(D[i,j]) for i,j in it.combinations(A,2))) for A in it.combinations(P,3))
assert shapes=={(2,3,3):18,(2,2,2):2}
print(shapes)
def certify(label,*terms):
    s=z.Solver()
    s.add(*terms)
    ans=s.check()
    print(label,ans)
    assert ans==z.unsat
a,b,t=z.Reals('a b t')
certify('width polynomial',t>=0,4*(1-t**9)>9*(1-t**4))
certify('odd light, gap squared',a>b,b>=0,9*a*a<=a*a+8*b*b)
certify('Rayleigh envelope',4*(1-b)<=9*(1-a),3+a-4*b>8*(1-a))
# H=[A B C; B A C; D D E] includes all complex entries through realification.
# A common commutant contains identity and is closed under sums, adjoints and products.
P3=[[0,1,0],[1,0,0],[0,0,1]]
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def eq(A,B):return z.And(*[x==y for a,b in zip(A,B) for x,y in zip(a,b)])
def op(s):
    a,b,c,d,e=z.Reals(' '.join(s+j for j in 'abcde'))
    return [[a,b,c],[b,a,c],[d,d,e]]
X=mul(op('x'),op('y'))
certify('commutant closure',z.Not(eq(mul(P3,X),mul(X,P3))))
u,v=z.Reals('u v')
certify('odd detection of even input',u*(X[0][0]+X[0][1]-X[1][0]-X[1][1])+v*(X[0][2]-X[1][2])!=0)
# Real and imaginary parts of an arbitrary swap-commuting propagator
# are independently in this class. A sterile column comes in another pair + singlet.
def out(M,r,s):return r*(M[0][0]+M[0][1]-M[1][0]-M[1][1])+s*(M[0][2]-M[1][2])
R,I=op('R'),op('I')
r0,r1,i0,i1=z.Reals('r0 r1 i0 i1')
power=(out(R,r0,r1)-out(I,i0,i1))**2+(out(R,i0,i1)+out(I,r0,r1))**2
certify('appearance outside point mass',z.Or(power<0,power>0))
for M in (1e7,513974356.2636227,1e9,1e12):
    m,s=interp(M)
    lo,hi=m-5*s,m+5*s
    assert np.all(lo[6:10]>0) and np.all(hi[6:10]<1.3)
    for i,j in [(0,3),(1,2),(10,11)]:
        assert 3*lo[j]>8*hi[i]
    print('MI %.6g, 5-error floors'%M,*(round(lo[j]/hi[i],4) for i,j in [(0,3),(1,2),(10,11)]))
print('gauge-only conservative floor %.6e yr'%(10**35.125*(1+.974**2)**2/4))
# Conditional scale check on the top datum alone in common tree convention
m,s=interp(513974356.2636227)
M=513974356.2636227/.57
d=174.1*(m[5]-5*s[5])
print('right mass GeV %.8g, tree light partner keV >= %.7f'%(M,1e6*2*d*d/(np.hypot(M,2*d)+M)))
print('uniform prior probability of a maximizing triple',18/20)
print('Boltzmann odds split vs single branch T=1',9*np.exp(2))
