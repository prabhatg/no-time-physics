import z3 as z
from sympy import symbols,atan,diff,simplify
h,x,c,y,u,t,p,w=z.Reals('h x c y u t p w')
def no(label,*expr):
 s=z.SolverFor('QF_NRA');s.set(timeout=10000)
 s.add(*expr);q=s.check();print(label,q,flush=True)
 assert q==z.unsat
no('weighted Schur',x>0,y>0,2*h*w*x*y>h**2*y**2+w**2*x**2)
no('kinetic',p>=0,t>=0,t*t==1+p*p,2*(t-1)*(1+p*p/4)<p*p)
no('kinetic expansion',p>=0,t>=0,t*t==1+p*p,2*(t-1)<p*p-p**4/4)
no('split moment',p>0,t>=0,t<=p*p, 2*p*p<t+p*p)
a=z.RealVal(1)/z.RealVal('137.036')
v=a*a/4
pi=z.RealVal('3.141593')
mid=z.RealVal('.0002')+2*a*z.RealVal('.19')
f=lambda x:z.RealVal(str(x))
y=v+p**2
no('Cauchy',x>=0,x**2<=f(173.472)*f(.0002), x>=f(.19))
no('lowest',p>=0,p<=f(.014),
   (p*p-p**4/4+f(1.01)*v)*(1+2*y) < y+(4+mid)*y*y)
for lo,hi in [(.014,.1),(.1,1),(1,10)]:
 no('middle '+str(lo),p>=f(lo),p<=f(hi),
     (1+2*y)*p < (p+(mid*p+pi*a)*y)*(1+p*p/4))
no('ultraviolet kinetic',p>=10,4*(p-1)*p**2<(4*p-f(4.01))*y)
no('transitional',p>=10,p<=2*10**6, 2+2*a*p*(3*pi/2+174*p/10**11)>4*p-f(4.01))
no('ultraviolet',p>=2*10**6,f(174.472)*(1+pi*a*p)>4*p-f(4.01))
p,k,t=symbols('p k t',positive=True)
assert simplify(-diff(atan(p/(k+t))/p,k)/(2*k)-1/(2*k*(p**2+(k+t)**2)))==0
print('differentiated convolution exact')
