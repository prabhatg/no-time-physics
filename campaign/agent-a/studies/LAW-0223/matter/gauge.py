import sympy as S
import z3 as Z
from flint import arb as A,ctx
ctx.prec=160
z,t,s=S.symbols('z t s',nonzero=True)
d=1+s
I=S.eye(4)
U=S.Matrix([[0,1,1,0],[0,0,0,1],[0,0,0,z],[0,0,0,0]])
V=S.Matrix([[0,0,1,1],[0,0,1,z],[0,0,0,0],[0,0,0,0]])
def star(X):return X.T.subs(z,1/z)
for name,graph,T in [('diamond',U,s*(4*s+2+z+1/z)),('two sources',V,s**2*(2-z-1/z))]:
    K=I-t*graph
    assert K.det()==1 and (star(K)*K).det()==1
    D=d**4+4*s*d*d*t*t+t**4*T
    assert S.simplify((s*I+star(K)*K).det()-D)==0
    print(name,'determinant',D)
    for mass in [0,1]:
        a,b=[int(D.subs({s:mass,t:1,z:i})) for i in [1,-1]]
        gap=2*(A(b)/a).log()
        print('s, aligned, pi per weight, SU3 boson, auxiliary Grassmann',mass,a,b,gap.str(10),(-gap).str(10))
    # pin first vertex, weight z on final edge 2->3 in diamond or 1->3 for two sources
    B=S.zeros(4,4)
    for k,(i,j) in enumerate(((i,j) for i in range(4) for j in range(4) if graph[i,j]!=0)):
        B[k,i]=1
        B[k,j]=-graph[i,j]
    B=B[:,1:]
    M=star(B)*B
    assert S.simplify(M.det()-4)==0
    h=B.subs(z,1)
    p=S.Matrix([1,-1,1,-1] if name=='diamond' else [1,-1,-1,1])
    assert p.T*h==S.zeros(1,3) and h.rank()==3 and (p*p.T).rank()==1
    print('rooted ghost determinant',M.det().simplify(),'free spectrum',(p*p.T+h*h.T).eigenvals())
    assert (p*p.T+h*h.T).det()==16
a,b,c,d,r,u=Z.Reals('a b c d r u')
cases=[('transitive products',a*b==r,c*d==r,a*b!=c*d),
       ('both positive',r>0,u>0,a*(-r)>0,a*u>0),
       ('ghost positivity at identity',a*a+b*b+c*c>0,a*a+b*b+(a-c)**2+(b-c)**2<=0),
       ('six flavors with ghost',a==3,b==6,-11*a+2*b!=-7*a),
       ('omit ghost',a==3,b==6,-10*a+2*b==-7*a)]
for label,*conds in cases:
    solver=Z.SolverFor("QF_NRA")
    solver.add(*conds)
    status=solver.check()
    assert status==Z.unsat
    print(label,status)

x=S.Symbol('x')
for kind,H in [('diamond',s*(4*s+4-2*x)),('two sources',2*s**2*x)]:
    D=(1+s)**4+4*s*(1+s)**2*t*t+t**4*H
    ratio=D.subs(s,1)/D.subs(s,S.Rational(1,3))
    slope=S.series(S.diff(ratio,x)/ratio,t,0,5).removeO().expand().coeff(t,4)
    diff=2*A(str(S.cancel((ratio/ratio.subs(x,0)).subs({x:2,t:1})))).log()
    print(kind,'leading slope',slope,'mixed gap at t=1',diff.str(12))
    assert slope>0 and diff>0
for kind,H in [('diamond',s*(4*s+4-2*x)),('two sources',2*s**2*x)]:
    D=(1+s)**4+4*s*(1+s)**2*t*t+t**4*H
    ratio=D.subs(s,S.Rational(4,3))/D.subs(s,S.Rational(1,6))
    slope=S.series(S.diff(ratio,x)/ratio,t,0,5).removeO().expand().coeff(t,4)
    diff=2*A(str(S.cancel((ratio/ratio.subs(x,0)).subs({x:2,t:1})))).log()
    print(kind,'equalized slope',slope,'mixed gap at t=1',diff.str(12))
    assert slope==S.Rational(216,2401) and diff>0
    # Cross multiplication for slope at every positive t.
    a,b=S.fraction(S.cancel(ratio))
    assert all(v>=0 for v in S.Poly(a.diff(x)*b-b.diff(x)*a,t).all_coeffs())
