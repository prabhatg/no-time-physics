"""Tensor rank, transverse shear blind mode, moment diagnostics and dyadic inequality."""
import sympy as s
from itertools import combinations
from flint import arb as A,ctx
import mpmath as mp
import z3 as z
ctx.prec=280
mp.mp.dps=64
x,r,t=s.symbols('x r t',positive=True)
p,y=s.symbols('p y',real=True)
H=(3-x*x)*s.sin(x)-3*x*s.cos(x)
F=15*H/x**5
assert s.simplify(s.integrate((1-r**2)*r*s.sin(x*r),(r,0,1))*s.Rational(15,2)/x-F)==0
print("normalized kernel",F)
print("small x",s.series(F,x,0,8))
assert s.limit(F,x,0)==1
a=3-x*x;b=3*x;c=3-4*x*x;d=6*x
D=s.expand(a*a+b*b);E=s.expand(c*c+d*d)
assert D==x**4+3*x*x+9
assert s.expand(16*D-E)==36*x*x+135
assert s.expand(2*a*b*c-(a*a-b*b)*d)==18*x**5
# Squared distance between (y+i p)^2 and normalized (a+i b)^2
X=D*(y*y-p*p)-(a*a-b*b)
Y=2*(D*y*p-a*b)
Z=X*X+Y*Y-4*D*(a*p-b*y)**2
assert s.rem(s.expand(Z),y*y+p*p-1,y)==0
assert s.expand((X*X+Y*Y)*E-(c*Y-d*X)**2-(d*Y+c*X)**2)==0
print("exact dyadic polynomial identities",D,E)
m=s.diag(-1,1,1,1)
unit=[s.eye(3)[:,i] for i in range(3)]
pairs=list(combinations(range(3),2))
vv=[s.zeros(3,1)]+[sg*u/2 for u in unit for sg in [1,-1]]+[(unit[i]+unit[j])/2 for i,j in pairs]
basis=[(i,i) for i in range(4)]+list(combinations(range(4),2))
def row(v):
    e=[s.Integer(1),*v]
    return [(1 if i==j else 2)*e[i]*e[j]/(1-v.dot(v)) for i,j in basis]
L=s.Matrix([row(v) for v in vv])
print("frame determinant",L.det(),"rank",L.rank(),"max inverse absolute row sum",max(sum(abs(v) for v in a) for a in L.inv().tolist()))
assert L.rank()==10
# Linearized Einstein tensor Fourier symbol, k along z
q=s.Matrix([0,0,0,x])
def G(h):
    k=m*q
    return s.simplify((x*x*h-q*(h*k).T-(h*k)*q.T+q*q.T*(m*h).trace()-m*(x*x*(m*h).trace()-k.dot(h*k)))/2)
h=s.zeros(4)
h[1,2]=h[2,1]=1
assert G(h)==x*x*h/2
assert G(s.eye(4))==s.diag(x*x,0,0,0)
assert (m*q).T*G(h)==s.zeros(1,4)
g=L*s.Matrix([G(h)[i,j] for i,j in basis])
assert all(v==0 for v in g[:-3]+g[-2:]) and g[-3]==x*x/2 and vv[-3][2]==0
print("unit shear residual projection",list(g))
def f(u):
    if u.is_zero():return A(1)
    return 15*((3-u*u)*u.sin()-3*u*u.cos())/u**5
for i in [0,1,3,6,10]:
    a=A(i)
    z0=mp.mpf('7.5')*mp.quad(lambda r:(r*r-r**4)*mp.sinc(i*r),[0,1])
    assert abs(mp.mpf(str(f(a).mid()).split(' ')[0].strip("[]"))-z0)<mp.mpf('1e-10')
    print('gain',i,f(a).str(13),f(2*a).str(13))
for j in [5,9,12,94]:
    a=A(j);b=A(j+1)
    assert f(a)*f(b)<0
    for i in range(160):
        h=(a+b)/2
        if f(h)*f(a)<0:b=h
        else:
            assert f(h)*f(b)<0
            a=h
    x0=a.union(b)
    M=135/(16*(x0**4+3*x0**2+9))
    assert f(x0).contains(0) and (f(2*x0)-M).contains(0)
    print('bracket',j,x0.str(16),'dyadic',f(2*x0).str(13),'inverse', (1/M).str(13))
def check(name,*cs,example=False):
    sol=z.SolverFor("QF_NRA")
    sol.set(timeout=10000)
    sol.add(*cs)
    res=sol.check()
    print(name,res)
    assert res==(z.sat if example else z.unsat)
u,v,d,e,m,k,h,j,t,a,b,c,w=z.Reals('u v d e m k h j t a b c w')
check("dyadic lower from projected square",d>0,t>0,m>=0,u>=0,v>=0,
      (d*v-18*t)**2<=64*d*d*u*u,d*(v+8*u)<18*t)
check("dyadic maximum bound",d>0,u>=0,v>=0,16*d*v+4*d*u>=135,4*d*v<27,4*d*u<27)
check("no common zero",d>0,u==0,v==0,16*d*v+4*d*u>=135)
check("first shell second-radius sign",d>0,d*v==18*k,k>0,v<=0)
check("two-radii injectivity",d>0,4*d*u+16*d*v>=135,k*u==0,k*v==0,k!=0)
check("two nonconformal radii",t>0,a+t==0,2*a+t==0)
check("empty-source normalization undetermined",a>0,b>0,a!=b,u==0,a*u==0,b*u==0,example=True)
check("two positive couplings",a>0,b>0,a!=b,a*u==1,b*v==1,u!=v,example=True)
check("zero area law",a==0,a*u==1)
