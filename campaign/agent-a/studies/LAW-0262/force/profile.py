from windows import *
import numpy as np
from scipy.integrate import quad
from math import log,sqrt,exp
x=np.array(rows,dtype=float)
xx=np.log(x[:,0])
def ll(y):
    mu,sd=[exp(np.interp(log(y),xx,np.log(x[:,k]))) for k in [3,4]]
    return (mu-1/6)/(3*sd**2)
def scale(n,u=75.5):return 197326.98045930245/u**2/sqrt(n)
def compare(n,u,S,kind):
    k=scale(n,u)
    low,high=(.8,1.75) if kind!='range' else (19/k,63/k)
    a=max(S,low)
    assert 18<low*k and 63.00001>=high*k and high>a
    fun=(lambda f:1.) if kind=='flat' else (lambda f:1/f)
    A=quad(fun,low,high)[0]
    R=quad(fun,a,high)[0]
    val=quad(lambda f:exp(ll(f*k))*fun(f),a,high,points=x[:,0]/k,epsabs=1e-12)[0]
    return val/A,val/R,R/A
def cert(n,u,S,N):
    # Arb rectangle bounds. Positive mu, sd monotone falling across every knot.
    k=h(n,A(u)); lower,upper=A(0),A(0)
    a,b=A(S),A('1.75')
    for i in range(N):
        left=a+(b-a)*i/N
        right=a+(b-a)*(i+1)/N
        m=chord(right*k,3).union(chord(left*k,3))
        s=chord(right*k,4).union(chord(left*k,4))
        term=((m-A(1)/6)/(3*s*s)).exp()*(right/left).log()
        lower+=term.lower();upper+=term.upper()
    return lower.union(upper)/(b/A('.8')).log()
print('S chiRoot prior B_2/1 joint_1 joint_2 B_2/1_given_pass PrS1 PrS2')
for S in (0.8,1.,1.5):
    for u in (75.,75.5,76.):
        for kind in ('log','flat','range'):
            a,b=[compare(i,u,S,kind) for i in (1,2)]
            print(S,u,kind,*['%.9g'%v for v in (b[0]/a[0],a[0],b[0],b[1]/a[1],a[2],b[2])])
            if kind=='log' and u==75.5:
                A1,A2=[cert(i,str(u),str(S),1500) for i in (1,2)]
                assert A1.contains(a[0]) and A2.contains(b[0])
                fmt('log interval ratio',A2/A1)
print('f9 n lambda lnRatio')
for f in (.8,1,1.25,1.4,1.5,float(f0),1.56,1.68,1.75):
    for n in (1,2):
        y=scale(n)*f
        print('%.9g'%f,n,'%.8g'%y,'%.8g'%ll(y))
for f in (.8,1.,1.5,1.75):
    assert abs(ll(scale(1)*f)-ll(scale(2)*f*sqrt(2)))<1e-12
print('common range gives identical likelihood at matched f')
