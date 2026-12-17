from math import sqrt, exp
from itertools import combinations
import numpy as np
GM=.005*.15/(4*160)
mu=np.array([1e-10]*4+[2])*GM
arms=.05
def field(R,site):
    f,d=1.,0.
    for pole,coef in [(13.1779289617,site*57.7746650376),(13.4100382829,56.7746650376)] if site else []:
        z=sqrt(pole)*R
        f+=4/3*coef*(1+z)*exp(-z)
        d-=4/3*coef*z*z*exp(-z)
    return f,d
def solve(T,site,n):
    y=np.array([[-.025,0],[.025,0],[0,-.025],[0,.025],[0.,1.]])
    def step(Y):
        x=Y[:5]
        a=np.zeros_like(x)
        for i,j in combinations(range(5),2):
            r=x[j]-x[i]
            R=sqrt(r@r)
            k=field(R,site if j==4 else abs(site))[0]*r/R**3
            a[i]+=mu[j]*k
            a[j]-=mu[i]*k
        return np.vstack((Y[5:],a))
    Y=np.vstack((y,y*0))
    h=T/n
    for _ in range(n):
        a=step(Y)
        b=step(Y+h*a/2)
        c=step(Y+h*b/2)
        d=step(Y+h*c)
        Y+=h*(a+2*b+2*c+d)/6
    assert np.linalg.norm(mu@Y[5:])<1e-29
    return np.array([np.linalg.norm(Y[i]-Y[i+1])-arms for i in (0,2)])
print("site T ideal numerical ratio transverse radial refinement error free-packet SNR (1e-12,1e-24,1e-30)")
for site in (1,-1,0):
    f,d=field(1.,site)
    for T in [4,8]:
        s=solve(T,site,128)
        delta=max(abs(s-solve(T,site,64)))
        print(site,T,*[f'{v:.10g}' for v in [2-d/f,-s[1]/s[0],*s,delta,*(min(abs(s))/sqrt(T*G/mu[0]) for G in (1e-12,1e-24,1e-30))]])
