"""Neutral scalar and counterexample to a universal two-branch extension."""
from gravity import *
g,l=s.symbols('g l')
T=sum((x*h for x,h in zip(s.symbols('t0:5'),H)),s.zeros(3))
M=red(T)
B=lower(0,T)
# Variation of g chi GB gives 2*g chi R.deltaR.
v=s.Matrix([0]*3+[sum(x*raise_indices(lower(1,-h/2),0).get(key,0)
                         for key,x in B.items())/2 for h in H])
eq(v,s.Matrix([0]*3+[-s.trace(T*h) for h in H]))
d2=2*s.trace(T*T)/3
assert s.expand(v.dot(v)-3*d2)==0
assert s.expand(v.dot(M*v)-4*s.trace(T**3))==0
P=(l*l-d2)**3*(l**3-(1+3*g*g)*d2*l-4*g*g*s.trace(T**3))
print('generic scalar Schur identities and contraction passed')
for vals in [(0,0,0,1,0),(0,0,0,0,rt),(0,0,0,1,rt),(2,-1,3,4,0)]:
    subs=dict(zip(s.symbols('t0:5'),vals))
    u=g*v.subs(subs)
    A=M.subs(subs).row_join(u).col_join(u.T.row_join(s.zeros(1)))
    eq(A,A.T)
    det=A.charpoly(l).as_expr()
    assert s.expand(det-P.subs(subs))==0
    print(vals,s.factor(det))
# The predicted Spin(3) content of each Clifford block with half-odd spectator.
def weights(j2):return range(-j2,j2+1,2)
def combine(j2):
    from collections import Counter
    q=Counter(a+b for a in weights(3) for b in weights(j2))
    clebsch=list(range(abs(3-j2),3+j2+1,2))
    assert q==Counter(a for r in clebsch for a in weights(r))
    assert (0 not in clebsch or 6 in clebsch)
    return [r//2 for r in clebsch]
for j2 in range(1,18,2):
    print('twice spectator spin, output spins',j2,combine(j2))
x,y=s.symbols('x y')
t=s.diag(x,y,-x-y)
d2=2*s.trace(t*t)/3
disc=9*d2**3-16*s.trace(t**3)**2
assert s.expand(disc-16*(x-y)**2*(2*x+y)**2*(2*y+x)**2/3)==0
print('generic strict interlacing discriminant',s.factor(disc))
for t in [s.diag(-1,-1,2),s.diag(1,-1,0)]:
    A=red(t)
    A[:3,:3]=-t
    A[:3,3:]=rt*A[:3,3:]
    A[3:,:3]=A[:3,3:].T
    u=s.sqrt(s.Rational(2,3))*s.Matrix([0]*3+[-s.trace(t*h) for h in H])
    A=A.row_join(u).col_join(u.T.row_join(s.zeros(1)))
    spec=A.eigenvals()
    print('axial-only rival',list(t.diagonal()),spec)
    if t[2,2]==2:assert spec=={-2:6,4:3}
    else:assert len(spec)>2
