import numpy as np
from breaking import lam,diff
from scipy.optimize import brentq

# Matrix orientation rows antiholomorphic, columns holomorphic.
def V(q,a,w,k=1):
    z=(q[:6]+1j*q[6:12])/np.sqrt(2)
    t,x=z[:3],z[3:]
    u=complex(*q[12:])/np.sqrt(6)
    Y=1+2*u.real
    Z=Y**(-a)
    r=np.vdot(z,z).real
    K=-3*np.log(Y)-k*abs(u)**4+Z*r
    W=w+sum(lam*x*np.sinh(t))
    G=np.eye(7,dtype=complex)*Z
    G[6,6]=(3+a*(a+1)*Z*r)/Y**2-4*k*abs(u)**2
    G[:6,6]=-a*Z*z/Y
    G[6,:6]=G[:6,6].conj()
    d=np.r_[x*lam*np.cosh(t),lam*np.sinh(t),0]+W*np.r_[Z*z.conj(),-(3+a*Z*r)/Y-2*k*abs(u)**2*u.conjugate()]
    return np.exp(K)*((d@np.linalg.solve(G,d.conj())).real-3*abs(W)**2)
def predicted(w,b,h):
    return np.sort(np.repeat(np.r_[h*w*w,lam**2+b*w*w-2*b*w*lam,lam**2+b*w*w+2*b*w*lam],2))
def traces(w,b,h):
    s=predicted(w,b,h)/w**2
    return [sum(s**n)-4*sum((lam/w)**(2*n))-4 for n in (1,2)]
if __name__=="__main__":
    for a in (0,.5,1):
        for w in (1,10):
            f=lambda q:V(q,a,w)
            r,t=[diff(f,h,14) for h in (.002,.001)]
            err=max(abs(((4*t-r)/3)[15:]-predicted(w,1-a,4/3)))
            print('a w max gap error',a,w,err)
            assert err<.001
    w=2.435e9
    limit=.01*min(lam**2)/(w*w+2*w*min(lam))
    b=brentq(lambda b:traces(w,b,2-6*b)[1],0,1/3,xtol=1e-15)
    for j in (0.,limit,b):
        h=2-6*j
        print('b h kappa traces',j,h,.75*h,traces(w,j,h),'smallest scalar in GeV',1000*np.sqrt(predicted(w,j,h)[0])/w)
        assert max(abs(np.array(traces(w,j,h))-[12*j+2*h-4,
            8*j*(1+2*j)*sum(lam**2)/w**2+12*j*j+2*h*h-4]))<1.e-12
    # Compare direct log-weighted moments with both lower traces canceled.
    h=2-6*b
    g=lambda x:x**2*np.log(x)
    print('finite log moment in units of m32^4',sum(g(predicted(w,b,h)/w**2))-4*sum(g((lam/w)**2)))
