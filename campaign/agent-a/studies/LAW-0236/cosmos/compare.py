from quartic import *
import sympy as s
t,P,D,A,C,a,n,B,w=s.symbols('t P D A C a n B w',positive=True)
N=n*(1+t*A)
h=1+t*C
l=a*(1+t*(P+D)+t*t*(P+D)**2/2)
x=a*(1+t*P+t*t*P*P/2)
# det(S-I) of the time/radial block, multiplied by N*l
J=N*l+h*B-s.sqrt((h*l+N*B)**2-(t*w*B*l)**2)
X=B-a
test=s.diff((B-x)**2*J,t,2).subs(t,0)/2
expect=-X**2*a*(C-n*A)*(3*P+D)+(1-n)*(X*a*a*(3*P*P+2*P*D)-X**2*a/2*(3*P*P+2*P*D+D*D))+X**2*a*B**2*w*w/(2*(1+n*B/a))
assert s.cancel(test-expect)==0
print('exact quartic Hessian passed')
grid=['.01','.1','1','2','4','8','16','32','64','128','256','512','768']
for E in grid:
    vals=[trial(E,4,q)[2] for q in ('.0001','100000')]
    print('grid',E,fmt(vals))
for q,qa,l,r in [('.0001','.001',512,768),('.001','.0001',512,768),('100000','10000',2,4),('10000','100000',2,4)]:
    for _ in range(14):
        t=(l+r)/2
        if trial(t,4,q)[2]>0:l=t
        else:r=t
    for e,sign in [(l,1),(r,-1)]:
        for m.dps,h,k in [(95,'1e-20',q),(110,'1e-23',q),(95,'1e-20',qa)]:
            d=trial(e,4,k,step=h)
            print('resolution',e,m.dps,k,fmt(d))
            if k==q:assert sign*d[2]>0
            elif sign*d[2]<0:print('cross-resolution sign failure',q,k,e)
        m.dps=95
for kap in [0,4]:
    E=z('10.36560')
    F=E*p/(EL+ER)
    B,H,_,_,C=bg(-m.log(F)/4,m.dps,kap)
    for q in [10,100,1000,10000,100000]:
        K,V,J,dK,Y=system(F,z(q),kap)
        A=m.zeros(8)
        A[:4,4:]=m.eye(4)
        A[4:,:4]=-K**-1*Y/q**2
        A[4:,4:]=-K**-1*(J+dK)/q
        lam=max(m.eig(A,left=False,right=False),key=m.re)
        print('frozen',kap,q,fmt([m.re(lam),abs(m.im(lam)) if abs(m.im(lam))>z("1e-45") else 0,q*m.re(lam)/H]))
