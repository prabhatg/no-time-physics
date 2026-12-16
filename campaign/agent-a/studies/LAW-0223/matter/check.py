"""Null Einstein-Maxwell geometry and a dressed scalar color probe."""
from flint import arb as A, acb as C, ctx
import sympy as S
import z3 as z
ctx.prec=192
def show(*row):
    print(*[a.str(11) if isinstance(a,(A,C)) else a for a in row])
def check(name, *eqs, status=z.unsat):
    solver=z.SolverFor("QF_NRA")
    solver.add(*eqs)
    outcome=solver.check()
    assert outcome==status, name
    show(name, outcome)
    if status==z.sat:
        print(sorted((str(k),str(solver.model()[k])) for k in solver.model()))
print('SymPy',S.__version__,'Z3',z.get_version_string())
x,y,r,s=S.symbols('x y r s', real=True)
u=(x,y,r,s)
rng=range(4)
b=S.Function('b')(x)
eta=S.Matrix([[0,1,0,0],[1,0,0,0],[0,0,-1,0],[0,0,0,-1]])
g=eta/b**2
ginv=eta*b**2
i,j,k,l=S.symbols('i j k l')
def christ(i,j,k):
    return S.factor(sum(ginv[i,l]*(g[j,l].diff(u[k])+g[k,l].diff(u[j])-g[j,k].diff(u[l]))/2 for l in rng))
ch=[[[christ(i,j,k) for k in rng] for j in rng] for i in rng]
def ric(i,j):
    return S.factor(sum(ch[k][i][j].diff(u[k])-ch[k][i][k].diff(u[j])+
        sum(ch[k][k][l]*ch[l][i][j]-ch[k][j][l]*ch[l][i][k] for l in rng) for k in rng))
ricci=S.Matrix(4,4,ric)
assert ricci==S.diag(2*b.diff(x,2)/b,0,0,0)
assert (ginv*ricci).trace()==0 and (ginv*ricci)**2==S.zeros(4)
F=S.zeros(4)
for j in [2,3]:
    F[0,j]=S.Function('f'+str(j))(x)
    F[j,0]=-F[0,j]
assert (ginv*F*ginv*F).trace()==0
assert -F*ginv*F.T==S.diag(b**2*F[0,2]**2+b**2*F[0,3]**2,0,0,0)
assert all(sum((ginv*F*ginv/b**4)[i,j].diff(u[i]) for i in rng)==0 for j in rng)
a=1-x/2
assert S.simplify(2*(1/a).diff(x,2)/(1/a)-a**(-2))==0
assert S.integrate(a**2,(x,0,1))==S.Rational(7,12)
print('Einstein-Maxwell tensor contractions, Maxwell equations and optical mass verified')
P,Q,V,K,M,N,D,T,L=z.Reals("P Q V K M N D T L")
check('real source needs convex reciprocal',P>0,V>=0,2*Q==P**3*V,Q<0)
check('same geometry, two transverse fields',P==1,Q==z.Q(1,2),M==0,N==1,K==1,D==0,
      2*Q==P**3*(M*M+N*N),2*Q==P**3*(K*K+D*D),status=z.sat)
check('transverse square completion', (K**2-2*Q*K*M+Q**2*N)!=(K-Q*M)**2+Q**2*(N-M**2))
check('gauge offset drops out',N+2*D*M+D**2-(M+D)**2!=N-M**2)
check('color moments',3*L**2==1,z.Or(6*L**2!=2,18*L**4!=2,66*L**6==2))
check('unbounded repetition',N>M,M>=1,Q!=0,Q**2*M**2>=Q**2*N**2)
# Total squared field magnitude and pair moment from both half-arcs.
th=S.symbols('theta',real=True)
radius=S.symbols('radius',positive=True)
U=[radius*S.Matrix([j*(1-S.cos(th)),S.sin(th)]) for j in (1,-1)]
assert all(S.trigsimp(v.diff(th).dot(v.diff(th))/radius**2)==1 for v in U)
assert all(v.subs(th,0)==v.subs(th,2*S.pi)==S.zeros(2,1) for v in U)
assert S.integrate(U[0]+U[1],(th,0,2*S.pi))==S.zeros(2,1)
assert S.integrate(sum(v.dot(v) for v in U),(th,0,2*S.pi))/(4*S.pi)==2*radius**2
print('paired circulation, mean, pulse norm and variance verified')
# Amplitude in the reference normalization and two contrasting histories.
for name,key in [('constant',1),('affine reciprocal',1+x),('Maxwell',1/a),('concave',1+x-x*x)]:
    p=S.sympify(key)
    def f(t,analytic):
        v={'constant':1,'affine reciprocal':1+t,'Maxwell':1/(1-t/2),'concave':1+t-t*t}[name]
        return 6*t*(1-t)/v**4
    w=C.integral(f,0,1,abs_tol=1e-38,rel_tol=1e-38)
    assert w.imag.contains(0) and w.real.rad()<1e-22
    v=1/(A(str(p.subs(x,0)*p.subs(x,1)))*w.real.sqrt())
    show(name,'W',w.real,'A',v)
    if name=='Maxwell':assert v<A('.99')
    elif name=='concave':assert v>A('1.01')
    else:assert v.contains(1)
def response(d):
    # Interior at sigma=1 normalized by -1/(8 pi a0 a1).
    if d==0:return A(0)
    w=d.sqrt()
    b=2*w*w.bessel_j(1)
    assert d>0 and d<5
    # Independent series check with geometric tail.
    p=v=d
    for j in range(1,27):
        v*=(-d)/(4*j*(j+1))
        p+=v
    assert (p+A(0,abs(v).upper())).overlaps(b) and b.rad()<1e-26
    return b
def color(d,e,kind):
    if kind=='Abelian':return response(d+e)
    if kind=='H':return (2*response(d+e)+response(d))/3
    return (2*response(d+e/3)+response(d+4*e/3))/3
def compare(y,z):
    if y==z==0:return 'neutral zero'
    r=abs((y-z)/y)
    assert r>A('.01') or r<A('.01')
    return 'relative gap '+r.str(7)+' '+('resolved' if r>A('.01') else 'unresolved')
pi=A.pi()
for mass in [0,1]:
    d=A(mass)*7/12
    for charge in [A(0),A(1),4*pi]:
        vals={}
        for kind in ['Abelian','H','K']:
            vals[kind]=[color(d,charge**2/(8*pi**2*n**2),kind) for n in [1,2]]
            y,z=vals[kind]
            show('m² |q|',mass,charge,kind,'n=1,2',y,z,compare(y,z))
            assert all(v.overlaps(color(d,(-charge)**2/(8*pi**2*n**2),kind)) for n,v in enumerate(vals[kind],1))
        for n in [0,1]:
            show('H vs K, n',n+1,compare(vals['H'][n],vals['K'][n]))
def phase(t):return C(0,-t).exp()
for j in [1,2]:
    theta=pi/(j*j)
    h=(1+2*phase(theta))/3
    k=(2*phase(theta/3)+phase(4*theta/3))/3
    show('n',j,'reduced fixed-p Abelian,H,K phases',phase(theta),h,k,'complex gap',abs(h-k))
    if j==1:assert abs(h-k)>A('.57')
