from fractions import Fraction as F
from flint import arb as R, ctx
import z3 as z
import sympy as sy
ctx.prec=180
# Geometry of a saturated null chain in U plus I_1,3.
def dot(x,y):return x[0]*y[1]+x[1]*y[0]+x[2]*y[2]-sum(i*j for i,j in zip(x[3:],y[3:]))
vec=[(1,0,0,0,0,0),(0,0,1,1,0,0),(0,-1,0,0,0,0),(0,-3,-1,0,-1,0)]
gram=sy.Matrix([[dot(x,y) for x in vec] for y in vec])
print('ordered lift Gram',gram.tolist(),'det',gram.det())
assert gram.tolist()==[[0,0,-1,-3],[0,0,0,-1],[-1,0,0,0],[-3,-1,0,0]]
assert gram.det()==1
def solve(name,result,*conds):
 s=z.Solver();s.set(timeout=10000);s.add(*conds)
 ans=s.check()
 print(name,ans)
 assert ans==result
b=z.RealVector('b',5)
def bound(M):return [z.And(t>=1,t<=M) for t in b]
def band(i,j,lo,hi,N):
 # sizes m*100 in [lo,hi], with m=2n/(bi*bj)
 return z.Or(*[z.And(lo*b[i]*b[j]<=200*n,hi*b[i]*b[j]>=200*n) for n in range(1,N+1)])
# Enumerate only possibly positive integer products. The upper bound on b determines N.
solve('2-hop short',z.unsat,*bound(2),band(0,2,20,30,1))
three=[band(0,2,51,53,1),band(1,3,51,53,1),band(0,3,125,132,2)]
for i,gate in enumerate(three):solve('3-hop gate alone '+str(i),z.sat,*bound(2),gate)
solve('3-hop combined',z.unsat,*bound(2),*three)
solve('3-hop b<=2.2 witness',z.sat,*bound(z.Q(11,5)),b[0]*b[3]*129==600,b[0]==b[3],b[0]*b[2]*52==200,b[1]*b[3]*52==200)
four=[band(i,i+2,51,54,1) for i in range(3)]+[band(i,i+3,155,160,3) for i in range(2)]+[band(0,4,335,345,6)]
solve('4-hop with all but D',z.sat,*bound(2),*four[:-1])
solve('4-hop combined',z.unsat,*bound(2),*four)
# Uniform phase space on the triangular 3-body Dalitz domain at fixed endpoint C.
p=2*F(2,100)**2/F(132,100)**2
remain=2-(1+F(53,400))**3
print('3-hop fractions',p,remain,float(p*remain))
assert p==F(1,2178) and remain>F(54,100)
B=8*R(2).log()/3
dmin=1/(18*B*R.pi())
mag=dmin**3*R.pi()**2*R(2)**2/(100**2*4*R('1.32'))*R('.54')
print('three-hop tower magnitude floor at fixed X',mag.str(12))
assert mag>R('2.7e-10')
# Lift-free positive triple with angular cosines -.04, -.04, .5
x=F(-4,100);y=F(1,2)
assert 1+2*x*x*y-2*x*x-y*y>0 and (1-x)/2==F(52,100)
assert (1-x)+(1-y)/2==F(129,100)
# Pair-decay check. Middle spatial direction near a common normal.
A,B,C,D,S=z.Reals('A B C D S')
conditions=[B>=z.Q(52,100),B<=z.Q(53,100),A>=z.Q(157,100),A<=z.Q(158,100),
 C>=z.Q(157,100),C<=z.Q(158,100),D>=z.Q(335,100),D<=z.Q(345,100),S>=-z.Q(1,100),S<=z.Q(1,100)]
solve('unphysical outer decay',z.unsat,*conditions,z.Or(A*C<=B*D,A+C-B>=D))
solve('inner direction misses gate',z.unsat,*conditions,z.Or((A-B)*(1-S)<z.Q(102,100),(A-B)*(1-S)>z.Q(108,100)))
q=12/F(345,100)**3*F(1,100)**3*F(1,20000)
print('4-hop fraction floor',q,float(q))
assert q>F(14,10**12)
