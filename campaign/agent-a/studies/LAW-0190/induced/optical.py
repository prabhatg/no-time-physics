"""Transverse fine modes at zero momentum and their gradient mixing."""
import numpy as np
from numpy import sin,cos
def t(s,k):
    a=(s&k).bit_count()
    return 0. if a%2 else 1./(1+a)
def before(s,k):
    assert s&1
    a=(s&k&6).bit_count()
    return 1/(2*(a+2)) if a%2 else 1/(2*(a+1))
def weights(s):
    return 3/81*2**s.bit_count()
def get(n,m):
    z,w=np.polynomial.legendre.leggauss(n)
    z=(z+1)/2
    w=w*z
    p=np.pi*z*z
    x,y,u,v=np.ix_(p,p,p,p)
    cy,cu,cv=cos(y/2)**2,cos(u/2)**2,cos(v/2)**2
    s2=sin(x/2)**2
    cs=.5*sin(x)
    H=m*m+1.5*(1-(2+cos(x))*(2+cos(y))*(2+cos(u))*(2+cos(v))/81)
    R=(2+cos(u))*(2+cos(v))/9
    H1=.5*sin(y)*(2+cos(x))*R/3
    H2=.5*cos(y)*(2+cos(x))*R/3
    c=[(cy if s&1 else 1)*(cu if s&2 else 1)*(cv if s&4 else 1) for s in range(8)]
    W=2*w[:,None,None,None]*w[None,:,None,None]*w[None,None,:,None]*w[None,None,None,:]
    W/=H
    G=np.stack([np.sum(W*(1-s2)*c[s]/2) for s in range(8)])
    J=np.stack([np.sum(W*s2*c[s]/2) for s in range(8)])
    K=np.array([[np.sum(W*cs**2/H*c[s]*c[h]) for h in range(8)] for s in range(8)])
    M=np.zeros((8,8))
    for i in range(8):
        for j in range(8):
            M[i,j]=sum(weights(s)*(G[s]*t(s,i^j)-J[s]*t(s,i)*t(s,j)) for s in range(8))
            M[i,j]-=sum(weights(s)*weights(h)*K[s,h]*t(s,i)*t(h,j) for s in range(8) for h in range(8))
    L=[]
    V0=cs*(2+cos(y))*R/3
    V02=-cs*R*cy/24
    for i in range(8):
        V=cs*sum(weights(s)*c[s]*t(s,i) for s in range(8))
        V2=W2=0
        for s in (1,3,5,7):
            b=before(s,i)
            a=t(s,i)-b
            Y=weights(s)*c[s-1]
            V2=V2-Y*(a+b*cos(y))/16
            W2=W2+Y*((a+3*b)*cy-2*b*(1-cy))/32
        L.append(np.sum(W*(s2*W2-(V0*cs*V2+V02*V)/H+V0*V*(H*H2-H1**2)/(4*H**3))))
    P=[0,2,1,3,4,6,5,7]
    return M,np.array(L),np.array(L)-np.array(L)[P]
if __name__=='__main__':
    for m in (.1,.05,.025,.0125):
        for n in (20,32):
            M,L,D=get(n,m)
            print(m,n,'κ %.10f Ward %.3g minOpt %.9f mix %.9f %.9f'%(L[0],np.max(abs(M[0])),np.linalg.eigvalsh(M[1:,1:])[0],D[1],D[5]))
            for b in (0,2,4):
                U=M[1:,1:]+np.diag([16*b*j.bit_count() for j in range(1,8)])
                print('β',b,'Schur %.11f'%(D[1:]@np.linalg.solve(U,D[1:])),flush=True)
