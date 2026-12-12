"""Continuous benchmark from nodal differences, SVD and ordered Weyl products."""
import sys
from pathlib import Path
from itertools import product
import numpy as np

def spectrum(w,h,material):
    x=-np.diff(np.eye(w+1),axis=0)
    y=-np.diff(np.eye(h+1),axis=0)
    curl=np.c_[np.kron(y,np.eye(w)),-np.kron(np.eye(h),x)]
    n,m=curl.shape
    k=np.arange(m)
    g,v=[(np.ones(m),np.ones(m)),(.5*np.ones(m),1.5*np.ones(m)),
         (.5+(k%3)/4,1+((2*k+1)%5)/4)][material]
    H=np.block([[curl.T,-np.diag(g)],[np.zeros((m,n)),np.diag(v)]])
    U,f,_=np.linalg.svd(H,full_matrices=False)
    return f,f*U[0]**2/2

def kernel(freq,weight,times):
    lag=np.subtract.outer(times,times)
    return np.exp(-1j*lag[:,:,None]*freq)@weight

def evaluate(times,areas,b,delta,start,K,W):
    # Extra initial field displacement at index zero has no mount component.
    p=len(times)
    idx=[0]+list(range(p))
    fk=K[np.ix_(idx,idx)]
    fw=W[np.ix_(idx,idx)]
    recoil=np.zeros_like(fk)
    recoil[1:,1:]=np.exp(-1j*np.subtract.outer(times,times))/16
    gram=fk+recoil
    total=b*b*W[0,0].real+[0,delta,delta/2][start]
    work=[]
    for n in range(1,p+1):
        # Each path ends in its last X eigenstate.
        paths=np.array(list(product([1,-1],repeat=n)))
        amp=[np.ones(len(paths))/np.sqrt(2),paths[:,0]/np.sqrt(2),
             (paths[:,0]+1)/2][start].astype(complex)
        for j in range(1,n):
            amp*=(1+paths[:,j]*paths[:,j-1]*np.exp(-1j*delta*(times[j]-times[j-1])))/2
        z=np.zeros((len(paths),p+1))
        z[:,0]=b
        z[:,1:n+1]=paths*areas[:n]
        # <0| D(-source) D(-earliest)...D(latest)...D(source) |0>.
        # BCH normal ordering contributes the strict upper triangle
        # plus half the diagonal for each ordered string.
        seq=np.r_[np.arange(p+1),np.arange(p,-1,-1)]
        mat=gram[np.ix_(seq,seq)]
        ordered=np.triu(mat,1)+np.diag(np.diag(mat))/2
        left,right=np.indices((len(paths),len(paths)))
        v=np.concatenate((-z[left],z[right][...,::-1]),axis=2)
        overlap=np.exp(-np.einsum('ijk,kl,ijl->ij',v,ordered,v))
        joint=amp.conj()[:,None]*amp[None,:]*overlap
        B=np.column_stack((np.ones(len(paths)),paths[:,-1]))/np.sqrt(2)
        rho=B.T@joint.T@B
        assert abs(rho.trace()-1)<1e-10 and np.linalg.norm(rho-rho.conj().T)<1e-10
        matched=joint*(paths[:,-1,None]==paths[None,:,-1])
        field,mount=[(matched*(z@energy@z.T)).sum().real for energy in [fw,recoil]]
        current=delta*rho[1,1].real+field+mount
        work.append(current-total)
        total=current
    return [rho[1,1].real,2*rho[0,1].real,2*rho[0,1].imag,field,mount,*work]

def issue(root):
    out=[]
    record=[]
    for w,h in ((2,3),(4,2),(4,4)):
        for material in range(3):
            freq,weight=spectrum(w,h,material)
            for j in range(2):
                t=np.array([0,(21,37)[j],58])/64
                areas=np.array([4,-6,5] if not j else [4,5,-6])/16
                K=kernel(freq,weight,t)
                W=kernel(freq,weight*freq,t)
                markers=[evaluate(t[i:i+2],areas[i:i+2],0,1,2,
                            K[i:i+2,i:i+2],W[i:i+2,i:i+2])[1] for i in range(2)]
                for b in [0,5/4]:
                    record.append((markers,areas,b,K))
                    for gap in [1,2]:
                        for start in range(3):
                            out.append(evaluate(t,areas,b,gap,start,K,W))
    np.savez_compressed(root/'reference.npz',values=np.array(out))
    np.savez_compressed(root/'packet.npz',**dict(zip(['cosA','areas','b','kernel'],
                                                map(np.array,zip(*record)))))

if __name__=='__main__':issue(Path(sys.argv[1]))
