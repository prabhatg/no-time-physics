"""Forward charge-shell scattering, with two-site, tag, spare and record indices."""
import numpy as np
from itertools import product
def rotation(theta):
    return np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
def transform(v,gate):
    return np.einsum('ij,abj...->abi...',gate.astype(v.dtype),v)
J=np.array([[0,-1],[1,0]])
def contact(v,g,site,U):
    # Last axis is carrier, initial and final states both explicit.
    out=v.copy()
    lo=[slice(None)]*(v.ndim-1)
    hi=lo.copy()
    lo[site]=slice(None,-g)
    hi[site]=slice(g,None)
    x=tuple(hi+[0])
    y=tuple(lo+[1])
    A,B=v[x],v[y]
    if site==0:
        out[x]=(A-transform(B,U.conj().T))/np.sqrt(2)
        out[y]=(transform(A,U)+B)/np.sqrt(2)
    else:
        out[x]=(A-B)/np.sqrt(2)
        out[y]=(A+B)/np.sqrt(2)
    return out
def empty(v):return np.stack([v,np.zeros_like(v)],axis=-1)
def norm(v):return float(np.vdot(v,v).real)
def issue(z,k,l,N=4,dtype=np.complex128,target=False):
    mass,c,beta,o,sig,a,mode=z
    D=rotation(o*sig*np.arccos(c))*np.exp(1j*o*beta)
    v=np.zeros((10,10,2,2,3),dtype)
    v[6,3,0,0,0]=1
    residual=0.
    def audit(w,prior,carriers):
        nonlocal residual
        # Sum spectator indices. Disallow any support with a wrong global sector.
        dist=np.sum(abs(w)**2,axis=(2,3,4))
        labels=np.indices(dist.shape)
        n,m=labels[:2]
        q=prior+sum(g*t for g,t in zip(carriers,labels[2:],strict=True))
        ps,pr=o*(n-6),o*(m-3)
        ke=lambda P:((P/2+1)**2+(P/2-1)**2)/(2*mass)
        internal=lambda t,P:8*t+10-P**2/(4*mass)-1/mass
        assert min(internal(n,ps).min(),internal(m,pr).min())>=0
        Et=internal(n,ps)+internal(m,pr)+ke(ps)+ke(pr)+8*q
        Pt=ps+pr+o*q
        active=dist>0
        if active.any():
            residual=max(residual,float(np.max(abs(Et[active]-92))),float(np.max(abs(Pt[active]))))
    def balanced(x,y): 
        nonlocal residual
        residual=max(residual,abs(norm(x)-norm(y)))
    for i,bit in enumerate([k,l]):
        w=contact(empty(v),1,0,np.eye(2))
        audit(w,k if i else 0,[1])
        y=contact(w,1,1,None)
        audit(y,k if i else 0,[1])
        balanced(v,w);balanced(w,y)
        v=y[...,bit]
    prob=norm(v)
    v/=np.sqrt(prob)
    if mode!='sham':
        v[4:5]=transform(v[4:5],rotation(np.arccos(a)))
    if mode=='undo':v[4:5]=transform(v[4:5],rotation(-np.arccos(a)))
    if mode=='swap':v=v.swapaxes(2,3).copy()
    if mode!='open':
        for j in range(3):
            v[6-j]=np.roll(v[6-j],j if mode=='full' else j%2,axis=-1)
    audit(v,k+l,[])
    counts=np.sum(abs(v)**2,axis=(2,3,4))
    energies=[float((counts*(P**2/(4*mass)+1/mass)).sum())
              for P in [np.arange(10)[:,None]-6,np.arange(10)[None,:]-3]]
    spare=float(np.sum(abs(v[:,:,:,1,:])**2))
    phase=np.exp(2j*np.pi*np.arange(N)/N)
    direct=contact(empty(v),2,0,D)
    balanced(v,direct);audit(direct,k+l,[2])
    if target:
        table=[]
        for t in phase:
            y=direct.copy();y[...,1]*=t
            w=contact(y,2,1,None)
            balanced(v,w);audit(w,k+l,[2])
            table.append([norm(w[...,s]) for s in range(2)])
        return dict(ports=table,err=residual)
    # Force excitation and absorption on witness successes only.
    b=contact(np.stack([np.zeros_like(v),direct[...,1]],axis=-1),2,1,None)[...,0]
    pair=contact(empty(v),1,0,np.eye(2))
    audit(pair,k+l,[1])
    pair=contact(empty(pair),1,0,np.eye(2))
    balanced(v,pair);audit(pair,k+l,[1,1])
    def receive(pair):
        first=contact(pair.swapaxes(-1,-2),1,1,None).swapaxes(-1,-2)
        return contact(first,1,1,None)
    def compare(arm,double):
        A=2*arm/np.sqrt(5)
        B=-double/np.sqrt(5)
        return [[norm((A+q*t*B)/np.sqrt(2)) for q in (1,-1)] for t in phase]
    def record(w):
        arm=np.zeros_like(w)
        arm[...,1,1]=w[...,1,1]
        aout=receive(arm)[...,0,0]
        audit(aout,k+l,[]);audit(b,k+l,[])
        witness=compare(aout,b)
        table=[]
        for q,t in product(phase,repeat=2):
            h=w.copy()
            h[...,1,:]*=q
            h[...,1]*=t
            out=receive(h)
            balanced(v,out)
            if q==phase[0] and t==phase[0]:audit(out,k+l,[1,1])
            table.append([[norm(out[...,i,j]) for j in (0,1)] for i in (0,1)])
        return dict(scan=table,order=witness)
    plain=record(pair)
    pair[...,1,1]=transform(pair[...,1,1],J)
    crossed=record(pair)
    return dict(plain=plain,crossed=crossed,prob=prob,kinetic=energies,
                spare=spare,loss=np.sum(counts,axis=1)[4:7][::-1].tolist(),err=residual)
