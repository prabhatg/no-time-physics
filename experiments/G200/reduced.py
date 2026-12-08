"""Observer solver: eliminate Gauss constraints, apply a sparse one-layer operator."""
import numpy as np
from scipy.sparse import coo_matrix
from device import scatter,local,field_initial,init,scalar_flux
def solve(exp,n,H,theta,kappa,var):
    nd=len(init(exp,n));states=[(x,i,w) for x in range(n) for i in (0,1) for w in range(5)]
    states += [(0,2,w) for w in range(5)]
    ix={t:i for i,t in enumerate(states)}
    q=np.zeros(len(states)*nd,complex)
    for w,a in field_initial(exp,var).items():
        at=ix[0,2,w]*nd;q[at:at+nd]=a*init(exp,n)
    rows=[];cols=[];vals=[]; ex={}; losses={}
    def flux(x,k,w):return scalar_flux(w-int(k<x))
    for (x,i,w),source in ix.items():
        C=scatter(x,n,theta)
        for o in range(C.shape[0]):
            c=C[o,i]
            if abs(c)<1e-16:continue
            if o==2:
                ex.setdefault((x,w),[]).append((source,c));continue
            s=(-1,1)[o];y=(x+s)%n;edge=x if s>0 else y
            wp=(w-s*int(edge==n-1))%5
            e0,e1=flux(x,edge,w),flux(y,edge,wp)
            u,ks=local(exp,n,x,s,e0,e1,theta,kappa,var)
            dest=ix[y,1-o,wp]
            for r,k in zip(*np.nonzero(u)):
                rows.append(nd*dest+r);cols.append(nd*source+k);vals.append(c*u[r,k])
            if ks:losses.setdefault((x,o,w),[]).append((source,c,ks))
    S=coo_matrix((vals,(rows,cols)),shape=(len(q),len(q))).tocsr()
    rho=np.zeros((2,nd,nd),complex);energy=np.zeros(2);lost=np.zeros(2);front=None;raw=[]
    for t in range(H):
        v=q.reshape(-1,nd);yr=np.zeros(2);dl=np.zeros(2)
        for (x,w),coeff in ex.items():
            psi=sum(c*v[start] for start,c in coeff);p=np.vdot(psi,psi).real;idx=int(x!=0)
            rho[idx]+=np.outer(psi,psi.conj());yr[idx]+=p
            energy[idx]+=p*sum(flux(x,k,w)**2 for k in range(n))/2
        for coeff in losses.values():
            psi=sum(c*v[start] for start,c,ks in coeff)
            for k,op in enumerate(coeff[0][2]):
                a=op@psi;dl[k]+=np.vdot(a,a).real
        lost+=dl
        if front is None and yr[1]>1e-12:front=t
        q=S@q
        raw.append((t,*yr,*dl,np.vdot(q,q).real))
    return rho,energy,lost,front,raw
