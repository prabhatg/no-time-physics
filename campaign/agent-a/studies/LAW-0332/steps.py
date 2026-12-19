"""Finite amplitude isolated staircase. Count jumps by telescoping first law."""
from cells import *
key='joint'
T,V,M,O=cell(key)
g=.1;duration=10000
def H(x):
    return sides(T/(1+x)+V*(1+x)+M)[0]+sides(T/(1-x)+V*(1-x)+M)[1]+g*np.kron(O,O)
E,Q=eigh(H(0))
p=gibbs(E);D=support(key)
A=Q.T@pair(key,g)[1]@Q
gap=E[:,None]-E[None,:]
w=-p[None,:]*np.expm1(-.25*gap)/np.where(gap==0,1,gap)*A**2
born=p@np.diag(Q.T@pair(key,g)[2]@Q)+4*D
for n in (128,256):
    # jump weights .5/n at ends, 1/n inside
    z=gap*duration/(2*np.pi*n)
    zr=z-np.rint(z)
    filt=np.cos(np.pi*zr)*np.sinc(n*zr)/np.sinc(zr)
    kw=born-w.sum()+(w*filt**2).sum()
    kc=(4*w*np.sin(gap*duration/2)**2*filt**2).sum()
    print('stairs linear work cycle',n,kw,kc,flush=True)
    for h in (.0001,.001):
        U=np.eye(len(E),dtype=complex)
        for i in range(n):
            e,P=eigh(H(h*(i+.5)/n),driver='evd')
            U=P@(np.exp(-1j*e*(duration/n))[:,None]*(P.T@U))
        # reverse is transpose because each dwell propagator is symmetric
        e,R=eigh(H(h))
        final=abs(R.T@U@Q)**2
        cyc=abs(Q.T@U.T@U@Q)**2
        # Separate passive baseline from excitation cost. Remove tiny
        # column-norm drift before taking energy differences.
        def reading(F,Y):
            assert np.max(abs(F.sum(0)-1))<1e-10
            return np.sum((Y[:,None]-E[None,:])*(F/F.sum(0))*p)
        a=2*(reading(final,e)+2*D*h*h/(1-h*h))/h**2
        c=2*reading(cyc,E)/h**2
        print('h work cycle error_vs_linear',h,a,c,a-kw,c-kc,'sign',a<-.4,'cycle',c>=-1e-5,flush=True)
