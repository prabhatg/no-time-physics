"""Conditional information for log scalar speed with local force nuisances."""
import os,sys
import numpy as np
sys.path.insert(0,os.path.abspath('force'))
os.chdir('force')
import torque as tr
from fractions import Fraction as F
def out(*args): print(*(f'{x:.9g}' if isinstance(x,float) else x for x in args))
def chi(w,k,t):
    return sum(F(1,1)/(1-w*a+k*b) for a,b in zip([F(1),F(1,4)],t))
for w,k in [(0,1),(F(1,2),0),(F(1,2),1)]:
    a,b=chi(w,k,[1,F(1,4)]),chi(w,k,[F(1,4),1])
    out('omega2 k2 reference swap',w,k,a,b)
    assert (a==b)==(w*k==0)
m=5.43157422
L=tr.hc/m
out('vacuum ratio m/E length um rho ratio',m/2.24,tr.hc/2.24,(m/2.24)**4)
M=2.435e27
out('R0/m2 at stated vacuum scale',4*(.00224**4)/M**2/(.001*m)**2)
f=tr.model(.00002,.5)
N=f(0)
g=tr.fit(N)[0][:,None]
def X(l):return N+f(1/l)/3
def gains(V):return (np.eye(3)[:,None,:]*V[:,:,None]).reshape(-1,3)
def calc(l,mode,precision=1,cal=1,step=.001):
    u=X(l)
    G=tr.fit(u)[0][:,None]
    shape=(3,95)
    V=gains(u)
    P=[0]*3
    if mode!='fixed':
        D=g*(f(0,.01)-f(0,-.01))/.02/cal
        V=np.c_[V,.7*D.ravel(),np.tile(np.eye(95),(3,1))*(D*tr.gs).reshape(-1,1)]
        P+=[1]*96
    if mode in ['soft','free']:
        C=(f(0,.1)-2*N+f(0,-.1))/.1**2
        ix=np.argsort(tr.gap)
        B=C/np.array([np.interp(72,tr.gap[ix],v[ix]) for v in C])[:,None]*.0054/cal
        V=np.c_[V,gains(B)]
        P+=[int(mode=='soft')]*3
    dv=G*(X(l*np.exp(step))-X(l*np.exp(-step)))/(2*step)
    da=G*f(1/l)
    R=np.c_[V,dv.ravel(),da.ravel()]*precision/tr.s.reshape(-1,1)
    R=np.vstack((R,np.c_[np.diag(P),np.zeros((len(P),2))]))
    def info(A,shift=0.):
        b=R[:,-2]+shift*R[:,-1]
        d=b-A@np.linalg.lstsq(A,b,rcond=None)[0]
        if shift:
            v=R[:,-2]-A@np.linalg.lstsq(A,R[:,-2],rcond=None)[0]
            return d@d-(d@v)**2/(v@v+1e12)
        return d@d
    return np.array([info(R[:,:-2]),info(np.delete(R,-2,axis=1)),info(R[:,:-2],-2/3)])
for mode in ['fixed','gap','soft','free']:
    for precision,cal in [(1,1),(6,10)]:
        a=calc(L,mode,precision,cal)
        b=calc(L,mode,precision,cal,.0005)
        assert np.allclose(a,b,rtol=1e-4)
        I=a.copy(); I[:2]/=1+a[:2]*1e-12
        out(mode,'precision calibration IlogSpeed_fixed floated fixed_vertex sigmas',precision,cal,*I,*I**(-.5))
for l in (tr.hc/5.55955686,tr.hc/5.33825623):
    out('band edge L soft IlogSpeed_fixed floated fixed_vertex',l,*calc(l,'soft'))

bounds=np.genfromtxt('../limits/lee.csv',delimiter=',',skip_header=1)
for l in [tr.hc/5.55955686,tr.hc/5.33825623]:
    out('range abs95 pos95',l,*[np.exp(np.interp(np.log(l),np.log(bounds[:,0]),np.log(bounds[:,j]))) for j in [4,3]])
