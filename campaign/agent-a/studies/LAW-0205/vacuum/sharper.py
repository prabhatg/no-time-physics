import z3 as z
from sympy import symbols,expand,diff,Rational
from guards import S,D
def no(label,*args):
    s=z.SolverFor("QF_NRA")
    s.set(timeout=15000)
    s.add(*args)
    v=s.check()
    print(label,v,flush=True)
    assert v==z.unsat

r,q,p,t,h,d,f,g,j,k,a,b,c=z.Reals("r q p t h d f g j k a b c")
assume=[1>=r,r>q,q>=p,p>=0,r*r-q*q>=q*q-p*p]
no('spacing',*assume,2*(q-p)>5*(r-q))
no('Dirac current quotient',*assume,3-q*q-q*p-p*p>4*(3-r*r-r*q-q*q))
no('product bound',f>0,g>=0,j>=0,k>=0,2*g<=5*f,k<=4*j,g*k>10*f*j)
no('positive refined cut',f>0,g>=0,h>=0,g<=10*f,c*10<11,a>0,
   f+(1-c)*g+a*h<=0)
no('profile',t>0,t<1,t-t*t>1-t)
no('tail sign',a==1+b-c,b>=0,10*c<11,a-b/2+c/4<=0)
u=symbols('u')
# Asymptotic Taylor coefficients in u = 4x/t, at u=0
for s,d in zip(S,D):
    beta=(1-u)**Rational(1,2)
    assert diff((s*beta**5+d*beta**3*(5-2*beta**2))/30,u).subs(u,0)==-Rational(s+d,12)
print('exact stress cut tail')
