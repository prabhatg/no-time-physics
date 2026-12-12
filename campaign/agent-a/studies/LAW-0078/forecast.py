"""Candidate coherent branches, conditional-force meter, and record-only inference."""
import sys
from pathlib import Path
import numpy as np
from lattice import lattice

sx=np.array([[0,1],[1,0]])
I=np.eye(2)
initial=np.array([[1,0],[0,1],[1,1]],complex)
initial[2]/=np.sqrt(2)

def port(x,y,h,den):
    # As in LAW-0077, E lies in the unchanged X block of the repaired L.
    A,S,G,D,m,n,_=lattice(x,y,h,den)
    F=(S-S.T)*den/2
    vals,Q=np.linalg.eigh(1j*F)
    pos=vals>1e-9
    f=vals[pos]
    V=Q[:,pos]
    theta=np.arcsin(f/den)
    assert np.linalg.eigvalsh((S+S.T)/2).min()>0
    assert np.linalg.norm(S@V-V*np.exp(-1j*theta))<1e-10
    assert np.linalg.norm(G@V)<1e-10
    # E = sum u a + u* a†, so exp(-i E) displaces by -i u*
    return -1j*np.sqrt(f)*V[0].conj(),f,theta

def moments(v,a,energies):
    inner=a.conj()@a.T
    d=np.diag(inner).real
    overlap=np.exp(inner-(d[:,None]+d[None,:])/2)
    rho=v.T@overlap.T@v.conj()
    w=(v.conj()@v.T)*overlap
    e=np.array([np.sum(w*((a.conj()*en)@a.T)).real for en in energies])
    return rho,e,overlap

def simulate(kicks,source,turns,gap,init,energies):
    v=initial[[init]].copy()
    a=source[None,:]
    works=[]
    residual=0.
    rho,start,_=moments(v,a,energies)
    for t,k in enumerate(kicks):
        if t:
            v[:,1]*=turns[t-1].conjugate()**gap
        before,_,ov=moments(v,a,energies)
        # Before the force, evaluate the linear work observable σx(b†εa+h.c.).
        wt=((v.conj()@sx)@v.T)*ov
        linear=[2*np.sum(wt*((a@(en*k.conj()))[None,:])).real for en in energies]
        added=linear+np.array([np.vdot(k,en*k).real for en in energies])
        phase=(a.conj()@k).imag
        v=np.concatenate([(v@((I+s*sx)/2))*np.exp(1j*s*phase)[:,None] for s in [1,-1]])
        a=np.concatenate([a+k,a-k])
        rho,end,_=moments(v,a,energies)
        works.append(added+gap*(rho[1,1]-before[1,1]).real*np.array([1,0,1]))
        residual=max(residual,abs(rho.trace()-1),np.linalg.norm(rho-rho.conj().T))
    def report(e):
        return np.array([e[0]+e[1],e[2]+e[1]])
    work=np.array([report(w) for w in works])
    diff=report(end-start)+gap*(rho[1,1].real-(abs(initial[init,1])**2))
    residual=max(residual,max(abs(diff-work.sum(axis=0))))
    return np.array([rho[1,1].real,2*rho[0,1].real,2*rho[0,1].imag,*end[:2],
                     *work[:,0],end[2],*work[:,1],*start[[0,2]],residual])

def transfer(cosA,areas,b,kernel):
    """No shape, timestamps, material index or history identifier."""
    turns=cosA+1j*np.sqrt(1-cosA*cosA)
    phases=np.r_[1,np.cumprod(turns)]
    field=np.linalg.cholesky(kernel).conj()
    modes=np.column_stack((field,-1j*phases/4))
    return np.array([simulate(areas[:,None]*modes,np.r_[b*field[0],0],turns,g,2,
                              np.zeros((3,4)))[1:3] for g in (1,2)])

def run(x,y,h,den):
    u,f,theta=port(x,y,h,den)
    en=np.array([np.r_[f,0],np.r_[0*f,1],np.r_[theta*den,0]])
    vis=abs(u)**2>1e-9
    lo,hi=np.flatnonzero(vis)[[0,-1]]
    meta=[f[lo],f[hi],den*theta[lo],den*theta[hi]]
    out=[]
    for gaps,areas in [([21,37],[.25,-.375,.3125]),([37,21],[.25,.3125,-.375])]:
        r=np.r_[0,np.cumsum(gaps)]*(den//64)
        phase=np.exp(1j*r/den)
        modes=np.column_stack((np.exp(1j*np.outer(r,theta))*u,-1j*phase/4))
        turns=np.exp(1j*np.diff(r)/den)
        for b in [0.,1.25]:
            for g in [1,2]:
                for init in range(3):
                    src=np.r_[b*u,0]
                    out.append(simulate(np.array(areas)[:,None]*modes,src,turns,g,init,en))
                    null=simulate(0*modes,src,turns,g,init,en)
                    assert max(abs(null[5:8]))<1e-10 and abs(null[0]-[0,1,.5][init])<1e-10
                    c=complex(*null[1:3])
                    assert abs(c-(phase[-1]**g if init==2 else 0))<1e-10
    return np.array(out),meta

if __name__=='__main__':
    root=Path(sys.argv[1])
    packet=np.load(root/'packet.npz')
    res={}
    for den in [64,128]:
        rows=[]
        meta=[]
        for x,y in [(2,3),(4,2),(4,4)]:
            for h in range(3):
                data,info=run(x,y,h,den)
                rows.extend(data)
                meta.append(info)
        res[str(den)]=np.array(rows)
        res['m'+str(den)]=np.array(meta)
    res['transfer']=np.array([transfer(c,a,b,k) for c,a,b,k in zip(
        packet['cosA'],packet['areas'],packet['b'],packet['kernel'])])
    np.savez_compressed(root/'forecasts.npz',**res)
