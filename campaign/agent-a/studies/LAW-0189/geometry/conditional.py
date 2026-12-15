"""Finite coupling control in an exactly specified one-link subensemble."""
import numpy as np
from scipy.special import logsumexp
from wave import q,m,h,pi,vec,finite
shape=np.array([4,2,2,8])
V=np.prod(shape)
points=vec(shape)
P=pi/2
z=points[:,0]
par=(-1.)**z
I=np.eye(V)
curv=np.diag(8*par)
slist=vec([2]*4)
def incidence():
    for s in slist[1:]:
        k=s.sum()
        M=np.zeros((V,V));B=M.copy()
        for v in slist[(slist<=s).all(1)]:
            col=np.ravel_multi_index(((points+v)%shape).T,shape)
            M[np.arange(V),col]+=1/2**k
            if s[-1] and not v[-1]:
                # A path to corner 0 ending on the fluctuating time link must
                # use time last. This happens in a fraction 1/k of all orders.
                B[np.ravel_multi_index(tuple((-v)%shape),shape),0]+=1/(k*2**k)
        yield s,M,B
faces=list(incidence())
def sigma(x):return np.cos(pi*x)
def mat(e,xi,derivative=False,uniform=False):
    a=par if not uniform else np.ones(V)
    Q=np.diag(m*m*(a if derivative else 1+e*a))
    if not uniform:Q+=xi*(1 if derivative else e)*curv
    Z=np.zeros((V,V))
    for s,M,B in faces:
        k=s.sum()
        F=sigma(z+s[0]/2) if not uniform else np.ones(V)
        N=1+e*F
        if derivative:
            w=6*h*2.**k/81*F*(5-6*s[-1])
        else:
            b=q/N**2
            w=6*h*N*(b if s[-1] else 1-b)*2.**(k-s[-1])/27
        Q+=np.diag(M.T@w)-M.T@(w[:,None]*M)
        Z+=(B-M).T@(w[:,None]*B)
    return Q,Z
def plug(pair,theta):
    Q,Z=pair
    u=np.exp(-1j*theta)-1
    return Q+u*Z+u.conjugate()*Z.T
x,y=np.where((points[:,-1,None]-points[:, -1])%shape[-1]==2)
diag=np.cos(P*(z[x]-z[y]))/V
cross=np.cos(P*(z[x]+z[y]))/V
def matrix_elements(Z):
    g=abs(Z[x,y])**2
    return np.array([diag@g,cross@g])
def at(n,beta,xi):
    nodes,w=np.polynomial.legendre.leggauss(n)
    A=mat(0.,0.);D=mat(0.,xi,True)
    values=[]
    for j,t in enumerate(pi*nodes):
        H=plug(A,t)
        G=np.linalg.inv(H)
        E=G@plug(D,t)
        C=matrix_elements(G)
        dC=-2*cross@(G[x,y].conj()*(E@G)[x,y]).real
        ld=np.linalg.slogdet(H)[1]
        f=beta*(1-np.cos(t))
        values.append([np.log(w[j]/2)-6*f-2*ld,C[0],dC,
                  -2*C[1]*E.trace().real,C[1]*(4+np.sqrt(2))*f])
    lw,*vals=np.array(values).T
    a=np.exp(lw-logsumexp(lw))
    d,v,b,g=a@np.array(vals).T
    # Constant vacuum shift, normalized determinant and mean lapse one.
    assert abs(-(logsumexp(lw-V*.125)-logsumexp(lw))/V-.125)<1e-11
    return np.array([-logsumexp(lw)/V,d,v/d,b/d,g/d,(v+b+g)/d])
def parity(n,beta,xi,e):
    # Average the translated origin exactly. A unit x shift changes cos(pi x)
    # and the off-diagonal matrix element by a sign.
    nodes,w=np.polynomial.legendre.leggauss(n)
    samples=[]
    for sign in (1,-1):
        a=mat(sign*e,xi)
        f=4/(1+sign*e)+2/(1+sign*e/np.sqrt(2))
        for j,t in enumerate(pi*nodes):
            H=plug(a,t)
            d,c=matrix_elements(np.linalg.inv(H))
            samples.append([np.log(w[j]/4)-beta*f*(1-np.cos(t))-2*np.linalg.slogdet(H)[1],d,sign*c])
    lw,d,c=np.array(samples).T
    prob=np.exp(lw-logsumexp(lw))
    return (prob@c)/(prob@d)
def free_test(xi):
    H=plug(mat(0.,xi),0.)
    G=np.linalg.inv(H)
    K=plug(mat(0.,xi,True),0.)
    u=G@K@G
    d,c=matrix_elements(G)
    assert abs(c)<1e-11
    num=-2*cross@(G[x,y].conj()*u[x,y]).real/d
    a=2*pi*vec(shape[:3])/shape[:3]
    ana=finite(a,np.array([P,0.,0.]),2,xi,8)
    assert abs(ana-num)<1e-9
    print('free matrix/Fourier %.6f %.9f'%(xi,num))
def normalization():
    # Uniform derivative difference for raw vs normalized center measures.
    # d ln(w_k)/d ln(N) = 5 for 7 spatial faces and -1 for 8 temporal.
    raw=lambda N:2*sum(np.log(6*h*N*2.**(s.sum()-s[-1])/27*
                      (q/N**2 if s[-1] else 1-q/N**2)) for s in slist[1:])
    d=(raw(1.000001)-raw(.999999))/.000002
    assert abs(d-54)<1e-6
    print('raw f shift %.9f uniform derivative %.5f'%(raw(1),d))
if __name__=='__main__':
    normalization()
    for xi in (0.,1/6):free_test(xi)
    print('beta xi f Cdiag valence sea gauge total finite-derivative')
    for b in [2.,4.]:
        for xi in (0.,1/6):
            X=at(96,b,xi)
            Y=at(144,b,xi)
            assert np.max(abs(X-Y))<1e-7,(X-Y)
            h0=1e-5
            fd=parity(96,b,xi,h0)/h0
            assert abs(fd-X[-1])<1e-5,(fd,X[-1])
            print(b,'%.5f'%xi,*('%.9g'%v for v in [*X,fd]))
