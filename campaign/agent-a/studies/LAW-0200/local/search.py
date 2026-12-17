"""Exploration only. SLSQP with analytic derivatives, adjusted to K=8."""
import numpy as np
from itertools import combinations_with_replacement
from scipy.optimize import minimize
from functools import lru_cache
a=np.pi/8
import os
K=int(os.getenv("TERMS","8"))
kk=np.arange(1,K+1)**2
def make(M):
    t=np.pi*np.arange(M+1)/M
    x=t[:,None]*np.arange(1,K+1)
    return (1-np.cos(x))/a**2/kk,np.sin(x)/a/np.sqrt(kk)
F,D=make(32)
w=np.full(33,2.)
w[0]=w[-1]=1.
i,j,k=np.array(list(combinations_with_replacement(range(33),3))).T
weights=np.where(i==k,1,np.where((i==j)|(j==k),3,6))*w[i]*w[j]*w[k]
def angles(y):return np.r_[2-y[:-1].sum(),y[:-1]]
@lru_cache(maxsize=5)
def soft(t):
    y=np.array(t)
    z=angles(y)
    f=F@z
    g=D@z
    d=g*g
    x=np.maximum(.001,1+f[i]+f[j]+f[k])
    m=weights/(x*x*np.sqrt(x))
    u=d[i]+d[j]+d[k]
    v=(d[i]*d[j]+d[i]*d[k]+d[j]*d[k])*1.25/x
    C=m@u
    R=m@v/C
    # derivative of v-Ru at fixed ratio
    df=m*(2.5*R*u-3.5*v)/(x*C)
    dx=sum(np.bincount(a,df,minlength=33) for a in [i,j,k])
    dd=sum(np.bincount(a,m*(1.25*(u-d[a])/x-R)/C,minlength=33) for a in [i,j,k])
    h=dx@F+(dd*2*g)@D
    return R-1,np.r_[h[1:]-h[0],0.]
def search(start,N=32):
    P,Q=make(N)
    P=P[1:];Q=Q[1:]
    def bound(y):
        z=angles(y);m=y[-1]
        g=Q@z;f=P@z
        return np.r_[m*(1/3+f)-g*g/4,f]
    def dbound(y):
        z=angles(y);m=y[-1]
        g=Q@z;f=P@z
        h=np.vstack((m*P-(g/2)[:,None]*Q,P))
        return np.c_[h[:,1:]-h[:,0,None],np.r_[f+1/3,0*f]]
    y=np.r_[start[1:]*kk[1:],1.15]
    opt=minimize(lambda x:x[-1],y,jac=lambda x:np.eye(K)[-1],constraints=[
        dict(type='eq',fun=lambda x:soft(tuple(x))[0],jac=lambda x:soft(tuple(x))[1]),
        dict(type='ineq',fun=bound,jac=dbound)],method='SLSQP',options=dict(maxiter=200,ftol=1e-11))
    y=opt.x;z=angles(y)
    return opt.success,z/kk,y
def dense(c,N=65536):
    P,Q=make(N)
    f=P@(kk*c);g=Q@(kk*c)
    return f.min(),np.sqrt(np.max(g*g/(4*(1/3+f))))
if __name__=='__main__':
    starts=[np.eye(8)[i]*2/(i+1)**2 for i in range(8)]
    starts+=[np.array([0,-.75,.20,-.05,.01,-.004,.003,-.004])]
    for no,s in enumerate(starts):
        ok,c,y=search(s)
        r=soft(tuple(y))[0]+1
        print(no,ok,'c² %.10f v %.10f minF %.10f dense v %.10f'%(r,np.sqrt(y[-1]),*dense(c)),flush=True)
        print(' '.join('%.12f'%x for x in c),flush=True)
