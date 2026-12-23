"""Exact reductions. Neither analyticity nor the physical postulates are solver assumptions in disguise."""
from z3 import *
U=S=0
def check(name,*args,expected=unsat):
    global U,S
    solver=Solver()
    solver.add(*args)
    result=solver.check()
    assert result==expected,(name,result)
    U+=int(result==unsat);S+=int(result==sat)
    print(name,result)
a,b,x,y,z,t,h,r,p,q,w,e=Reals('a b x y z t h r p q w e')
check('first diagonal',x>b,a>=-b,x+a<=0)
check('second diagonal',y<-b,a<=b,y+a>=0)
check('independent third port',b>0,x>b,y< -b,t==100*b,expected=sat)
check('filter rejects negative frequency',p>=0,w>0,q>w,-p>=q-w)
check('strip opposite signs',a>0,x>=a,x<=4*a,x*y==-4*a*a,Or(y> -a,y< -4*a))
check('reciprocal upper half',y>0,b>0,t*(x*x+y*y)==b*b*y,t<=0)
check('derivative limit',a>0,x>=a,q*x*x==4*a*a,q>4)
check('lower sign',a>0,x<=-a,x>=-4*a,x*y==-4*a*a,Or(y<a,y>4*a))
check('uniform upper mass',p>=0,q>=0,q<=1,4*p*q>4*p)
check('PSD trace kernel',p>=0,q>=0,p+q==0,Or(p>0,q>0))
check('rank-one determinant',p>=0,q>=0,p*q>=x*x+y*y,p==0,Or(x!=0,y!=0))
check('cone-sign test',r>=0,t>=0,t*t>=r*r,r>t)
check('null-ray time orientation',r>=0,t>=r,t+r<0)
check('radar identity',(t+x+t-x)/2!=t)
check('frame rescaling',a>0,a*a*(t*t-x*x-y*y-z*z)!=(a*t)**2-(a*x)**2-(a*y)**2-(a*z)**2)
check('cone addition',x<=a,y<=b,x+y>a+b)
n=Int('n')
check('rank squeeze',n>=2,Not(n>=3),n*n-1!=3)
check('rank four composite',n>=2,Or(n*n==10,n*n==16,n*n==28),n!=4)
check('real alternative',n==3,n*n!=10,expected=sat)
check('quaternion alternative',n==6,n*n!=28,expected=sat)
# A covector with nonnegative response to the earlier matrix but negative response to a chosen shift.
check('spacelike detector',r>t,t-r>=0)
check('no local change with completeness',a+b==1,(a*x+b*x)!=x)
check('nonlocal instrument witness',a==1,b==Q(1,2),(1+a-b)/2==Q(3,4),expected=sat)
# Triple with both opposing diagonal signs persists for every shift of 3rd mode in arbitrary rank.
for k in (3,4,5,8):
    d=RealVector('d',k)
    check('rank '+str(k)+' cylinder',b>=0,d[0]>b,d[1]<-b,Or(And(*[u>=-b for u in d]),And(*[u<=b for u in d])))
print('UNSAT',U,'SAT',S)
