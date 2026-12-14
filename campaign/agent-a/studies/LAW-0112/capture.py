"""Continuous readout. No-click propagation plus integrated jump effects."""
from pointer import *
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson
def simulate(job):
    np.random.seed(112)
    L,t0,site,setting,factor=job
    bands=4;duration=t0*lapse[site];gamma=pi*sqrt(L);deadline=7.65/t0
    K,w=marker(L)
    X,H=pulses.orbital(site,bands)
    d=len(H)
    theta=pi/4 if site==0 else np.arccos((1-2*setting)/sqrt(3))/2
    op=np.kron(X,np.eye(9,k=1)+np.eye(9,k=-1))
    occ=np.array([4] if site==0 else [1,2,3,4])
    ids=np.stack([occ,9*bands+occ-1],axis=1).ravel()
    B=np.zeros((d*(L+1),len(ids)),complex);B[ids,np.arange(len(ids))]=1
    generator=-1j*(kron(K,eye(d),format='csr')+diags(np.tile(H*duration/h,L+1))+
             kron(diags(w),csr_matrix(op),format='csr')*theta*factor)
    terminal=np.r_[np.zeros(L*d),np.ones(d)]
    generator-=diags(terminal*gamma/2)
    # Chunked propagation to bound memory use. Keep only the terminal slice.
    order=128
    tail=[B[-d:]]
    for j in range(8):
        U=expm_multiply(generator,B,start=0.,stop=deadline/8,num=order//8+1,traceA=generator.diagonal().sum())
        tail.extend(U[1:,-d:].copy())
        B=U[-1].copy()
    Z=np.array(tail)
    signs=np.repeat([1.,-1.],d//2)
    leakage=np.tile(np.repeat(np.arange(bands)>0,9),2)
    captured=gamma*(Z.conj().transpose(0,2,1)@Z)
    minus=gamma*(Z.conj().transpose(0,2,1)@(Z*(1-signs)[None,:,None]))
    lost=gamma*(Z.conj().transpose(0,2,1)@(Z*leakage[None,:,None]))
    unresolved=B.conj().T@B
    result={}
    for stride in [1,2]:
        integral=lambda a:simpson(a[::stride],dx=deadline*stride/order,axis=0)
        check=abs(integral(captured)+unresolved-np.eye(len(ids))).max()
        full=np.array([np.eye(len(ids))-integral(minus),np.eye(len(ids))-integral(minus),
             integral(lost),unresolved,integral(captured*np.linspace(0,7.65,order+1)[:,None,None]),integral(captured),np.zeros_like(unresolved)])
        for ix,n in enumerate(occ):
            for k in ([0,1] if site==0 else [setting]):
                phase=(1j*np.exp(1j*pi/2 if not site and k else 0j))**np.array([n,n-1])
                sl=slice(2*ix,2*ix+2)
                result[stride,site,k,n]=full[:,sl,sl]*phase[None,:,None]*phase.conj()[None,None,:]
        result[stride]=check
    return job,result
def free():
    f,w=table('free','L nominal scale deadline unobserved')
    for L,t in product([32,128],[7.5,6.3]):
        K,z=marker(L)
        for fac in [.25,.5,.75,1.,1.5,2.,4.,8.]:
            G=-1j*K.toarray();G[-1,-1]-=pi*sqrt(L)*fac/2
            for stop in (7.65,10.,14.):
                q=expm(G*stop/t)[:,0]
                w([L,t,fac,stop,np.vdot(q,q).real])
    f.close()
if __name__=='__main__':
    free()
    f,w=table('capture','L nominal slices S E00 E01 E10 E11 leakA0 leakA1 leakB0 leakB1 missA0 missA1 missB0 missB1 averageClickA averageClickB balance')
    jobs=product([32,128],[7.5,6.3],[(0,0),(1,0),(1,1)],[.99,1.,1.01])
    with Pool(5) as pool:
        cache={}
        for job,r in pool.imap(simulate,[(L,t,j,k,a) for L,t,(j,k),a in jobs]):
            L,t,site,setting,factor=job
            for key,z in r.items():
                if isinstance(key,tuple):cache[key]=cache.get(key,0)+(.5 if factor==1 else .25)*z
                else:cache[key]=max(cache.get(key,0),z)
            if setting==1 and factor==1.01:
                for stride in [2,1]:
                    ops={k[1:]:v for k,v in cache.items() if isinstance(k,tuple) and k[0]==stride}
                    vals=score(L,ops)
                    row=[L,t,128//stride,vals[0],*vals[2:14],vals[14]/vals[16],vals[15]/vals[17],cache[stride]]
                    print(*row,flush=True);w(row)
                cache={}
    f.close()
