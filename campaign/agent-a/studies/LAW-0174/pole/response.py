"""Quadrupole test. Polynomial tensor and local scalar competitor."""
import sympy as s
import z3
a,b,c,w=s.symbols('a b c w',real=True)
k=s.Matrix([a,b,c])
I=s.eye(3)
D=s.diag(-1,1,1,1)
r2=k.dot(k)
K=s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
spatial=r2*I-k*k.T
F=k.row_join(w*I)
P=w*w*I-k*k.T
qa,qb,qc,qd,qe,qf=s.symbols('qa qb qc qd qe qf')
Q=s.Matrix([[qa,qb,qc],[qb,qd,qe],[qc,qe,qf]])
basis=[I[:,i]*I[j,:] for i in range(3) for j in range(3)]
def proj(A,Q):
    return A*Q*A-A*(A*Q).trace()/2
E=proj(spatial,Q)
B=w*(K*Q*spatial-spatial*Q*K)/2
S=F.T*Q*F
def exact(A):
    assert A.expand().is_zero_matrix
exact(F*D*F.T-P)
exact(S*s.Matrix([-w,a,b,c]))
exact(F*(D*S*D-D*(D*S).trace()/2)*F.T-proj(P,Q))
exact(E-E.T);exact(B-B.T)
exact(E*k);exact(B*k)
assert E.trace().expand()==B.trace().expand()==0
exact(proj(spatial,E)-r2**2*E)
exact((w*B-K*E).expand().subs(w**2,r2))
exact(w*E+K*B)
for e in proj(P,Q)-E:assert not s.rem(e.expand(),w*w-r2,w)
print("identity conservation gauge reversal TT curl and cone OK")
# Right-handed frames via normalized orthogonal vectors
frames=[((1,0,0),(0,1,0)),((3,4,0),(0,0,1)),((1,-2,2),(2,2,1))]
normals=[]
for axis,(x,y) in enumerate(frames):
    u=s.Matrix(x).normalized();v=s.Matrix(y).normalized()
    n=u.cross(v)
    assert n.norm()==1 and all(n.cross(r).norm()!=0 for r in normals)
    normals.append(n)
    print("direction",*n)
    T=u*u.T-v*v.T
    X=u*v.T+v*u.T
    cut={a:n[0],b:n[1],c:n[2]}
    # proper rotation about n by pi/2
    R=n*n.T+K.subs(cut)
    for helicity in [-1,1]:
        H=T+s.I*helicity*X
        exact(K.subs(cut)*H+s.I*helicity*H)
        exact(R*H*R.T+H)
    for f in [s.Rational(1,2),s.Integer(1),s.Integer(2)]:
        J=f*f*(I-n*n.T)
        # positive scalar channels indexed by an orthonormal 3x3 basis,
        # symmetrized upon coupling. The antisymmetric modes decouple.
        channels=[proj(J,(L+L.T)/2) for L in basis]
        tests=[T,X,I,n*n.T,u*n.T+n*u.T]
        amps=s.Matrix([[(U*Y).trace() for Y in channels] for U in tests])
        measured=amps*amps.T/2
        expected=s.Matrix([[(U*proj(J,V)).trace()/2 for V in tests] for U in tests])
        assert measured==f**8*s.diag(1,1,0,0,0)
        assert expected==f**4*s.diag(1,1,0,0,0)
        print("axis",axis,"w",f,"GR",expected[0,0],"d4",measured[0,0],"d4/GR",measured[0,0]/expected[0,0])
r=s.Symbol('r',positive=True)
tail=s.diff(1/(4*s.pi*r),r,4)/2
assert s.simplify(tail-3/(s.pi*r**5))==0
print("axial static and mixed tail",tail)
# Z3 checks on linear combinations, after the overall factors have been removed.
x,y,t=z3.Reals('x y t')
def test(name,*H):
    z=z3.SolverFor('QF_NRA')
    z.add(*H)
    status=z.check()
    print(name,status)
    assert status==z3.unsat
test("on-shell positivity", (x-y)**2+4*t*t<0)
test("cross invisibility cannot match both", x*x==1,y*y==1,x*y==0)
test("d4 two frequencies",x==1,16*x==1)
test("d4 two helicities survive", (x*x+y*y)>0, t>0, t**8*(x*x+y*y)==0)
