import numpy as np
from scipy.integrate import quad
from scipy.special import comb
from collections import defaultdict
from math import pi,sqrt,exp,log
import sys
def scale(d,n,e):
    return 2. if d==2 else 4/sqrt(6)*sqrt(2*pi/(3*n*e))
def kernel(d,k,e):
    c=[2,-4,2] if d==2 else [1,-9,16,-8]
    return sum(v*comb(k,j)*e**j*(1-e)**np.maximum(k-j,0.) for j,v in enumerate(c))
def score(d,n,e,N,T2,K,C,E,I):
    F=kernel(d,K,e)
    val=e*N-e**2*(F@C)
    # k times the expected insertion difference on k−1 variables is F'(e)
    A=kernel(d,np.maximum(K-1,0),e)
    step=(F-A)/e
    aux=4*(e*T2-e**2*(F@E+e*(step@I)))
    uniform=4*(e*N-e**2*(F@(2*C)+e*step@(K*C)))
    return scale(d,n,e)*np.array([val,aux,uniform])
def exact(d,n,e,kind):
    x=n*e
    if d==2:return [2*(1-(exp(-x) if kind=='poisson' else (1-e)**n))]
    def f(t):return exp(-x*t*t) if kind=='poisson' else (1-e*t*t)**(n-2)
    def g(t):return 2*t-12*t*t+(6-12*log(t))*t**3+4*t**4
    def h(t):return 2*t/15-3*t*t-(54+144*log(t)/5)*t**3+(158/3-36*log(t))*t**4+16*t**5/5+t**6
    def integ(fun):
        v,err=quad(fun,0,1,epsabs=1e-15,epsrel=1e-13,limit=200)
        assert err*x*x*scale(d,n,e)<1e-7
        return v
    a=scale(d,n,e)
    if kind=='fixed':return [a*(x-e*e*n*(n-1)*integ(lambda t:g(t)*f(t)))]
    return [a*(x-x*x*integ(lambda t:g(t)*f(t))),
        4*a*(x/15-x*x*integ(lambda t:h(t)*f(t))),
        4*a*(x-x*x*integ(lambda t:(2-x*t*t)*g(t)*f(t)))]
if __name__=='__main__':
    data=defaultdict(list)
    with open(sys.argv[1]) as hist, open(sys.argv[2],'w') as out:
        for line in hist:
            d,kind,n,rep,N,T2,*bins=line.split()
            d,n,N=map(int,(d,n,N))
            k,c,p,i=np.array([[float(q) for q in a.split(':')] for a in bins]).T
            m=3 if d==4 and kind=='poisson' else 1
            for code,e in enumerate([1.,.25,.0625,1/sqrt(n),16/n]):
                z=score(d,n,e,N,float(T2),k,c,p,i)[:m]
                data[d,kind,n,code,e].append(z)
                print(d,kind,n,rep,N,code,*('%.10g'%y for y in z),file=out)
    print('dim kind n code retention target observable mean sd se expectation z discrepancy vs joint normalized_sd')
    for (d,kind,n,code,e),a in data.items():
        if kind=='grid':
            print(d,kind,n,code,'%.9g'%a[0][0]);continue
        for j,target in enumerate(exact(d,n,e,kind)):
            y=np.array(a)[:,j];sd=y.std(ddof=1);se=sd/sqrt(len(y));mu=y.mean()
            joint=(2 if d==2 else 4*pi)*(2 if j==2 else 1)
            print(d,kind,n,code,'%.7g %.7g'%(e,e*n),['flat','curvature','uniform'][j],*('%.8g'%x for x in [mu,sd,se,target,(mu-target)/se,mu/joint-1,sd/joint]))
