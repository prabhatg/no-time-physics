import z3 as Z,sympy as S
a,b,t,u,h,v,w,x,y,z,f,n,p=Z.Reals('a b t u h v w x y z f n p')
def check(label,*r):
 g=Z.SolverFor('QF_NRA');g.add(*r)
 assert g.check()==Z.unsat,label
 print(label,'unsat')
check('upper plane inverse',y>0,t>0,v*((t+x)**2+y**2)==y*t,v<=0)
check('gap slope',t>0,a>0,x!=t,y*(x-t)**2==t*a,y<=0)
check('pole positivity',a<0,a*b==-1,b<=0)
check('cut density',a>0,v*(a*a+b*b)==a,v<=0)
check('soft versus contact',a>0,b>0,x*a==1,y*(a+b)==1,x<=y)
check('no pole below first threshold if endpoint positive',a>0,b>0,x>0,f>=0,b==a+f*x,b<=0)
check('phase upper',t>=0,u>=0,v>=0,v*v==t*u,n>=t+u+2*v,
    (n-t-u)**2-4*t*u>n*(n-4*v))
check('phase maximum',0<=x,x<=1, x**4*(1-x)**3*7**7>4**4*3**3)
check('open triangle',x>=0,y>=0,x+y<=1,t>=0,u>=0,n>=t+u,x>=y,
    n*x*y+(1-x-y)*(t*x+u*y)>n*x*(1-x))
check('contact depletion',a>0,b>0,a<=b,x>=0,v*(a+x)==1,w*(b+x)==1,v<w)
q,t,a,b,r,s,w,h,x=S.symbols('q t a b r s w h x')
def eq(g):assert S.cancel(g)==0
D=1/(q+a)+w/(q+b)
R=(b+w*a)/(1+w)
C=(a+w*b)/(1+w)**2
B=w*(b-a)**2/(1+w)**3
eq(1/D-q/(1+w)-C+B/(q+R))
eq((q/(t+q)-s/(t+s))/(q-s)-t/((t+q)*(t+s)))
eq((1-a/t)/(t-s)-(1-a/s)/(t-s)-a/(t*s))
eq(1/(x-q)-1/x-q/(x*(x-q)))
print('Schur, insertion and beta recursion exact')
