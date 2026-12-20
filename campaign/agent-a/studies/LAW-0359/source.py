"""Active mass-squared resolvent. Emit returns separately from the hidden columns."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import root
from pathlib import Path
ml,mh=.0656413936337,1.25114250128
a=np.array([0.,(2*ml)**2,(ml+mh)**2])
c=(12+a)/2
r=(12-a)/2
m=np.array([4,5,6,7,8,5,8,7,6,5,4,7])
u=np.arange(1,7)*(-1.)**np.arange(6)
V=np.hstack([np.eye(6),np.eye(6)-2*np.outer(u,u)/(u@u)])/np.sqrt(2)
# transform back to the six measured axes of 0358
from scipy.linalg import eigh
v=np.exp(-1)*(781/840-np.pi/30)/45
_,U=eigh([[1+v,-1],[-1,1]],[[1,-.25],[-.25,1.0625]])
l,h=U[0]**2
V[1:]+=np.outer([l,np.sqrt(l*h),h,1,1],V[0])
def C(s):
    return (V*(m*m/(m*m-s)))@V.T
def neutral(s):
    return np.sum(V[0]**2*m*m/(m*m-np.asarray(s)[...,None]),axis=-1)
def J(s):
    d=c-np.asarray(s)[...,None]
    return 2*(d+1j*np.sqrt(r*r-d*d+0j))/r**2  # below or near center, outgoing sheet
lo,hi=1.98**2,2.02**2
def grid(n):
    x,w=roots_legendre(n)
    return (hi+lo+x*(hi-lo))/2,w/2
def case(width,alt=False):
    t=width*np.array([.04,.00944,.03056] if alt else [.04,.022,.018])
    g=t/J(4).imag
    def selfE(s):return .01*neutral(s)+J(s)@g
    b=4+selfE(4).real
    def D(s):return b-s-selfE(s)
    assert D(0).real>0
    def pole(q):
        z=D(complex(*q))
        return [z.real,z.imag]
    sol=root(pole,[4,-sum(t)],tol=1e-12)
    z=complex(*sol.x)
    assert abs(D(z))<1e-11 and z.imag<0
    Z=2e-5/(D(z-1e-5)-D(z+1e-5))
    def S(s):
        p=J(s).imag*g
        q=np.sqrt(p)
        return np.eye(3)+2j*q[:,:,None]*q[:,None,:]/D(s)[:,None,None]
    return g,b,z,Z,D,S
def fmt(*x):return ' '.join('%.12g'%y for y in x)
if __name__=='__main__':
    info=[];held=[];data=[]
    for name,width in [('thin',.1),('ref',1.),('wide',4.),('control',1.)]:
        g,b,z,Z,D,S=case(width,name=='control')
        print(name,'g_squared b D0 pole_s Zpole',fmt(*g,b,D(0).real,z.real,z.imag,Z.real,Z.imag))
        old=None
        for n in (512,1024):
            s,w=grid(n)
            A=S(s)
            unit=np.max(abs(A.conj().transpose(0,2,1)@A-np.eye(3)))
            assert unit<1e-12
            Q=abs(A)**2
            prob=np.einsum('i,ijk->jk',w,Q)
            flux=np.einsum('i,ijk->jk',w*np.sqrt(s),Q)
            assert np.max(abs(flux.sum(axis=0)-w@np.sqrt(s)))<1e-12
            if old is not None:
                err=np.max(abs(prob-old));assert err<1e-8
                print('refinement %.2g unitarity %.2g'%(err,unit))
            old=prob
        info.append(name+' '+fmt(*np.diag(prob)))
        held.append(name+' '+fmt(prob[1,0],prob[2,0],prob[2,1],*flux[:,0]))
        if name=='ref':
            for si,wi,ai in zip(s,w,A):
                data.append(fmt(si,wi,*ai.real.flatten(),*ai.imag.flatten()))
            for x in [0,-2,-4]:
                K=C(x)
                F=K+.01*np.outer(K[:,0],K[0])/D(x).real
                assert min(np.linalg.eigvalsh(F))>0
                print('dressed',x,'X',fmt(1/D(x).real),'six',fmt(*F[np.triu_indices(6)]))
            print('energy in',fmt(w@np.sqrt(s)))
            amp=w@A[:,0,0]
            print('coherent amplitude re im, square, actual return',fmt(amp.real,amp.imag,abs(amp)**2,prob[0,0]))
            for q in [.04,.16,1.]:
                print('launch probability, Ramsey real, imag, contrast',fmt(q,(1-q+q*amp).real,q*amp.imag,abs(1-q+q*amp)))
    Path('returns.dat').write_text('\n'.join(info)+'\n')
    Path('held.dat').write_text('\n'.join(held)+'\n')
    Path('spectrum.dat').write_text('\n'.join(data)+'\n')
