"""All amplitudes use distinguishable Maxwell sectors and centre of mass E."""
import sympy as S
import mpmath as m
import z3 as Z

# Linear polarizations, centre of mass energy 1, photon energy 1/2
X,Y,N=S.eye(3).columnspace()
amp2=0
def stress(u,v):
    b=N.cross(u)
    d=-N.cross(v)
    return ((u.dot(v)+b.dot(d))*S.eye(3)-u*v.T-v*u.T-b*d.T-d*b.T)/4
for U in [X,Y]:
    for V in [X,Y]:
        T=stress(U,V)
        assert T.trace()==0
        amp2+=(T*T.T).trace()
assert amp2==2
c,j=S.symbols('c j', real=True)
H=stress((X+S.I*Y)/S.sqrt(2),(X+S.I*Y)/S.sqrt(2))
R=S.Matrix([[c,0,j],[0,1,0],[-j,0,c]])
proj=S.factor((H*R*H.conjugate()*R.T).trace())
assert S.simplify(proj-(1+c)**2/4)==0
norm=S.integrate(proj**2,(c,-1,1))
assert norm==S.Rational(2,5)
print('polarization sum, helicity overlap, angular norm',amp2,proj,norm)
s,t=S.Rational('13.1779289617'),S.Rational('13.4100382829')
A,B=t/(t-s),s/(t-s)
p=1/(2*A)
x=S.Symbol('x')
den=(x-s)*(x-t)
m.mp.dps=60
def f(y):return m.mpf(str(S.N(y,65)))
def val(y):return m.nstr(f(y),12)
def z(y):return Z.RealVal(str(y))
u=Z.Real('u')
def zp(y):
    ret=z(0)
    for coeff in S.Poly(y,x).all_coeffs():ret=ret*u+z(coeff)
    return ret
def chk(exp,bound):
    solver=Z.SolverFor('QF_NRA')
    solver.set('timeout',5000)
    solver.add(exp)
    ans=solver.check()
    print(bound,ans)
    assert ans==Z.unsat
for G in [S.Rational('3.39927'),S.Rational('1e-12')]:
    print('G,p',G,val(p))
    for mass,res in [(s,A),(t,B)]:
        width=res*mass*G/10
        print('one Maxwell channel Gamma/m, Gamma/dm',val(width),val(width*S.sqrt(mass)/(S.sqrt(t)-S.sqrt(s))))
    for sign in (1,-1):
        num=(den+sign*A*x*(x-t)+B*x*(x-s)).expand()
        if sign<0:assert num==s*t
        else:assert num.coeff(x,2)==1/p
        a=G*x*num/10
        print('sign',sign,'Born a2(E) up to overall sign')
        for E in map(S.Rational,['.25','.5','1','2.5','3.5','4','10']):
            print(E,val((a/den).subs(x,E**2)))
        # Isolate first root of |a|=den/2 below both poles, test exact signs.
        b=den+2*sign*a
        roots=S.polys.polytools.intervals(b,eps=S.Rational('1e-29'))
        near=[lr for lr,_ in roots if 0<lr[0] and lr[1]<s]
        lo,hi=min(near)
        assert b.subs(x,lo)>0>b.subs(x,hi)
        print('first x bracket',lo,hi)
        print('first E, gap below m1',val(S.sqrt(lo)),val(S.sqrt(s)-S.sqrt(lo)))
        chk(Z.And(u>=0,u<=z(lo),Z.Or(zp(den-2*a)<=0,zp(den+2*a)<=0)),'earlier crossing?')
        if sign>0 and G<1:
            high=max(lr for lr,mult in S.polys.polytools.intervals(den-2*a,eps=S.Rational('1e-16')))
            print('high x bracket',*high,'E',val(S.sqrt(high[1])))
            chk(Z.And(u>=z(high[1]),zp(den-2*a)>=0),'returns to Born regime above last root?')
        if sign<0 and G<1:
            chk(Z.And(u>=16,zp(den-2*a)<=0),'exits Born regime at E>=4?')
