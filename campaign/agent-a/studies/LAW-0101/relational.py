"""A deparametrized constrained model on a gauge-invariant Hilbert space."""
import numpy as np
from scipy.sparse import diags,kron,eye,block_diag
from scipy.sparse.linalg import expm_multiply
from scipy.special import roots_hermitenorm
from math import pi,sqrt
times=np.array([0,.5,2,5,9,13])
def graph(L,delta):
    z=np.linspace(-1,1,9);size=12*(2*L+1)
    x=np.arange(size)%12;w=L-np.arange(size)//12
    E=w[:,None]-(np.arange(12)<x[:,None])
    charge=(np.arange(12)==x[:,None]).astype(int)-(np.arange(12)==0)
    assert np.array_equal(E-np.roll(E,1,axis=1),charge)
    assert np.array_equal(np.diff(E,axis=0),-np.eye(12)[x[:-1]].astype(int))
    # Forward transport of the mobile charge lowers the crossed link by one.
    return z,x,E,w
def operators(L,delta):
    z,x,E,w=graph(L,delta)
    sz=len(x)
    Dz=np.diff(np.eye(len(z)),axis=0)

    # The descending flux order makes the seam hop local.
    H=kron(.31*Dz.T@Dz+np.diag(.65*z*z),eye(sz))
    hop=diags([np.ones(sz-1),np.ones(sz-1)],[-1,1])
    H+=kron(diags(-.81*np.exp(-.32*z)),hop)
    H+=kron(diags(.105*(1+delta)*np.exp(.62*z)),diags(np.sum(E**2,axis=1,dtype=float)))
    A=kron(diags(.8*np.exp(.25*z)),eye(sz))
    B=kron(diags(1.17*np.exp(-.1*z)),diags(1+.08*E[:,0]**2))
    psi=np.kron(np.exp(-.25*(z/.28)**2),((x==0)&(w==0)).astype(float))
    psi=psi/np.linalg.norm(psi)
    reads=np.array([np.tile(x==0,len(z)),np.tile((x>=4)&(x<=8),len(z)),np.repeat(z,sz),
                    np.tile(abs(w)==L,len(z))])
    return [H,H+B,H+A,H+A+B],psi,reads
def evolve(L,delta):
    ops,v,R=operators(L,delta);branches=[];errs=[]
    for op in ops:
        if L>=4:
            branches.append(np.array([expm_multiply((-1j*t)*op,v) for t in times]))
            continue
        e,W=np.linalg.eigh(op.toarray())
        branch=(np.exp(-1j*np.outer(times,e))*(v@W))@W.T
        branches.append(branch)
    states=np.array(branches).transpose(1,0,2)/2
    def read(S):
        M=S@S.conj().T
        A=M[0,2]+M[1,3];B=M[0,1]+M[2,3]
        return np.r_[.5+A.real,.5+A.imag,.5+B.real,.5+B.imag,abs(A)*2,abs(B)*2,R@(abs(S)**2).sum(0)]
    output=np.array([read(s) for s in states])
    if L==2:
        h=block_diag(ops).tocsr()
        y=np.tile(v,4)/2
        for d in [0,.37,7]:
            mat=h+d*eye(h.shape[0])
            for t,s,r in zip(times,states,output):
                vec=expm_multiply((-1j*t)*mat,y)
                errs.append([np.linalg.norm(np.exp(1j*d*t)*vec-s.ravel()),max(abs(read(vec.reshape(4,-1))-r)),
                     abs(np.vdot(vec,vec)-1),abs(np.vdot(vec,mat@vec)-y@(mat@y))])
        print('delta dimension state read norm energy',delta,h.shape[0],np.max(errs,axis=0))
        assert np.max(errs)<1e-9
    return output
def spread():
    M=2.435e18;H=.674*1e5/3.085677581e22*6.582119569e-25
    for m in (1.,125.2,1000.):
        phase=.25/H**4*m**6/M**2
        print('m one radian relative width, reference phase width',m,1/phase,phase*2.2e-5)
    for k in [0,1,2,5]:
        values=[]
        for n in [64,160]:
            t,w=roots_hermitenorm(n);w/=sqrt(2*pi)
            values.append(abs(w@np.exp(1j*k*t/(1+t*2.2e-5))))
        print('phase rms',k,values,'linearized',np.exp(-k*k/2))
if __name__=='__main__':
    data=[]
    for delta in [0.,.25]:
        a,b,c=[evolve(L,delta) for L in (1,2,3)]
        print('cut errors 1-2,2-3 and edge',abs(a[:,:-1]-b[:,:-1]).max(),abs(b[:,:-1]-c[:,:-1]).max(),max(c[:,-1]))
        d,e=[evolve(L,delta) for L in (4,5)]
        print('cut errors 3-4,4-5 and edge',abs(c[:,:-1]-d[:,:-1]).max(),abs(d[:,:-1]-e[:,:-1]).max(),max(e[:,-1]))
        data.append(e)
    print('peak local responses',abs(data[0]-data[1]).max(0))
    assert abs(data[0]-data[1]).max()>.001
    np.savetxt('clock.csv',np.vstack([np.c_[times,delta+times*0,x] for delta,x in zip([0.,.25],data)]),
      fmt='%.12g',delimiter=',',comments='',header='q,delta,Ax,Ay,Bx,By,visibilityA,visibilityB,home,far,z,edge')
    spread()
