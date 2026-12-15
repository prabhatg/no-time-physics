"""Analytic Euclidean Wilson vacuum polarization with midpoint transverse momentum."""
import numpy as np
def response(m,n):
    a,b=np.polynomial.legendre.leggauss(n)
    h=np.arcsinh(np.pi/m)
    x=m*np.sinh((a+1)*h/2)
    wt=m*np.cosh((a+1)*h/2)*b*h/(2*np.pi)
    sy,sz,st=np.meshgrid(*(np.sin(x),)*3,indexing='ij',sparse=True)
    cy,cz,ct=np.meshgrid(*(np.cos(x),)*3,indexing='ij',sparse=True)
    w=wt[:,None,None]*wt[None,:,None]*wt[None,None,:]
    ans=np.zeros(4)
    for s,c,d in zip(np.sin(x),np.cos(x),wt):
        B=m+4-c-cz-ct
        M=B-cy
        G=s*s+sz*sz+st*st
        R=G+sy*sy+M*M
        p=s*(c+M)
        u=2*p*p-R
        K0=4*(u/R**2-(-s*s+M*c)/R)
        # h=q/2, R(y±h)=R±2 B sy h + B cy h²
        F=B*cy
        v=2*(p*s*cy-s*s*sy*sy)-(F-2)
        der=(v-u*(2*R*F-4*B**2*sy**2)/R**2)/R**2
        ans[0]+=d*np.sum(w*K0)
        ans[1]+=d*np.sum(w*der)
        for j,q in enumerate([m/4,m/8]):
            ch,sh=np.cos(q/2),np.sin(q/2)
            T=B-cy*ch
            U=2*s*s*((c+T)**2-(sy*sh)**2)-(G+sy**2-sh**2+T**2-(sy*sh)**2)
            D=(R+2*B*cy*(1-ch))**2-(2*B*sy*sh)**2
            ans[j+2]+=d*np.sum(w*(U/D-u/R**2))/sh**2
    return ans
if __name__=='__main__':
    for m in [.4,.2,.1,.05,.01]:
        for n in ([16,24,36] if m==.1 else [20,32]):
            u,v,f,g=response(m,n)
            beta=1/(np.cosh(8*np.arcsinh(m/2))-1)
            print(m,n,'K0 %.3g fermion %.11f q1 %.9f q2 %.9f extrap %.9f face %.9g inverse-alpha %.8f'%(u,v,f,g,(4*g-f)/3,beta,4*np.pi*(v+beta)))
