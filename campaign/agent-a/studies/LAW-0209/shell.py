from z3 import *
a,t,x,d,j,b,y,w,h,g,q,s,m,p,n,k=Reals('a t x d j b y w h g q s m p n k')
def chk(name,*expr):
 z=SolverFor('QF_NRA');z.add(*expr);assert z.check()==unsat;print(name,'unsat')
chk('thin band',t>=a,a>0,x>=0,b>=0,t*b*b==x,b*b*a>x)
chk('thick band',a>0,t<=2*a,t>0,b>0,t*b*b==x,x>d,d>0,2*b*d>4*a*b**3)
chk('stress integral',t>=a,t<=2*a,a>0,b>=0,b*b*t==x,b*b> x/a)
chk('common filter',h>0,t>=h,b>0,b*b>=1/2,2*b>24*b**3/6)
chk('UV growth',a>=1,g>0,b>=0,t>=a,t<=2*a,x>=0,b*b*t==x,2*b*b*a<x)
chk('mass ceiling',b>0,s>0,h>0,m>=0,m<=b,s*m>h,s*b<=h)
chk('concavity',y>0,s>0,n==(2+(2+s)*(1-y)),n>0,k*n*n*n==4*(4+s)*(2+s),k<=0)
chk('threshold',h>0,a>=0,t>=0,x>=0,4*t+10*x<6,2*t+3*x>=2,4*t<=1)
chk("finite density threshold",t>=0,4*t+10*x<2,2*t+3*x>=2,4*t<=7)
print('Dyadic exponents, unit groups. Stress exponent n+5p/2-3/2, current n+3p/2-1/2')
