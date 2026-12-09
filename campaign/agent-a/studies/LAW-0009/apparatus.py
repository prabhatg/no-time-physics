"""Independent fundamental/adjoint probes on explicit directed SU(3) links."""
import csv
import json
from pathlib import Path

import numpy as np

BOTTOM = [0,1,2,5,4,3,0]
LEFT = [0,1,4,3,0]
RIGHT = [1,2,5,4,1]
ID = np.eye(3,dtype=complex)
LABELS = ('bright','dark','miss')


def generators():
    basis=[]
    for i,j in ((0,1),(0,2),(1,2)):
        b=np.zeros((3,3),complex)
        b[i,j]=b[j,i]=1
        basis.append(b/np.sqrt(2))
        b=np.zeros((3,3),complex)
        b[i,j],b[j,i]=-1j,1j
        basis.append(b/np.sqrt(2))
    return np.array(basis+[np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)])


BASIS=generators()


def adjoint(u):
    transformed=u[None,:,:]@BASIS@u.conj().T[None,:,:]
    return np.einsum('aij,bij->ab',BASIS.conj(),transformed).real


def frame(rng):
    z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    u,_=np.linalg.qr(z)
    u[:,0]/=np.linalg.det(u)
    return u


def links(k,l,angle,frames):
    a=np.diag(np.exp(1j*np.array([angle,-angle,0.])))
    z=np.exp(2j*np.pi/3)
    bare={(0,1):ID,(1,2):ID,(0,3):ID,(1,4):ID,(2,5):ID,
          (3,4):z**(-k)*a.conj().T,(4,5):z**(-l)*a}
    result={}
    for (s,t),u in bare.items():
        w=frames[t]@u@frames[s].conj().T
        result[s,t]=w
        result[t,s]=w.conj().T
    return result


def travel(edge,path,n):
    w=np.eye(n,dtype=complex)
    for s,t in zip(path,path[1:]):
        w=edge[s,t]@w
    return w


def dark_probability(w):
    dim=len(w)
    # Physical color-singlet interferometer on a transported leg and its conjugate reference.
    singlet=np.eye(dim,dtype=complex).ravel()/np.sqrt(dim)
    isometry=np.kron(w,np.eye(dim,dtype=complex))
    dark=(singlet-isometry@singlet)/2
    return float(np.vdot(dark,dark).real)


def detect(rng,n,p,settings):
    true_dark=rng.random(n)<min(1,max(0,p))
    # A π reference slip swaps ports; its reference mean is the visibility.
    swapped=rng.random(n)<(1-settings['visibility'])/2
    wrong=rng.random(n)<settings['mislabel']
    detected=rng.random(n)<settings['efficiency']
    return np.where(detected,(true_dark^swapped^wrong).astype(int),2)


def main():
    cfg=json.loads(Path('settings.json').read_text())
    true=cfg['truth']
    gauge_rng=np.random.Generator(np.random.PCG64(90121))
    gauge_sets=[[ID]*6]+[[frame(gauge_rng) for _ in range(6)] for _ in range(3)]
    entries=[]
    checks=[]
    for case,seed in zip(cfg['cases'],cfg['seeds'],strict=True):
        rng=np.random.Generator(np.random.PCG64(seed))
        n=cfg['issues']
        k=rng.choice([-1,1],size=n)
        if case=='center-free':
            k[:]=0
            l=np.zeros(n,int)
        elif case in ('fresh','single-loop'):
            l=rng.choice([-1,1],size=n)
        else:
            flip=rng.random(n)<true['opposite_fidelity']
            l=np.where(flip,-k,k) * (-1 if case=='persistent' else 1)
        gs=rng.integers(0,len(gauge_sets),size=n)
        path=LEFT if case=='single-loop' else BOTTOM
        for g,frames in enumerate(gauge_sets):
            ref=links(0,0,true['angle'],frames)
            for ki,li in sorted(set(zip(k,l))):
                count=int(np.count_nonzero((k==ki)&(l==li)&(gs==g)))
                e=links(ki,li,true['angle'],frames)
                ad={key:adjoint(m) for key,m in e.items()}
                f=travel(e,path,3)
                a=travel(ad,path,8)
                fd=dark_probability(f)
                adark=dark_probability(a)
                packed=3*detect(rng,count,fd,true)+detect(rng,count,adark,true)
                raw=np.bincount(packed,minlength=9).reshape(3,3)
                for i,fr in enumerate(LABELS):
                    for j,ar in enumerate(LABELS):
                        entries.append([case,g,int(ki),int(li),fr,ar,int(raw[i,j])])
                p,q=travel(e,LEFT,3),travel(e,RIGHT,3)
                # Check complete adjoint maps for each plaquette, not just their traces.
                maxerr=max(np.max(np.abs(travel(ad,loop,8)-adjoint(travel(ref,loop,3))))
                           for loop in (LEFT,RIGHT))
                checks.append([case,g,int(ki),int(li),fd,adark,
                               1-np.trace(p).real/3,1-np.trace(q).real/3,float(maxerr)])
    for name,header,rows in [
            ('issued.csv',['case','gauge','first','second','fundamental','adjoint','issues'],entries),
            ('matrix-check.csv',['case','gauge','first','second','fund_ideal_dark','adj_ideal_dark',
                                 'left_action','right_action','local_adjoint_max_error'],checks)]:
        with open(name,'w',newline='') as f:
            writer=csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)


if __name__=='__main__':
    main()
