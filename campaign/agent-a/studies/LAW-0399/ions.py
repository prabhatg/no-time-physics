"""Synthetic Joshi Appendix D9 experiment. See ions.md. Compile ionwalsh.cpp first."""
import numpy as np
from numpy.ctypeslib import ndpointer
import ctypes as ct
from scipy.linalg import eigh,eigvalsh
from scipy.optimize import minimize,least_squares
from scipy.special import entr
from pathlib import Path

tf=ct.CDLL(str(Path('ionwalsh.so').absolute()))
A=ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
tf.transform.argtypes=[A,A,ct.c_int]
tf.channel.argtypes=[A,ct.c_double,ct.c_double,ct.c_int]
tf.walsh.argtypes=[A]
for fn in [tf.transform,tf.channel,tf.walsh]:fn.restype=None
L=12
n=2**L
j=np.arange(1,L)
b0=4*j*(L-j)/L
strings=np.arange(n)
blocks=[]
pos=0
for r in range(7):
    z=strings[np.bitwise_count(strings)==r]
    d=len(z)
    sw=np.array([np.searchsorted(z,z^(3<<i)*(((z>>i)^(z>>(i+1)))&1)) for i in range(L-1)])
    blocks.append((z,sw,slice(pos,pos+d*d),1 if r==6 else 2))
    pos+=d*d
assert pos==tf.nf()

def thermal(b):
    spectral=[]
    for z,sw,s,mult in blocks:
        H=np.zeros((len(z),)*2)
        row=np.arange(len(z))
        for t,v in zip(b,sw): H[row,v]+=.5*t
        E,V=eigh(H,driver='evd',check_finite=False)
        spectral.append((E,V))
    lo=min(E[0] for E,_ in spectral)
    Z=sum(mult*np.exp(lo-E).sum() for (E,V),(_,_,_,mult) in zip(spectral,blocks))
    rho=np.empty(pos)
    S=0.
    modes=[]
    for (E,V),(z,sw,s,mult) in zip(spectral,blocks):
        p=np.exp(lo-E)/Z
        S+=mult*entr(p).sum()
        count=np.count_nonzero(p>1.e-15)
        U=V[:,:count]
        rho[s]=((U*p[:count])@U.T).ravel()
        modes.append((E,V,p,U))
    return rho,S,modes

def grad(modes,B,tr):
    g=np.zeros(11)
    for (E,V,p,U),(z,sw,s,mult) in zip(modes,blocks):
        h=U.shape[1]
        if h==0:continue
        M=B[s].reshape(len(z),-1)
        Y=V.T@(M@U)
        # Adjoint may be asymmetric as only one orientation was needed.
        Y=(Y+V.T@(M.T@U))/2
        Y[np.arange(h),np.arange(h)]-=mult*tr
        dif=E[:,None]-E[None,:h]
        num=p[:,None]-p[None,:h]
        zero=abs(dif)<1.e-8
        K=np.divide(num,dif,where=~zero)
        K[zero]=(-.5*(p[:,None]+p[None,:h]))[zero]
        K[h:]*=2
        R=V@(K*Y)
        for i,flip in enumerate(sw):g[i]+=.5*np.sum(R[flip]*U)
    return g

def forward(rho,a,plain=False):
    p=np.empty((243,n))
    tf.transform(rho,p,2 if plain else 0)
    tf.channel(p,*a,0)
    return p

def probs(rho,a):
    p=forward(rho,a,True)
    tf.walsh(p)
    p/=n
    assert np.max(abs(p.sum(1)-1))<1e-8 and p.min()>-1.e-10
    p=p.clip(min=0)
    return p/p.sum(axis=1,keepdims=True)

def objective(b,coeff,a):
    rho,S,modes=thermal(b)
    r=forward(rho,a)-coeff
    loss=(r*r).sum()/n
    tf.channel(r,*a,1)
    B=np.empty(pos)
    tf.transform(B,r,1)
    return loss,2*grad(modes,B,B@rho)/n,S


