"""Inductive inequalities for ancestry growth, an exact 512-step bound and controls."""
import z3 as z
U,S=0,0
def check(name,*args,expect=z.unsat):
    global U,S
    s=z.SolverFor("QF_NRA")
    s.add(*args)
    res=s.check()
    print(name,res)
    assert res==expect
    U+=int(res==z.unsat)
    S+=int(res==z.sat)
x,y,p,a,b,t,r,h,q,u,m,k=z.Reals("x y p a b t r h q u m k")
def g(x,p):return (1-p)*x+p*x*x
def unit(x):return z.And(0<=x,x<=1)
P=z.And(p>=z.Q(1,20),p<=1)
check('pgf envelope',unit(x),unit(y),x<=y,P,g(x,p)>g(y,z.Q(1,20)))
check('pgf invariant',unit(x),unit(p),z.Not(unit(g(x,p))))
check('escape one',unit(x),x>=z.Q(1,2),P,40*(1-g(x,p))<41*(1-x))
check('contract zero',unit(x),x<=z.Q(1,2),P,40*g(x,p)>39*x)
check('strict contraction',0<x,x<1,0<p,p<=1,g(x,p)>=x)
check('line control',0<x,x<1,g(x,0)==x,expect=z.sat)
check('ball implication',r>=1,0<a,a<=x,x<=(r+1)*a,b<=y,y<=16*x,b>16*(r+1)*a)
# Check a rational super-solution with integer scale using one disjunction
M=10**24
K=513*16
v=(M*K+K)//(K+1)
errors=[z.IntVal(v)*(K+1)<M*K]
for _ in range(512):
    w=(19*M*v+v*v+20*M-1)//(20*M)
    errors.extend([20*M*z.IntVal(w)<19*M*v+v*v,z.IntVal(w)>M])
    v=w
errors.append(3*z.IntVal(v)*10**10>=1539*M)
check('all 512 upper steps and tail',z.Or(*errors))
print("tail numerator with denominator 10^24",3*v)
check('fork witness',t>0,r>=0,r>t,r*r<=t*t)
check('crossing',t>=1,t<=2,(x+1)**2+y*y<=(t-1)**2,(x-1)**2+y*y<=(t-1)**2,z.Or(t!=2,x!=0,y!=0))
check('upper control',t==z.Q(5,2),x==0,y==1,(x+1)**2+y*y<=(t-1)**2,(x-1)**2+y*y<=(t-1)**2,y*y>(t-2)**2,expect=z.sat)
check('commuting axes',k!=0,k*k==0)
check('ordered probe',q==z.Q(1,2),4*q*q*(1-q*q)!=z.Q(3,4))
check('positive gain',3*u==x+y+p,x<=a,y<=b,p<=m,a+b+m==1,3*u>1)
check('threshold loss',0<=q,q<=h,h<=1,(h-q)**2>h*(1-q)**2)
check('boost margin',u>=1,2*r*u==u*u+1,2*t*u==u*u-1,(r-t)**2*u*(u*u+1)!=2*r)
check('invariant',u>=1,2*r*u==u*u+1,2*t*u==u*u-1,r*r-t*t!=1)
check('greater boost',u>1,2*u*(u*u+1)<=4)
check('endpoint clock',a>0,2*a==4*a)
check('count clock control',a>0,2*a!=4*a,expect=z.sat)
print('UNSAT',int(U),'SAT',int(S))
