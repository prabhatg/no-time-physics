"""DMRG reference for the 51-ion Δ=1 target. See target.md.
Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1.
"""
import json
import logging
import sys
from functools import lru_cache
import numpy as np
from scipy.io import loadmat
from scipy.linalg import eigvalsh, eigh
from scipy.special import entr, logsumexp
from scipy.optimize import minimize, brentq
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

@lru_cache(None)
def sectors(L):
    b = np.arange(2**L)
    charges = np.bitwise_count(b)
    return tuple(b[charges==j] for j in range(L+1))

def entropy_check(psi, start, L):
    """One-based start. Average reduced states before taking entropy."""
    n=1<<L
    rho=psi.get_rho_segment(range(start-1,start+L-1)).to_ndarray().reshape(n,n)
    assert abs(np.trace(rho)-1)<1.e-9
    pure=mixed=0.
    for z in sectors(L):
        A=rho[np.ix_(z,z)]
        B=rho[np.ix_(n-1-z,n-1-z)]
        pure+=entr(np.maximum(eigvalsh(A),0)).sum()
        mixed+=entr(np.maximum(eigvalsh(.5*(A+B)),0)).sum()
    return float(mixed),float(pure)

def entropy(psi,start,L):
    """Dense transfer over physical strings, blocked by total interval Sz."""
    i=start-1
    theta=np.diag(psi.get_SL(i))
    blocks=[]
    for j in range(i,i+L):
        T=psi.get_B(j, form='B')
        assert T.get_leg_labels()==['vL','p','vR']
        assert tuple(T.get_leg('p').to_qflat().ravel())==(-1,1)
        assert T.qtotal[0]==0
        if j==i: left=T.get_leg('vL').to_qflat().ravel()
        row=T.to_ndarray()
        theta=(theta@row.reshape(len(row),-1)).reshape(-1,row.shape[-1])
    right=T.get_leg('vR').to_qflat().ravel()
    charge=right[None,:]-left[:,None]
    A=theta.reshape(len(left),2**L,len(right))
    for k,z in enumerate(sectors(L)):
        u,v=np.where(charge==2*k-L)
        B=A[u[:,None],z[None,:],v[:,None]]
        blocks.append(B.T@B)
    assert abs(sum(np.trace(m) for m in blocks)-1)<1.e-8
    pure=mixed=0.
    for M,Q in zip(blocks,blocks[::-1]):
        pure+=entr(np.maximum(eigvalsh(M),0)).sum()
        mixed+=entr(np.maximum(eigvalsh((M+Q[::-1,::-1])*.5),0)).sum()
    return float(mixed),float(pure)