def target():
    import logging
    from tenpy.models.spins import SpinChain
    from tenpy.networks.mps import MPS
    from tenpy.algorithms import dmrg
    logging.getLogger('tenpy').setLevel(logging.ERROR)
    def vacuum(N, chi):
        """Open XXX spin-1/2 chain, one sector of the SU(2) doublet for odd N."""
        model = SpinChain(dict(L=N, S=.5, Jx=1., Jy=1., Jz=1.,
                               conserve="Sz", bc_MPS="finite"))
        labels = ["up" if i%2 == 0 else "down" for i in range(N)]
        psi = MPS.from_product_state(model.lat.mps_sites(), labels, unit_cell_width=N)
        opts = dict(mixer=False, min_sweeps=8, max_sweeps=16,
                    max_E_err=1.e-12, max_S_err=1.e-9,
                    trunc_params=dict(chi_max=chi, svd_min=1.e-13))
        info = dmrg.run(psi, model, opts)
        psi.canonical_form()
        bond = np.asarray(model.bond_energies(psi)).real
        assert abs(bond.sum()-info['E']) < 1.e-7
        assert abs(psi.expectation_value('Sz').sum()-.5*(N%2)) < 1.e-8
        return psi, bond

    psi,b=vacuum(51,80)
    i=17
    theta=np.diag(psi.get_SL(i))
    matrices=[]
    for t in range(i,i+L):
        T=psi.get_B(t, form='B')
        assert T.get_leg_labels()==['vL','p','vR']
        assert tuple(T.get_leg('p').to_qflat().ravel())==(-1,1)
        assert T.qtotal[0]==0
        if t==i: left=T.get_leg('vL').to_qflat().ravel()
        row=T.to_ndarray()
        theta=(theta@row.reshape(len(row),-1)).reshape(-1,row.shape[-1])
    right=T.get_leg('vR').to_qflat().ravel()
    charge=right[None,:]-left[:,None]
    data=theta.reshape(len(left),n,len(right))
    zrev=np.array([int(format(x,'012b')[::-1],2) for x in range(n)])
    rho=np.empty(pos)
    S=0.
    for k,(z,sw,s,mult) in enumerate(blocks):
        M=np.zeros((len(z),)*2)
        for j0,mask in [(k,z),(12-k,n-1-z)]:
            u,v=np.where(charge==2*j0-L)
            Q=data[u[:,None],zrev[mask][None,:],v[:,None]]
            M+=.5*(Q.T@Q)
        S+=mult*entr(eigvalsh(M).clip(min=0)).sum()
        rho[s]=M.ravel()
    assert abs(S-1.5975025)<1e-6
    p=probs(rho,(0.,0.))
    # SU(2) bond data should coincide with direct spin energy.
    zbits=1.-2*((strings[:,None]>>np.arange(12))&1)
    assert max(abs(.75*p[-1]@(zbits[:,1:]*zbits[:,:-1])-b[17:28]))<2e-7
    return rho,S

def simulate(rho,channels=((0.,0.),(.033,.025)),seed=399,repeats=3):
    # Blind the solver: no access to the channel, ideal probabilities, or first-principles target.
    gen=np.random.default_rng(seed)
    cases=[]
    for a in channels:
        P=probs(rho,a)
        for _ in range(repeats):
            ac=gen.binomial(25,1-a[0]/2-a[1],200)+gen.binomial(26,a[0]/2,200)
            # Inverse CDF with fixed consumptions avoids variable-length RNG cascades.
            f=np.zeros((243,n))
            for frequency,p in zip(f,P):
                cdf=np.cumsum(p)
                u=gen.random(100)
                idx=np.searchsorted(cdf,u)
                assert (cdf[idx]-u).min()>1.e-10
                assert (u-np.r_[0,cdf][idx]).min()>1.e-10
                np.add.at(frequency,idx,1.)
            f/=100
            tf.walsh(f)
            cases.append((a,ac,f))
    cases=[cases[i] for i in gen.permutation(len(cases))]
    return [a for a,_,_ in cases],[(c,p) for _,c,p in cases]

def calibration(up,N=25):
    # Mean and variance match to D6/D7 with 25 up spins among 51.
    def residual(a):
        u=1-a[0]/2-a[1]
        v=a[0]/2
        return [N*u+(51-N)*v-np.mean(up),N*u*(1-u)+(51-N)*v*(1-v)-np.var(up,ddof=1)]
    if up.var()==0 and up.mean()==N:return np.zeros(2)
    return least_squares(residual,[.03,.025],bounds=(0,.10)).x

