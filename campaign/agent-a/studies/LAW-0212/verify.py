from forward import W,A,alpha,pi,pr
import z3 as z
import sympy as sym
from math import factorial
def check(label,*constraints,want=z.unsat):
 s=z.SolverFor("QF_NRA")
 s.add(*constraints)
 r=s.check()
 print(label,r)
 assert r==want
 if r==z.sat:print('witness',*(f'{v}={s.model()[v]}' for v in sorted(s.model(),key=str)))
a,b,x,y,t,d,u,v=z.Reals('a b x y t d u v')
check("mixed iteration sign",d!=0,(x-d*a)*(y+d*b)+d*(a*(2*y+d*b)-(2*x-d*a)*b)/2!=x*y)
check("one subtraction fails",x>=3.86,y<=3.39,t+x==0,t+y==0)
check("induced only",a>0,a*a>2,b>=0,b<=a,b+(a*a-b*b)/2<=1)
check("not universal below sqrt2",a>1,b>0,b<a,b+(a*a-b*b)/2<1,want=z.sat)
check("repulsion freedom",a==z.RealVal('1.702558'),b==z.RealVal('.917027'),d>=0,d<=1,b+(a*a-b*b)/2-d<1,want=z.sat)
check("small transfer filter",u>=0,u<=33,v>0,u*(v+33)>33*(v+u))
check("phase obstruction",a>0,a+x==0,-a+x==0)
# E'=E+kt and Q=k^2.
E,k,t=sym.symbols('E k t')
r=E+k*t
A0=((E+r)**2-k*k)/(4*E*r)
F=2-1/(E*r)-A0*t*t
assert sym.cancel(F-(2-t*t-(1-k*k*t*t*(1-t*t)/4)/(E*r)))==0
w,h=sym.symbols('w h')
anti=((sym.Rational(5,4)+h)*sym.log(1+4*w)-w)/4
assert sym.simplify(sym.diff(anti,w)-(1+h-w)/(1+4*w))==0
print('Exact angular and phase primitives')
for v in (A(3)/5,A(4)/5):
 phase=alpha*((A(5)/4+v*v)*(1+4*v*v).log()-v*v)/(4*v)
 assert 0<phase<A('.005')
 pr('speed, phase rad',v,phase)
I=pi*pi/2
a0=A(3)/5;theta=pi-2*(A(1)/2).atan()
J=(pi*pi-theta**2)/2
D=1+I/2;H=A(5)/2*(1+theta*theta.sin()+theta.cos()-a0*J)
fa=1+D/I
fb=(2*J-(D-H)/4)/I
a=alpha*pi*W*fa/4;b=alpha*pi*W*fb/4
assert 0<b<1<a<2 and a*a/2>A('1.449')
pr('untapered / tapered / taper-independent floor',a,b,a*a/2)
for name,x in [('parent',a),('six-half',A('1.615','.00021')),('six-drop',A('1.4583','.000076'))]:
 y=x*fb/fa
 assert x*x/2>1 and y<1
 total=y+(x*x-y*y)/2
 pr(name+' a b floor fourth required exact energy',x,y,x*x/2,total,total-1,(1-x)*(x-y).exp())
for n in range(1,9):
 pr('energy truncation '+str(n),1-sum(((i-1)*a+b)*(a-b)**(i-1)/factorial(i) for i in range(1,n+1)))
