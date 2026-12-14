"""Continuous readout. No-click propagation plus integrated jump effects."""
from pointer import *
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson
def simulate(job):
    np.random.seed(112)
    width,t0,site,setting,factor=job
    L=128
    bands=8;duration=t0*lapse[site];gamma=pi*sqrt(L);deadline=7.65/t0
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
    rates=(2 if width==4 else 3.75)*(1-np.arange(width-1,-1,-1)/width)**2
    terminal=np.r_[np.zeros((L+1-width)*d),np.repeat(rates,d)]
    generator-=diags(terminal*gamma/2)
    # Chunked propagation to bound memory use. Keep only the terminal slice.
    order=256
    tail=[B[-width*d:]]
    for j in range(8):
        U=expm_multiply(generator,B,start=0.,stop=deadline/8,num=order//8+1,traceA=generator.diagonal().sum())
        tail.extend(U[1:,-width*d:].copy())
        B=U[-1].copy()
    Z=np.array(tail)*np.repeat(np.sqrt(rates),d)[None,:,None]
    signs=np.tile(np.repeat([1.,-1.],d//2),width)
    leakage=np.tile(np.repeat(np.arange(bands)>0,9),2*width)
    captured=gamma*(Z.conj().transpose(0,2,1)@Z)
    minus=gamma*(Z.conj().transpose(0,2,1)@(Z*(1-signs)[None,:,None]))
    lost=gamma*(Z.conj().transpose(0,2,1)@(Z*leakage[None,:,None]))
    unresolved=B.conj().T@B
    result={}
    for stride in [1]:
        integral=lambda a:simpson(a[::stride],dx=deadline*stride/order,axis=0)
        check=abs(integral(captured)+unresolved-np.eye(len(ids))).max()
        rec=[]
        for m in range(width*2):
            A=Z[:,m*d//2:(m+1)*d//2]
            rec.append(gamma*integral(A.conj().transpose(0,2,1)@A))
        full=np.array([np.eye(len(ids))-integral(minus),np.eye(len(ids))-integral(minus),
             integral(lost),unresolved,integral(captured*np.linspace(0,7.65,order+1)[:,None,None]),integral(captured),np.zeros_like(unresolved),*rec])
        for ix,n in enumerate(occ):
            for k in ([0,1] if site==0 else [setting]):
                phase=(1j*np.exp(1j*pi/2 if not site and k else 0j))**np.array([n,n-1])
                sl=slice(2*ix,2*ix+2)
                result[stride,site,k,n]=full[:,sl,sl]*phase[None,:,None]*phase.conj()[None,None,:]
        result[stride]=check
    return job,result
def validation(ops,schema,phase,log):
    c=Setup(split=(schema=='split'))
    prep={n:prepare(128,n)[0] for n in range(1,5)}
    E=np.zeros((2,2));reports=np.zeros((2,2,9))
    both=np.zeros_like(E);leak=np.zeros_like(E);active=np.zeros(2)
    for n,arm,got,p in records(c):
        if not n or not arm:
            E+=p;reports[:,:,8]+=p
            continue
        active+=p*np.array([got,1.])
        B=prep[n] if schema in ('local','split') else np.einsum('ijil->jl',pair(c,n,schema,phase).reshape(2,2,2,2))
        r=(np.kron(prep[4],B)*channel(c,n,got)[0]).reshape(2,2,2,2)
        op=np.array([[ops[1,j,k,count] for k in range(2)] for j,count in enumerate((4,n))])
        if not got:
            op[0]=0;op[0,:,:2]=np.eye(2);op[0,:,3]=np.eye(2)
        E+=p*np.einsum('ijkl,aki,blj->ab',r,op[0,:,0],op[1,:,0]).real
        both+=p*np.einsum('ijkl,aki,blj->ab',r,op[0,:,5],op[1,:,5]).real
        loc=np.stack([np.einsum('ijkj->ik',r),np.einsum('ijil->jl',r)])
        stats=np.einsum('sij,saxji->sax',loc,op).real
        reports[:,:,:8]+=p*stats[:,:,7:]
        reports[:,:,8]+=p*stats[:,:,3]
        leak+=p*stats[:,:,2]
    assert abs(reports.sum(axis=-1)-1).max()<2e-5
    H=0
    for j,k in product(range(2),repeat=2):
        raw=reports[j,k]
        log([schema,phase,j,k,*raw,raw.sum()])
        H+=entropy(raw/raw.sum())/2
    return [schema,phase,*E.ravel(),E.ravel()@[1,1,1,-1],*both.ravel(),both.mean(),
            max(((reports[:,:,8]-1+active[:,None])/active[:,None]).flat),
            max((leak/active[:,None]).flat),H]
if __name__=='__main__':
    jobs=product([128],[7.5],[(0,0),(1,0),(1,1)],[.99,1.,1.01])
    cache={}
    with Pool(5) as pool:
        for job,r in pool.imap(simulate,[(4,t,j,k,a) for L,t,(j,k),a in jobs]):
            for key,z in r.items():
                if isinstance(key,tuple):cache[key]=cache.get(key,0)+(.5 if job[-1]==1 else .25)*z
                else:cache[key]=max(cache.get(key,0),z)
            print(*job,'balance',r[1],flush=True)
    f,w=table('check','rule angle E00 E01 E10 E11 S done00 done01 done10 done11 complete missActive leakActive bits')
    a,l=table('records','rule angle site setting pos1 neg1 pos2 neg2 pos3 neg3 pos4 neg4 absent sum')
    for s,p in [('local',0),('split',0),('direct',0),('direct',pi/2),('direct',-pi/2),('random',0)]:
        z=validation(cache,s,p,l)
        print(*z,flush=True);w(z)
    f.close();a.close()