@lru_cache(None)
def operators(L):
    ans=[]
    # Site 1 at most significant bit. h_j = SWAP/2 - identity/4.
    for j,z in enumerate(sectors(L)[:L//2+1]):
        swaps=[]
        for i in reversed(range(L-1)):
            unequal=((z>>i)^(z>>(i+1)))&1
            swaps.append(np.searchsorted(z,z^(unequal*(3<<i))))
        ans.append((1 if j*2==L else 2, np.array(swaps)))
    return ans

def thermal(beta, diagonal=False):
    """Magnetization blocks paired under spin flip; no identity shift in K."""
    L=len(beta)+1
    pieces=[]
    for mult,swaps in operators(L):
        z=np.arange(swaps.shape[1])
        A=np.zeros((len(z),len(z)))
        for b,sw in zip(beta,swaps): A[z,sw]+=b*.5
        if diagonal:
            pieces.extend([eigvalsh(A)]*mult)
            continue
        E,V=eigh(A,driver='evd',check_finite=False)
        pieces.append((mult,swaps,E,V))
    if diagonal: return np.concatenate(pieces)
    lo=min(E.min() for _,_,E,_ in pieces)
    num=np.zeros_like(beta)
    Z=0.
    for mult,swaps,E,V in pieces:
        p=mult*np.exp(lo-E)
        Z+=p.sum()
        stop=np.count_nonzero(p>1.e-17)
        R=(V[:,:stop]*p[:stop])@V[:,:stop].T
        num+=.5*R[np.arange(len(V)),swaps].sum(axis=1)
    logZ=np.log(Z)-lo+.25*sum(beta)
    bond=num/Z-.25
    return logZ, bond, logZ+beta@bond

def project(bond):
    """I-projection onto all  L-1  local S.S terms, and the ideal single scale."""
    L=len(bond)+1
    j=np.arange(1,L)
    f=j*(L-j)/L
    def fn(b):
        Z,B,_=thermal(b)
        return Z+b@bond,bond-B
    sol=minimize(fn,4*f,method="BFGS",jac=True,options={'gtol':5.e-10,'maxiter':500})
    assert max(abs(sol.jac))<1.e-7,sol
    E=thermal(f,True)-.25*f.sum()
    def residual(t):
        p=np.exp(-t*(E-E.min()))
        return p@E/p.sum()-f@bond
    slope=brentq(residual,.1,25.)
    return dict(beta=sol.x.tolist(),fit_entropy=sol.fun,grade=max(abs(sol.jac)),line=slope)

def ion_profile(L):
    d=loadmat("GroundStateBetas.mat",simplify_cells=True)['databulk']
    t,=[m for m in d if m.shape==(L+1,4)]
    return t[1:-1,1], t[1:-1,2]

def ion(beta,s):
    """Central finite differences for sensitivity to each released parameter."""
    z,B,S=thermal(beta)
    def column(d):
        _,plus,sp=thermal(beta+d)
        _,minus,sm=thermal(beta-d)
        return np.r_[plus-minus,sp-sm]/.0002
    jac=np.column_stack([column(v) for v in .0001*np.eye(len(beta))])
    assert np.linalg.norm(jac[:-1]-jac[:-1].T)<1.e-7
    assert np.linalg.norm(jac[-1]-beta@jac[:-1])<1.e-7
    return dict(bond=B.tolist(),entropy=S,
                diag=np.linalg.norm(jac*s,axis=1).tolist(),
                worst=np.abs(jac*s).sum(axis=1).tolist())

def interval(psi,b,start,L):
    S,P=entropy(psi,start,L)
    m=b[start-1:start+L-2]
    return dict(bond=m.tolist(),entropy=S,entropy_pure=P,**project(m))

def windows(psi,delta):
    # Reflection makes starts 12…28 and 13…29 equivalent at N=51.
    # Retain both for checking centroid and bond alternation.
    values=np.array([entropy(psi,i+delta,12) for i in range(12,29)])
    return values

def check_small():
    # Dense N=9 diagonalization in the exact S_z=+1/2 sector.
    z=sectors(9)[5]
    h=np.eye(len(z))*(-8*.25)
    for j in range(8):
        swap=z^((((z>>j)^(z>>(j+1)))&1)*(3<<j))
        h[np.arange(len(z)),np.searchsorted(z,swap)]+=.5
    eig,vec=eigh(h)
    v=np.zeros(512)
    v[z]=vec[:,0]
    B=v.reshape(2,64,4).transpose(1,0,2).reshape(64,8)
    rho=B@B.T
    S=sum(entr(np.maximum(eigvalsh(.5*(rho+rho[::-1,::-1])),0)))
    psi,m=vacuum(9,24)
    assert abs(eig[0]-sum(m))<1.e-9
    assert abs(S-entropy(psi,2,6)[0])<1.e-9

def run():
    check_small()
    target={}
    N=51
    psi,b=vacuum(N,80)
    assert max(abs(b-b[::-1]))<1.e-6
    target['allbond']=b.tolist()
    assert max(abs(np.subtract(entropy_check(psi,18,6),entropy(psi,18,6))))<1.e-8
    for L in (6,8,10,12):
        t=interval(psi,b,18,L)
        y,s=ion_profile(L)
        t['ion']=ion(y,s)
        target[str(L)]=t

    sizes={}
    for n,chi in [(51,80),(51,48),(39,80),(63,80)]:
        start=18+(n-N)//2
        if (n,chi)!=(51,80): psi,b=vacuum(n,chi)
        vals=windows(psi,start-18)
        length12=b[start-1:start+10]
        j=np.arange(1,12)
        f=j*(12-j)/12
        E=thermal(f,True)-f.sum()*.25
        def residual(t):
            p=np.exp(-t*(E-E.min()))
            return p@E/p.sum()-f@length12
        slope=brentq(residual,.1,25.)
        sizes[str((n,chi))]=dict(energy=sum(b),mirror=max(abs(b-b[::-1])),
            bond12=length12.tolist(),windows=vals.tolist(),
            mean=vals[:,0].mean(),pure=vals[:,1].mean(),line=slope)

    target['sizes']=sizes
    return target


def summary(target):
    print("Open XXX chain, doublet equal mixture, measured spin convention σ/2")
    sizes=target['sizes']
    print("N chi E_tot mirror_max 17mean 17pure theta/v_line_L12")
    for name,z in sizes.items():
        print(name, *(f"{z[k]:.8f}" for k in ('energy','mirror','mean','pure','line')))
    for key in ('mean','line'):
        y=[sizes[str((n,80))][key] for n in (39,51,63)]
        x=1./np.array([39,51,63])
        limit=[np.polyfit(x**k,y,1)[1] for k in [1,2]]
        print("intercept",key,"1/N and 1/N^2",*(f"{t:.7f}" for t in limit))
    x=sizes['(51, 80)']
    y=sizes['(51, 48)']
    print('chi drift 17mean bond_max',f"{x['mean']-y['mean']:.7g}",
          f"{max(abs(np.subtract(x['bond12'],y['bond12']))):.7g}")
    d=loadmat("EntropyDelta1p0.mat",simplify_cells=True)
    ent=np.array([v for cell in d['GSExpdata'] if cell.size
                  for l,v in np.atleast_2d(cell) if l==12])
    assert len(ent)==17 and abs(ent.mean()-d['GSExpAvg'][10,1])<1.e-11
    print('released n mean min max sample-SD',len(ent),*(f"{v:.7f}" for v in (
          ent.mean(),ent.min(),ent.max(),ent.std(ddof=1))))
    a=np.array(x['windows'])[:,0]
    print("target min max central16 delta17",*(f"{v:.7f}" for v in (
          min(a),max(a),np.mean(a[1:]),x['mean']-ent.mean())))
    print("L S_mix S_pure S_projected S_ion diagSE_ion maxSE_ion fit_residual theta/v_line")
    for L in (6,8,10,12):
        t=target[str(L)]
        i=t['ion']
        print(L,*(f"{v:.7f}" for v in (t['entropy'],t['entropy_pure'],t['fit_entropy'],
              i['entropy'],i['diag'][-1],i['worst'][-1],t['grade'],t['line'])))
        assert t['grade']<1.e-7 and t['fit_entropy']>=t['entropy']-1.e-7
        assert np.allclose(t['bond'],target['allbond'][17:17+L-1],atol=1.e-10)
    t=target['12'];i=t['ion']
    print('L12 bond, target G_i, ion G_i, diagSE, worstSE')
    for j in range(11):
        print(j+18,*(f"{v:.7f}" for v in (t['bond'][j],i['bond'][j],
              i['diag'][j],i['worst'][j])))
    print('L12 mean_abs_G_gap',f"{np.mean(np.abs(np.subtract(t['bond'],i['bond']))):.7f}")
    print('target beta',*(f"{v:.6f}" for v in t['beta']))
    print('threshold crossed',abs(x['mean']-ent.mean())>.05 and
          abs(x['mean']-ent.mean())>abs(x['mean']-y['mean']))

def check(a,b,path=''):
    if isinstance(a,dict):
        assert a.keys()==b.keys(), path
        for k,v in a.items():check(v,b[k],path+'/'+k)
    else:
        tol=3.e-4 if path.endswith('/beta') else 3.e-5
        assert np.max(abs(np.subtract(a,b)))<tol,path

if __name__=="__main__":
    if '--generate' in sys.argv:
        with open("target.json","w") as f:
            json.dump(run(),f,indent=2)
            f.write("\n")
    with open("target.json") as f: archived=json.load(f)
    if '--verify' in sys.argv:
        fresh=run()
        check(archived,fresh)
        print('DMRG replay passed incl. thermodynamic and chi controls')
    else:
        summary(archived)
