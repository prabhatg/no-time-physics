"""Exact small-external-momentum derivative of the determinant in the fixed flat vacuum."""
import numpy as np
def pol(eta,temporal,n,m):
    nodes,w=np.polynomial.legendre.leggauss(n)
    h=np.arcsinh(np.pi/m)
    a=(1+nodes)*h/2
    k=m*np.sinh(a)
    w=w*m*np.cosh(a)*h/(2*np.pi)
    y,z,t=np.meshgrid(k,k,k,indexing='ij',sparse=True)
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    r,tau=(1,eta) if temporal else (eta,1)
    sy,cy=np.sin(y),np.cos(y)
    ans=np.zeros(2)
    for x,d in zip(k,w):
        sx,cx=np.sin(x),np.cos(x)
        B=m+3*eta+1-eta*(cx+np.cos(z))-tau*np.cos(t)
        M=B-r*cy
        G=eta**2*(sx*sx+np.sin(z)**2)+tau**2*np.sin(t)**2
        R=G+(r*sy)**2+M*M
        p=sx*(eta*cx+M)
        u=2*p*p-R
        avg=lambda X: d*np.sum(W*X)
        ans[0]+=4*avg(eta**2*u/R**2-eta*(cx*M-eta*sx*sx)/R)
        F=r*B*cy
        v=2*(p*sx*r*cy-(sx*r*sy)**2)-F+2*r*r
        ans[1]+=avg(eta**2*(v-u*(2*R*F-4*(r*B*sy)**2)/R**2)/R**2)
    return ans
def K(l):return 1/(((.10652**2+1+l)**2-1-l*l)**2/(2*l*l)-2)
for eta in [.8,1.]:
    for n in [32,48]:
        B=K(1)+1
        A=K(.5)+1/.81
        prev=None
        for i in range(1,6):
            m=10.**-i
            zero,der=np.array([pol(eta,t,n,m) for t in [False,True]]).T
            s,t=der
            slopes=6*np.pi**2*(der-prev)/np.log(10)/np.array([eta,1/eta]) if prev is not None else [0.,0.]
            prev=der
            v=np.sqrt((B+s)/(A+t))
            print(eta,n,i,'%.3g %.3g %.9f %.9f %.6f %.6f %.8f %.6f'%(*zero,s,t,*slopes,v,4*np.pi*(A+t)))
            if n==48:assert max(abs(zero))<1e-6
        if n==48:assert max(abs(slopes-1))<.01
        if eta==.8:
            b=B+s;a=A+t
            stop=(b-(1.01*eta)**2*a)/((1.01*eta)**2/eta-eta)
            print('log10 scale interval 1 percent, inverse alpha',6*np.pi**2*stop/np.log(10),4*np.pi*(a+stop/eta))
