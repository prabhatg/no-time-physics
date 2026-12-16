from z3 import Reals,SolverFor,unsat
p,q,m,e,u,x,y,v,w,a,b=Reals('p q m e u x y v w a b')
def no(label,*h):
    s=SolverFor('QF_NRA');s.add(*h)
    assert s.check()==unsat
    print(label,unsat)
no('back to back',p+q==0,p*x+q*x!=0)
no('shift equivalent',p*(x-y)+p*y!=p*x)
no('dilation',m>0,e>0,e**2==m*m+p*p,e*u==m,u*u*(m*m+p*p)!=m*m)
no('ratio tolerance',20<=21*a,21*a<=22,20<=21*b,21*b<=22,100*(a-b)**2>b*b)
no('rate-time scaling',x>0,y>0,v>0,(x*v)*(y/v)!=x*y)
no('switch',x>0,y>0,u>0,v>0,x*u==y*v,x*v*y*u!=x*x*u*u)
no('balance',u>0,v>0,w>0,(u*w)/(v*w)!=u/v)
no('stationary thermal',u>0,x>1,u*(x-1)==1,u/(1+2*u)!=1/(1+x))
