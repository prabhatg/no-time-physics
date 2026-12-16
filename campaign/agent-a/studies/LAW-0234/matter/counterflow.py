"""Two conformal currents per leaf. Local principal-symbol and stability tests."""
import sympy as s
import z3 as z

B,D,a,b,g,h,n,w,t,f,X,Y,Z=s.symbols('B D a b g h n w t f X Y Z',real=True)
zero=lambda x:s.cancel(x)==0
P=X**2+Y**2+B*X*Y+D*Z**2
assert zero(4*P-2*sum(q*P.diff(q) for q in (X,Y,Z)))
# Recover the earlier family under psi+ = phi + chi, psi- = phi - chi.
u,v=X+Y+2*Z,X+Y-2*Z
assert zero((u**2+v**2+f/2*(u*v-(X-Y)**2))/2-((X+Y)**2+4*Z**2+f*(X*Y-Z**2)))
# Two backgrounds (g,+h,0),(g,-h,0); unit wave direction (n,sqrt(1-n²)).
L=1-w**2
u,v=-g*w+h*n,-g*w-h*n
x=(g*g-h*h)/2
d=(g*g+h*h)/2
shift=P.subs({X:x-u*a-L*a*a/2,Y:x-v*b-L*b*b/2,Z:d-(u*b+v*a+L*a*b)/2})
S=s.hessian(shift,(a,b)).subs({a:0,b:0})
assert zero(S[0,0]-(2*u*u+D*v*v/2-(2+B)*x*L))
assert zero(S[1,1]-(2*v*v+D*u*u/2-(2+B)*x*L))
assert zero(S[0,1]-((B+D/2)*u*v-D*d*L))
def normalize(expr):
    return s.expand(expr).subs(g**2,1+h**2).expand().subs(h**2,t).expand()
T=S.subs(n,0)
for sign in (1,-1):
    G=(2+B+sign*D*(1+2*t))/2
    K=G+(2+D/2+sign*(B+D/2))*(1+t)
    assert zero(normalize(T[0,0]+sign*T[0,1])-K*w*w+G)
det=normalize(S.det())
assert not det.has(h,g)
assert zero(det.subs(w,-w)-det)
par=det.subs({D:0,n:1})
G0=1+B/2
assert zero(par.subs(w,0)-((2*t-G0)**2-B**2*t**2))
assert zero(par.subs({w:0,t:(2+B)/4})+B**2*(2+B)**2/16)
assert zero(par.coeff(w,4)-((2*(1+t)+G0)**2-(B*(1+t))**2))
print('SymPy: trace, basis change, Hessian, transverse roots, even determinant and parallel sign identities PASS')
print('B, D, aligned (+,-) squared speeds')
for b0,d0 in [(0,0),(1,0),(0,1),(-2,2)]:
    modes=[]
    for sign in (1,-1):
        e=normalize(T[0,0]+sign*T[0,1]).subs({t:0,B:b0,D:d0})
        modes.append(-e.subs(w,0)/e.coeff(w,2))
    print(b0,d0,*modes)
d1=normalize(T[0,0]-T[0,1]).subs({B:0,D:1,t:1})
print('D=1 B=0 t=1 transverse relative equation',d1,'=0')
assert zero(d1-(7*w*w+1)/2)
poly=s.factor(par.subs({B:1,t:s.Rational(3,4)}))
print('D=0 B=1 t=3/4 parallel determinant',poly)
assert zero(poly-(351*w**4-294*w*w-9)/16)
print('negative squared root',format(float(min(s.solve(poly.subs(w**2,f),f))),'.9f'))
# For the self action X², expand about dphi/dtau=V. Canonical mode z=sqrt(3)*V*dphi.
V,U,H=s.symbols('V U H',positive=True)
local=((V+U/(s.sqrt(3)*V))**2-H**2/(3*V**2))**2/4
assert zero(local-(V**4/4+V**2*U/s.sqrt(3)+U**2/2-H**2/6+
           U*(U**2-H**2)/(3*s.sqrt(3)*V**2)+(U**2-H**2)**2/(36*V**4)))
print('canonical normalization, cubic and quartic coefficients PASS')
def test(name,expect,*conditions):
    sol=z.SolverFor('QF_NRA')
    sol.set(timeout=8000)
    sol.add(*conditions)
    result=sol.check()
    print(name,result)
    assert result==expect
    if result==z.sat:
        model=sol.model()
        assert all(z.is_true(model.eval(item,model_completion=True)) for item in conditions)

B,D,t,K,F,G,U,V,W,A,M=z.Reals('B D t K F G U V W A M')
aligned=[2+B+D>0,2+B-D>0]
test('aligned requires positive diagonal',z.unsat,*aligned,2+B<=0)
for side in (1,-1):
    # transverse t=(2+B)/(2|D|)>0
    test('transverse D sign '+str(side),z.unsat,*aligned,side*D>0,2*t*side*D==2+B,
         2+B-side*D*(1+2*t)>=0)
# D=0. Even dispersion determinant as a quadratic in W=omega².
test('parallel B nonzero constant term',z.unsat,2+B>0,B!=0,4*t==2+B,
     (4*t-2-B)**2-4*B**2*t**2>=0)
test('one negative squared root',z.unsat,K>0,F<0,A>=0,A**2==M*M-4*K*F,2*K*W==-M-A,W>=0)
# Decoupled sector S=(1+2g²) w² -4g h_parallel w +2h_parallel²-1.
test('real distinct speeds',z.unsat,U>0,U**2>=1+V**2,
     (4*U*V)**2-4*(1+2*U**2)*(2*V**2-1)<=0)
test('strictly inside light cone',z.unsat,U>0,U**2>=1+V**2,2*(U*W-V)**2==1-W**2,W**2>=1)
test('aligned-only B rival',z.sat,B==1,D==0,*aligned,2-B>=0,2+B+D>=0,
     2*t==0,2*G==2+B-D, K==G+2-B,G>0,K>G)
test('aligned-only D rival',z.sat,B==0,D==1,*aligned,2-B>=0,2+B+D>=0,
     2*t==0,2*G==2+B-D, K==G+2-B,G>0,K>G)
test('arbitrary homogeneous gradients fix only B+D',z.sat,B==1,D==0,B+D==1,B!=0)
test('old negative mode excluded by aligned test',z.unsat,*aligned,B==-2,D==2)