def whiten():
    # Deterministic local metric for scaling the solver only.
    directions=np.eye(11)
    def z(b):return forward(thermal(b)[0],(.017,.0125)).ravel()
    x0=z(b0)
    J=np.array([(z(b0+1.e-4*e)-x0)*1.e4 for e in directions])
    h=2*J@J.T/n
    E,V=eigh(h)
    assert min(E)>1e-10
    return (V/np.sqrt(E))@V.T

def solve(C,coeff,a):
    def f(y):
        b=b0+C@y
        cost,g,S=objective(b,coeff,a)
        return cost,C.T@g
    res=minimize(f,np.zeros(11),jac=True,method='BFGS',options={'gtol':1e-7,'maxiter':100})
    b=b0+C@res.x
    xc,g,S=objective(b,coeff,a)
    assert max(abs(res.jac))<2.e-6,res
    return S,b,xc,res.nfev,np.max(abs(g))

def pipeline(samples,C):
    return [(a,*solve(C,coeff,a)) for (up,coeff) in samples for a in [calibration(up)]]

def check_effects(rho):
    # Four outcomes independently from the five single-ion Kraus matrices.
    p1,p2=.033,.025
    xyz=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    eye=np.eye(2)
    kraus=[np.diag(np.sqrt([1-.75*p1-p2,1-.75*p1])),
           *(.5*np.sqrt(p1)*xyz),np.array([[0,0],[np.sqrt(p2),0]])]
    effects={(u,h):sum(f.T.conj()@((eye+h*xyz[u])/2)@f for f in kraus)
             for u in range(3) for h in [1,-1]}
    p=probs(rho,(p1,p2))
    for k,y in [(5,67),(73,257),(121,1365),(242,2730)]:
        prob=0.
        for z,sw,s,mult in blocks:
            M=rho[s].reshape(len(z),len(z))
            for t in ([z,n-1-z] if mult==2 else [z]):
                v=np.ones_like(M,dtype=complex)
                for i in range(12):
                    u=k//(3**(i%5))%3
                    h=1-2*((y>>i)&1)
                    r=(t>>i)&1
                    v*=effects[u,h][r[:,None],r]
                prob+=np.einsum('ij,ji->',M,v)
        assert abs(p[k,y]-prob)<2e-8
    # Gibbs-state gradient against a directional derivative, channel included.
    W=forward(rho,(p1,p2),True)
    v=np.cos(np.arange(11))
    a=(p1,p2)
    _,g,_=objective(b0,W,a)
    dg=(objective(b0+1.e-4*v,W,a)[0]-objective(b0-1.e-4*v,W,a)[0])/2.e-4
    assert abs(g@v-dg)<1e-8

def run():
    T,S=target()
    print('51-site doublet, sites 18 to 29, S %.6f'%S)
    check_effects(T)
    print('direct Kraus contractions and gradient checked')
    C=whiten()
    # Closure target differs from solver start.
    beta=b0*(1.+.05*np.cos(np.arange(11)))
    U,known,_=thermal(beta)
    recovered,b,loss,_,_=solve(C,forward(U,(0.,0.)),(0.,0.))
    print('population Gibbs S_true S_fit max_beta_error %.6f %.6f %.6f'%(
        known,recovered,max(abs(beta-b))))
    assert abs(known-recovered)<.001 and loss<1e-10
    labels,samples=simulate(T)
    fits=pipeline(samples,C)
    # No labels used above by pipeline. Unblind scores only here.
    d=[[],[]]
    print('id generating p1 p2 fitted p1 p2 D9 S deficit beta_max')
    for i,(a,(g,y,b,z,_,norm)) in enumerate(zip(labels,fits)):
        tag=int(a[0]>0)
        d[tag].append(S-y)
        assert norm<1.e-6
        print(i,*('%.6f'%x for x in (*a,*g,z,y,S-y,b.max())))
    print('median deficits %.6f %.6f'%tuple(np.median(v) for v in d))
    print('count at least .493',np.count_nonzero(np.array(d)>=.493),'of',len(samples))
    print('matched noisy calibration oracle S')
    for i,(a,(_,x)) in enumerate(zip(labels,samples)):
        if a[0]:
            y,*_=solve(C,x,a)
            print(i,'%.6f'%y)
    # Exploratory population projection of the same mixed doublet.
    for a in [(0.,0.),(.033,.025)]:
        y,b,x,*_=solve(C,forward(T,a,True),a)
        print('population DMRG p1 p2 S D9',*(f'{t:.6f}' for t in (*a,y,x)))
if __name__=='__main__':
    run()
