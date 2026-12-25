from z3 import *
from math import comb
ns=nu=0
def check(title,formula,desired=unsat):
    global ns,nu
    s=Solver()
    s.set(timeout=15000)
    s.add(*formula)
    result=s.check()
    assert result==desired,(title,result)
    print(title,result)
    if result==sat:
        ns+=1
        m=s.model()
        assert all(is_true(m.eval(f,model_completion=True)) for f in s.assertions())
    else: nu+=1

# Spectral weights after the analytic sign argument.
for d in range(1,17):
    w=[Real("p%d"%j) for j in range(d+1)]
    c=[Sum(w)==1]+[a>=0 for a in w]+[Sum([(-1)**j*j**k*w[j] for j in range(d+1)])==0 for k in range(d)]
    check("D%d-grid"%d,c,sat)
    check("D%d-other"%d,c+[Or([2**d*w[j]!=comb(d,j) for j in range(d+1)])])
    check("D%d-no-top"%d,c+[w[-1]==0])
# Clock support one gap, unit trace, complex coherence.
x,y,a,b=Reals("x y a b")
rho=[x>=0,y>=0,x+y==1,a*a+b*b<=x*y]
check("contrast over half",rho+[4*(a*a+b*b)>1])
check("optimal clock",rho+[2*a==1],sat)
# For M=2 and M=3, four central contrasts against exact phase thresholds.
for j,r in enumerate([722,765,770,830]):
    for k,maxsq in [(2,Q(1,2)),(3,(3+Sqrt(5))/8)]:
        check("contrast %d M=%d"%(r,k),[a==Q(r,1000),a*a<=maxsq],
              sat if k==3 and j<3 else unsat)
# Five positive lifted quintet phases in units of pi.
l=[Int("n%d"%i) for i in range(5)]
u=Real("action")
c=[n>=0 for n in l]+[Sum([2*n+1 for n in l])==3*u]
check("shorter positive phase sum",c+[3*u<5])
check("sharp sum",c+[3*u==5],sat)
check("windings at equality",c+[3*u==5,Sum(l)>0])
# Quintet representation trace constraints from the cubic axis choice.
s,r,t,v=Reals("s r t v")
p=(5-2*s)/75
c=[s*s==5,s>0,r>0,r<t,t<v,r+t+v==1,r*t+t*v+v*r==Q(1,5),r*t*v==p]
check("axis roots",c,sat)
check("fourth moment",c+[5*(r*r+t*t+v*v)!=3])
co=-(1+s)/4
A=1-co
B=1-co**2
def trace(co):
    return 3*co**2+2*co*(1-co)+Q(3,5)*(1-co)**2
t2=3*co**4+4*co**3*A+Q(18,5)*co**2*A**2+4*co*A**3*(Q(2,5)+3*p)+Q(9,25)*A**4-12*A*A*B*p+Q(6,5)*B**2
check("two traces and square",[s*s==5,s>0,Or(trace(co)!=1,trace(2*co**2-1)!=1,t2!=1)])
# Three complex path amplitudes can cancel but cannot survive all sign masks at zero.
r=Reals("r0 r1 r2")
j=Reals("j0 j1 j2")
intensity=Sum([q*q for q in r+j])
check("short-path cancellation",[Sum(r)==0,Sum(j)==0,intensity==1],sat)
check("independent signs isolate paths",[intensity==1]+[Sum([q[i]*(-1)**((mask>>i)&1) for i in range(3)])==0 for q in (r,j) for mask in range(8)])
print("total sat",ns,"unsat",nu)
