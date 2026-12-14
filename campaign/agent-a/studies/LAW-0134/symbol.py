"""Finite independent matrix checks in exact arithmetic. See metric.md for the theorem."""
import sympy as s
import csv
from itertools import product
Q=s.Rational
eye=s.eye(4)
eta=s.diag(-1,1,1,1)
I=s.I
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
gammas=[I*s.kronecker_product(pauli[2],s.eye(2))]+[s.kronecker_product(pauli[0],a) for a in pauli]
def dot(a,b):return (a.T*b)[0]
def F(E,B):
    i,j,k=E
    p,q,r=B
    return s.Matrix([[0,-i,-j,-k],[i,0,r,-q],[j,-r,0,p],[k,q,-p,0]])
def slash(v):return sum([a*b for a,b in zip(v,gammas)],s.zeros(4))
def susceptibility(u):
    return (u+u.T)/2
t=s.symbols('t')
# Non-diagonal affine scalar gradients with orthogonal factors.
O=s.diag(1,1,1,1)
O[0:2,0:2]=s.Matrix([[3,-4],[4,3]])/5
W=s.Matrix([[2,-1,2],[2,2,-1],[-1,2,2]])/3
V=s.diag(1,W)
fields=[([0,0,0],[0,0,0]),([0,0,0],[0,0,Q(3,4)]),
        ([Q(1,5),Q(-1,8),0],[Q(1,6),0,Q(2,5)]),
        ([0,0,Q(3,5)],[0,0,Q(3,4)])]
ks=[s.Matrix(v) for v in [(1,1,0,0),(2,-1,3,1),(0,0,1,1)]]
with open('symbols.csv','w') as out:
    tab=csv.writer(out,lineterminator='\n')
    tab.writerow('gradient_rank field_rank field covector minus_detM alpha photon_rank dirac_rank linear quadratic'.split())
    for n,(j,(E,B)) in product(range(5),enumerate(fields)):
        X=V*s.diag(*[d if i<n else 0 for i,d in enumerate([Q(3,5),Q(3,4),Q(5,12),Q(8,15)])])*O
        g=eta+X*X.T
        assert X.rank()==n
        f=F(E,B)
        M=g+f
        assert M.det()<0
        u=M.inv()
        S=susceptibility(u)
        G=g-f*g.inv()*f
        assert G*S==S*G==eye and u.T*g*u==S
        e=V*s.diag(*[s.sqrt(abs(h)) for h in (V.T*g*V).diagonal()])
        assert e*eta*e.T==g
        for i,k in enumerate(ks):
            a=s.Matrix([1,2,-1,j])
            alpha=dot(k,u*k)
            photon=alpha*S-S*k*k.T*S
            D=slash(e.T*u*k)
            assert (D*D).applyfunc(s.expand)==alpha*eye and s.expand(D.det(method="berkowitz"))==alpha**2
            assert photon*k==s.zeros(4,1) and photon.rank()==(1 if alpha==0 else 3)
            rank=D.rank() if alpha==0 else 4
            assert rank==(2 if alpha==0 else 4)
            # Normal amplitude has squared norm 5. Direct determinant, no rank lemma.
            delta=t*(k*a.T-a*k.T)+5*t**2*k*k.T
            p=s.Poly((M+delta).det(method='berkowitz')/M.det(),t)
            assert p.degree()<=2
            assert p.nth(1)==dot(a,u*k)-dot(k,u*a)
            assert p.nth(2)-p.nth(1)**2/4==dot(a,photon*a)+5*alpha
            tab.writerow([n,f.rank(),j,i,-M.det(),alpha,photon.rank(),rank,p.nth(1),p.nth(2)])
print("60 exact systems, gradient ranks 0 through 4, 4 field cases, 3 covectors")
# Critical electric field, Euclidean removal and two actual null polarizations.
assert (eta+F([0,0,1],[0]*3)).det()==0
for E,B in fields:
    eu=eye+F(E,B)
    assert all(v>0 for v in [susceptibility(eu.inv())[:i,:i].det() for i in range(1,5)])
for e,b,v in [(0,Q(3,4),Q(4,5)),(Q(3,5),Q(3,4),Q(16,25))]:
    u=(eta+F([0,0,e],[0,0,b])).inv()
    k=s.Matrix([-v,1,0,0])
    assert dot(k,u*k)==0 and slash(u*k).rank()==2 and dot(k,eta*k)!=0
    for a in [eye[:,2],eye[:,3]]:assert dot(a,u*k)+dot(k,u*a)==0
print("critical failure, Euclidean controls and open vs induced spinor cones verified")
# Independent transverse-wave Hessian in E and B variables.
y,z,w=s.symbols("y z w")
def trans(e,b,l2,l4):
    E=s.Matrix([0,w*y,e+w*z])
    B=s.Matrix([0,-z,b+y])
    p=dot(E,B)
    L=1-s.sqrt(1+dot(B,B)-dot(E,E)-p*p)+l2*p**2+l4*p**4
    A=s.hessian(L,(y,z)).subs({y:0,z:0})
    return s.factor(A.det()),A
e,b=Q(3,5),Q(3,4)
for l2,l4 in [(0,0),(0,Q(10,243))]:
    p,H=trans(e,b,l2,l4)
    print("parallel E,B",l4,"symbol determinant",p)
    got=sorted(set(r**2 for r in s.solve(p,w)))
    assert got==sorted(set([Q(256,625),Q(2335,6394) if l4 else Q(256,625)]))
    assert H.subs(w,0).is_negative_definite and H.diff(w,2).is_positive_definite
B=s.symbols("B",positive=True)
p,H=trans(0,B,Q(3,8),0)
D=1+B**2
assert H[0,1]==0
for i,index2 in enumerate([D,D+3*B**2*s.sqrt(D)/4]):
    assert s.simplify(H[i,i].subs(w,1/s.sqrt(index2)))==0
print("quartic magnetic indices recovered by Hessian")
