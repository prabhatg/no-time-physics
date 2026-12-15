from z3 import Reals,Solver,unsat,sat
a,b,c,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c p q r s t u v w x y z')
def gate(label,*args,want=unsat):
    solver=Solver()
    solver.add(*args);solver.set(timeout=5000)
    result=solver.check()
    print(label,result)
    assert result==want
# r=e^-gap and s=r^(N-1)
D=[r>=0,r<=1,s>=0,s<=1]
F=r+s-r*s
gate('survival',*D,F>1)
gate('density',*D,a>=1,r+a*s-(a+1)*r*s<0)
gate('match',*D,p*(F+r*s)!=p*(r+s))
gate('work',*D,s<=r,F-r*s<r-s)
gate('passive-shell',a>=0,b>=0,c>=0,p>=q,(p-q)*(a+b)*c<0)
gate('tail',*D,a>=0,q>=0,q*r<=a,q*r*s>a)
gate('cross-PSD',a>=0,b>=0,c>=0,x*x<=a*b,2*x>a+b)
gate('secants',a>=0,b>=0,p>=0,q>=0,(a+b)*(a*p*p+b*q*q)<(a*p+b*q)**2)
gate('records',a>=0,b>=0,x*x==a*b,p>=0,p<=1,q>=-p,q<=p,s>=0,s<=1,2*q*s*x>p*(a+b))
gate('swap',s*s==1,s*s*a!=a)
gate('tagged',a+b==0,a==b,a!=0)
gate('sector',p*p+q*q<0)
gate('zero-harmonic',x>0,y>0,z>0,w>0,a==(x+y+z+w)/4,a*a<=0)
gate('wrong-statistics',a>0,a<1/2,b==a*a/(a*a+(1-a)**2),b!=a,want=sat)
gate('battery-rival',r>0,r<1,s>0,s<1,p>0,p*(r+r*s)!=p*(r+s),want=sat)
