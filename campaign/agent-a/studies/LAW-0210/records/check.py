from z3 import Reals,SolverFor,unsat
from sympy import symbols,simplify,cos,sin,diff,trigsimp
p,q,r,s,v,a,b,c,t,u,x,y=Reals("p q r s v a b c t u x y")
def verify(name,*args):
    z=SolverFor("QF_NRA");z.add(*args);assert z.check()==unsat;print(name,'unsat')
verify('two signs',u==p*x+a,v==p*x-a,p!=0,2*p*y==u+v,x!=y)
verify('delay',a==t-r-p,b==t+r+p,a+b!=2*t)
verify('Hellinger data processing',p>=0,q>=0,r>=0,s>=0,x>=0,y>=0,x*x==p*r,y*y==q*s,(p+q)*(r+s)<(x+y)**2)
verify('visibility',0<v,v<1,a>0,a<1,v*v*(1-a)>=1-v*v*a)
verify('lifetime shared optimum',p>0,q>0,c>0,(p*p+c)*(q*q+c)<c*(p+q)**2)
verify('pair ambiguity',p>=0,q>=0,p+q<=1, (p+q)**2>1)
verify('timeout',t>=0,t<=1,0<=p,p<=1,0<=q,q<=1,a==p+(1-p)*t,b==q+(1-q)*t,p<=q,a>b)
verify('finite visibility',0<r,r<=1,p>=0,q>=0,p+q==r,s>=0,t>=0,s<=1,t<=1,p*s+q*t>r)
p,z,V=symbols('p z V',positive=True)
P=[p,(1-p)*(1+V*cos(z))/2,(1-p)*(1-V*cos(z))/2]
def I(a,b):return simplify(sum(diff(q,a)*diff(q,b)/q for q in P))
assert simplify(I(p,p)-1/(p*(1-p)))==0 and I(z,p)==0
assert trigsimp(I(z,z)-(1-p)*V**2*sin(z)**2/(1-V**2*cos(z)**2))==0
print('exact Fisher reduction')
