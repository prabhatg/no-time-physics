"""Exact marked scattering law, finite loss, persistent hidden-state counterexample."""
from itertools import product
import sympy as s
Q=s.Rational
def weights(p):return [9+3*(sum(p)-x) for x in (p[0],p[2],p[1])]
def score(p):
    w=weights(p)
    return Q(w[0],sum(w))
states=list(product(range(7),range(5),range(5)))
assert weights((1,2,3))==[24,18,21]
for p in states:
    w=weights(p)
    assert sum(w)==3*(9+2*sum(p))
    assert sum(1 for q in states if weights(q)==w)==1
print('175 ordered spectra, three absolute slopes identify all')
for label,p in [('null',(6,4,4)),('generic diagonal',(4,4,4)),('pure a16',(6,3,3)),('joint',(4,3,3)),('only net',(0,0,0))]:
    w=weights(p);g=Q(15,4)*(24+3*sum(w))
    print(label,'pairs',p,'b',[x-9 for x in w],'P(C)',score(p),'g*',g)
    assert w[0]/score(p)==(4*g/15-24)/3
N=s.Matrix([[0,Q(1,2)],[Q(3,4),0]])
D=s.eye(2)-N.T*N
assert N**2==Q(3,8)*s.eye(2)
def first(A):return s.simplify((A+N.T*A*N)/(1-Q(9,64)))
for p in [(6,3,3),(4,3,3)]:
    r=score(p);success=3*D/4
    assert first(success)==s.eye(2)*3/4
    assert first(r*success)==s.eye(2)*3*r/4
    print('first record',r,'per armed: hit, C, non-C, loss',Q(3,4),3*r/4,3*(1-r)/4,Q(1,4))
    for k in range(5):assert (N**(2*k)).T*N**(2*k)==Q(9,64)**k*s.eye(2)
    code=1 if p[0]==6 else 2
    assert all((m^code)^code==m for m in range(4))
    print('double response',s.cancel(2*r/(1+r)))
r=Q(3,11)
P=s.Matrix([r,1-r])
for joint in [P*P.T,s.diag(*P)]:
    assert joint*s.ones(2,1)==P and joint.T*s.ones(2,1)==P
    print('marginals fixed, P(C2|C1), P(C2|other1)',joint[0,0]/r,joint[1,0]/(1-r))
E=s.diag(Q(1,10),2*r-Q(1,10))
A=s.simplify(E-N.T*E*N)
print('extreme proposed immediate effect',list(A.diagonal()),'rejected',not A.is_positive_semidefinite)
assert not A.is_positive_semidefinite
E=s.diag(r-Q(1,22),r+Q(1,22))
A=s.simplify(E-N.T*E*N)
assert A.is_positive_definite and (D-A).is_positive_definite
assert first(A)==E and E.trace()/2==r
print('positive physical rival immediate',list(A.diagonal()),'conditional endpoints',list(E.diagonal()))
# Sharp ambiguity over all two-state effects with the same mixed-state calibration.
v=s.Matrix([s.sqrt(3),s.sqrt(2)])/s.sqrt(5)
assert s.simplify(N.T*v-s.sqrt(Q(3,8))*v)==s.zeros(2,1)
for r in (Q(3,11),Q(9,29)):
    E=s.simplify(2*r*v*v.T)
    A=s.simplify(E-N.T*E*N)
    assert A.is_positive_semidefinite and (D-A).is_positive_definite
    assert first(A)==E and E.trace()==2*r and E.det()==0
    print('mixed calibration',r,'sharp range',0,2*r,'det(D-A)',(D-A).det())
from collections import Counter
from itertools import combinations
for m,k in [(11,3),(29,9)]:
    full=[(x,y,(x+y)%m) for x,y in product(range(m),repeat=2)]
    for i,j in combinations(range(3),2):
        assert len(set((u[i],u[j]) for u in full))==m*m
    hits=Counter(z<k for x,y,z in full if x<k and y<k)
    print('all pairs independent, P(C3|C1,C2)',Q(hits[True],k*k),'versus',Q(k,m))
g=Q(1,11)
assert (1+g)*Q(3,8)==(1-g)*Q(9,20)==Q(9,22)
print('gain uncertainty boundary',g,'odds collision',Q(9,22))
