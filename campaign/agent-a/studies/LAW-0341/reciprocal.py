"""Independent reciprocal realization and oscillator-backreaction check."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from math import exp, sqrt, pi
import numpy as np
from scipy.special import roots_laguerre, exp1, erfcx
from scipy.integrate import quad

def continuum(s,M):
    z=s/2
    P=1+s/6
    A=1+M
    d=2*z+z*z-(3*z*z+z**3)*exp(z)*exp1(z) if s else 0.
    R=(1-d)/(A*(M+d))
    return np.array([[P*R,R],[R,1/(P*(M+d))]])

def compliance(s,M):
    def w(k):
        if k==0:return 4/sqrt(pi) if s==M==0 else 0.
        return 4/sqrt(pi)*k*k*exp(-k*k)*continuum(s+k*k,M)[0,0]
    v,e=quad(w,0.,12.,epsabs=1e-12,epsrel=1e-12)
    assert e<1e-10
    return v

def evaluate(N,M):
    A=1+M
    g=sqrt(6/A)
    a,w=roots_laguerre(N)
    v=sqrt(2/3)*a*(3-a)*np.sqrt(w)
    K=np.diag(np.r_[2*a,6.])
    K[:-1,-1]=K[-1,:-1]=-g*v
    L=np.zeros((N+1,2));L[:-1,0]=v/A;L[-1,1]=g
    eig,V=np.linalg.eigh(K)
    U=V.T@L
    err=[]
    def check(x):err.append(np.max(abs(x)))
    check(U.T@U-np.diag([4/A**2,6/A]))
    check(U[:,0]@(eig*U[:,1])+24/A**2)
    if M==0:
        check(eig[0])
        check(np.outer(U[0],U[0])-1.)
        eig[0]=0.
    else:assert eig[0]>0
    k=np.argmin(abs(eig-6))
    check(eig[k]-6)
    check(np.outer(U[k],U[k])-np.diag([0.,6/(A+2)]))
    # Explicit eigenvector valid without dividing by any node difference.
    dark=np.r_[-g*a*np.sqrt(w/6),1.]
    check(K@dark-6*dark)
    check(L[:,0]@dark)
    check(U[:,0]-(1-eig/6)*U[:,1])
    errors=[]
    for s in (.25,1,4,16):
        F=L.T@np.linalg.solve(s*np.eye(N+1)+K,L)
        check(F-F.T)
        check(F-U.T@(U/(s+eig[:,None])))
        errors.append(np.max(abs(F-continuum(s,M))))
    assert max(err)<1e-9
    print('N M lowest hidden-Y absolute-errors',N,M,'%.9g'%eig[0],
          '%.10g'%U[k,1]**2,*('%.10g'%e for e in errors))
    # The 3D Gaussian probe integral against each finite eigenstate is elementary.
    def chi(s):
        z=np.sqrt(s+eig)
        return (U[:,0]**2)@(2*(1-sqrt(pi)*z*erfcx(z)))
    return max(errors),chi(0),chi(1)

for M in (0,1,3):
    rows=[evaluate(n,M) for n in (3,4,8,16,32,64,128)]
    lo=rows[0][0]
    hi,chi0n,chi1n=rows[-1]
    assert hi<lo
    print('M',M,'128 passes 1e-4',hi<1e-4)
    chi0,chi1=compliance(0,M),compliance(1,M)
    print('M',M,'continuum C0 C1 finite128 C0 C1','%.11g'%chi0,'%.11g'%chi1,
          '%.11g'%chi0n,'%.11g'%chi1n)
    for coupling in (.25,1.):
        margin=1-coupling**2*chi0
        response=1/(2-coupling**2*chi1)
        if coupling==.25:assert margin>=.5
        if coupling==1 and M==0:assert margin<0
        print('M',M,'coupling',coupling,'margin response-at-s1 stable',
              '%.11g'%margin,'%.11g'%response,margin>0)
