import numpy as np
from math import sin,pi,log,sqrt
# Resolve the zero mode exactly and pool all others in one outcome.
def experiment(R,chi,d,n):
    ang=np.arange(n)*2*pi/n
    k=.75*chi/log(R)
    states=[]
    for r in (1,R):
        x=abs(R-r*np.exp(1j*ang))
        f=np.where(x>=d,np.log(np.maximum(x,d)),log(d)-.5+.5*(x/d)**2)
        v=np.array([np.exp(-1j*k*log(r)),np.exp(-1j*k*f).mean()])/sqrt(2)
        states.append(np.outer(v,v.conj()))
    D=states[1]-states[0]
    return (abs(np.linalg.eigvalsh(D)).sum()+abs(np.trace(D)))/2
for R in [2,4,8,16,64]:
    for k in [3,6]:
        for d in [.01,.05]:
            c=pi/k
            q=experiment(R,c,d,4096)
            s=experiment(R,c,d,65536)
            print('R k d coarse fine old difference',R,k,d,'%.8f %.8f %.8f %+.8f'%(q,s,sin(.375*c),s-sin(.375*c)))
# Hopping and a shell-preserving link
for W in [2,4,16]:
    size=2*(W+1)
    E=np.diag([i+s for s in [0,1] for i in range(W+1)])
    U=np.eye(size)
    for i in range(1,W+1):
        idx=[i,i+W]
        U[np.ix_(idx,idx)]=np.array([[1,1],[1,-1]])/sqrt(2)
    assert np.allclose(U@E,E@U)
    path=7
    A=np.diag(np.ones(path-1),1)
    H=np.kron(2*np.eye(path)-A-A.T,np.eye(size))+np.kron(np.eye(path),E)
    G=np.kron(np.diag([1]*3+[0]*4),np.eye(size))+np.kron(np.diag([0]*3+[1]*4),U)
    J=G@H@G.T
    assert np.allclose(np.linalg.eigvalsh(H),np.linalg.eigvalsh(J))
    from scipy.linalg import expm
    left=np.zeros(size)
    left[1:W+1]=1/sqrt(W)
    amp=expm(-2j*J)[-size:,:size]@left
    free=expm(-2j*H)[-size:,:size]@left
    assert np.linalg.norm(free)>.01 and np.linalg.norm(amp-U@free)<1e-12
    print('shell W',W,'positive spectrum and transmitted rotation verified')
# Arb lower certificate on an angular average. Use ordinary Lipschitz
# remainder on mid-cells. No spectral routines needed in the certificate.
from flint import arb as A,acb,ctx
ctx.prec=120
L=A(4).log()
k=A.pi()/(4*L)
d=A(1)/20
n=32768
out=[]
for r in [1,4]:
    acc=acb(0)
    for j in range(n):
        x2=(4-r)**2+16*r*(A.pi()*j/n).sin()**2
        if x2>=d*d: v=x2.log()/2
        else:
            assert x2<d*d
            v=d.log()-A(1)/2+x2/(2*d*d)
        acc+=acb(0,-k*v).exp()
    out.append((acb(0,-k*A(r).log()).exp(),acc/n))
(a,h),(b,t)=out
diag=(abs(t)**2-abs(h)**2)/2
z=(b*t.conjugate()-a*h.conjugate())/2
sd=((diag**2+4*abs(z)**2).sqrt()+abs(diag))/2
err=2*k*4/d*A.pi()/(2*n)
# compactly supported localization around ideal source positions and ray
packet=4*k*A('.00005')/d
assert sd-err-packet>A('.389') and (A.pi()/8).sin()<A('.383')
print("Arb discrete signal, quadrature error, packet allowance",*(round(float(q),9) for q in (sd,err,packet)))
