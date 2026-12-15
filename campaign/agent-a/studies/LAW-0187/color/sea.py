import numpy as np
from itertools import product
from scipy.linalg import cho_factor,cho_solve
from scipy.sparse import csr_matrix
from math import sqrt
def adj(a): return a.conj().swapaxes(-1,-2)
def tr(a): return a.trace(axis1=-1,axis2=-2)
def norm(a): return abs(a).max()
def block(a): return a.transpose(0,2,1,3).reshape(3*a.shape[0],3*a.shape[1])
def run(dim,start,samples=96,discard=48,save=True,prefix='',reach=False):
    shape=np.array([8,8] if dim==2 else [2,2,2,4])
    if reach: shape[0]=6
    dims=2*shape
    n,v=int(shape.prod()),int(dims.prod())
    rng=np.random.default_rng([187,dim,start])
    I=np.eye(3,dtype=complex)
    def haar(*shape):
        def unit(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)
        def vec():return rng.normal(size=shape+(3,))+1j*rng.normal(size=shape+(3,))
        x=unit(vec());y=vec()
        y=unit(y-x*(x.conj()*y).sum(-1,keepdims=True))
        return np.stack([x,y,np.cross(x,y).conj()],axis=-1)
    full=np.indices(dims).reshape(dim,-1)
    sites=np.indices(shape).reshape(dim,-1)
    shift=lambda j: np.eye(dim,dtype=int)[:,j,None]
    at=lambda a: np.ravel_multi_index(tuple(a),dims,mode='wrap')
    site=lambda a:np.ravel_multi_index(tuple(a),shape,mode='wrap')
    c=at(2*sites);ar=np.arange(n)
    plus=np.array([at(full+shift(j)) for j in range(dim)])
    minus=np.array([at(full-shift(j)) for j in range(dim)])
    cp=np.array([site(sites+shift(j)) for j in range(dim)])
    U=haar(dim,v) if start else np.broadcast_to(I,(dim,v,3,3)).copy()
    masks=[np.where(full.sum(0)%2==a)[0] for a in [0,1]]
    def sweep():
        accept=0
        for j in range(dim):
            for x in masks:
                y=plus[j,x]
                B=0
                for i in range(dim):
                    if i==j:continue
                    a,b=minus[i,x],minus[i,y]
                    B+=U[i,x]@U[j,plus[i,x]]@adj(U[i,y])+adj(U[i,a])@U[j,a]@U[i,b]
                trial=haar(len(x))
                delta=2/3*tr((trial-U[j,x])@adj(B)).real
                take=np.log(rng.random(len(x)))<delta
                U[j,x[take]]=trial[take];accept+=take.sum()
        return accept/(dim*v)
    def plaquette():
        return np.mean([tr(U[j]@U[k,plus[j]]@adj(U[j,plus[k]])@adj(U[k])).real/3
                        for j in range(dim) for k in range(j)])
    pieces=[]
    # Table entries transport outward from a fixed coarse corner to its offset.
    for z in sorted(product([0,-1,1],repeat=dim),key=lambda z:sum(map(abs,z))):
        k=sum(map(abs,z))
        if not k:continue
        p=2*sites+np.array(z)[:,None];s=sites+np.array(z)[:,None]
        terms=[]
        for j,a in enumerate(z):
            if a:
                prev=list(z);prev[j]=0
                terms.append((tuple(prev),j,at(p-shift(j)) if a>0 else at(p),
                              site(s-shift(j)) if a>0 else site(s),a>0))
        pieces.append((z,k,at(p),site(s),terms,sqrt(2**k/3**dim)/2**k,(2/3)**(dim-k)*(1/6)**k))
    def idx(arr):
        return (3*np.array(arr)[:, :,None,None]+np.arange(3)[None,None,:,None]).repeat(3,axis=3).ravel()
    row=idx([u[2] for u in pieces])
    col=(3*ar[:,None,None]+np.arange(3)[None,None,:]).repeat(3,axis=1).ravel()
    col=np.tile(col,len(pieces))
    def coarse():return np.array([U[j,c]@U[j,plus[j,c]] for j in range(dim)])
    def kernels():
        link=coarse()
        base=(0,)*dim
        F={base:I};D={base:I}
        M=np.zeros((n,n,3,3),complex);vals=[]
        for z,k,p,s,terms,f,w in pieces:
            b=g=0
            for prev,j,e,a,pos in terms:
                b=b+(adj(U[j,e]) if pos else U[j,e])@F[prev]
                g=g+(adj(link[j,a]) if pos else link[j,a])@D[prev]
            F[z]=b/k;D[z]=g/k
            vals.append(f*F[z])
            M[s,ar]+=w*D[z]
        A=csr_matrix((np.array(vals).ravel(),(row,col)),shape=(3*v,3*n))
        C=(A.conj().T@A).toarray()
        return [(.01+1.5*(1-d0))*np.eye(3*n)-1.5*H for H,d0 in
                [(C,3**(-dim)),(block(M),(2/3)**dim)]]
    old=U.copy();U[:]=I
    free=.01+1.5*(1-np.prod((2+np.cos(2*np.pi*sites/shape[:,None]))/3,axis=0))
    for H in kernels():assert norm(np.sort(np.repeat(free,3))-np.linalg.eigvalsh(H))<1e-10
    U[:]=old
    for r in range(discard):sweep()
    keys=['accept','plaq'];rows=[]
    for r in range(samples):
        acc=np.mean([sweep() for _ in range(3)])
        vals=[acc,plaquette()]
        Hs=kernels()
        if r==0:
            assert norm(U@adj(U)-I)<1e-10 and norm(np.linalg.det(U)-1)<1e-10
            old=U.copy();g=haar(v);U[:]=g@U@adj(g[plus]);V=g[c]
            for H,J in zip(Hs,kernels()):
                assert norm(J-block(V[:,None]@H.reshape(n,3,n,3).transpose(0,2,1,3)@adj(V)[None,:]))<1e-10
            assert abs(plaquette()-vals[1])<1e-10
            U[:]=old
        link=coarse()
        if reach:
            from orbit import time_hits
            multi=time_hits(U,plus,minus,c)
        for tag,H in zip(['cell','direct'],Hs):
            def add(k,val):
                if r==0:keys.append(tag+'_'+k)
                vals.append(float(val))
            assert norm(H-adj(H))<1e-10
            fac=cho_factor(H)
            G=cho_solve(fac,np.eye(len(H)));ld=2*np.log(fac[0].diagonal().real).sum()
            # Schur elimination on odd temporal slices after reference split.
            K=.01+1.5*(1-(3**(-dim) if tag=='cell' else (2/3)**dim))+.5
            Y=np.eye(len(H))-(K*np.eye(len(H))-H)/K
            even=np.repeat(sites[-1]%2==0,3)
            A=Y[even][:,even];B=Y[even][:,~even];D=Y[~even][:,~even]
            W=np.linalg.inv(D);Z=W@adj(B)
            S=A-B@Z;P=np.linalg.inv(S);Q=-P@adj(Z)
            obs=np.block([[P,Q],[adj(Q),W+Z@P@adj(Z)]])/K
            ix=np.r_[np.where(even)[0],np.where(~even)[0]]
            err=abs(ld-len(H)*np.log(K)-np.linalg.slogdet(D)[1]-np.linalg.slogdet(S)[1])
            add('error',max(err,norm(obs-G[ix][:,ix])))
            assert vals[-1]<1e-9
            add('ld',ld)
            G=G.reshape(n,3,n,3).transpose(0,2,1,3)
            # Neutral density |φ|²/√3. Two-point connected Wick piece and full unsubtracted.
            rho=tr(G[ar,ar]).real/sqrt(3);add('rho',rho.mean())
            for t in [0,1,2]:
                # all relative positions with time difference t
                i,j=np.where((sites[-1,None,:]-sites[-1,:,None])%shape[-1]==t)
                conn=(abs(G[i,j])**2).sum((1,2))/3
                fullcorr=conn+rho[i]*rho[j]
                sign=np.mean((-1.)**(sites[:-1,i]+sites[:-1,j]),axis=0)
                for label,x in [('C',conn),('F',fullcorr)]:
                    add(label+'0t'+str(t),x.sum()/n)
                    add(label+'Pt'+str(t),x@sign/n)
                add('move'+str(t),conn[(j==site(sites+shift(-1)*t+shift(0))[i])].mean())
                add('stay'+str(t),conn[(j==site(sites+shift(-1)*t)[i])].mean())
                # Two-source direct-string and scalar-screened source, same times.
                Utime=np.broadcast_to(I,(n,3,3));later=ar;TV=Utime
                for _ in range(t):
                    if reach:TV=TV@multi[later]
                    Utime=Utime@link[-1,later];later=cp[-1,later]
                pair=tr(Utime@G[later,ar])/3
                add('light'+str(t),pair.real.mean())
                for R in ([1] if dim==4 and not reach else [1,2,3]):
                    Wlist=[];Blist=[]
                    for axis in range(1 if reach else dim-1):
                        j=ar;X=I
                        for _ in range(R):
                            X=X@link[axis,j];j=cp[axis,j]
                        if reach:add('orbit'+str(R)+'t'+str(t),np.mean(tr(X@TV[j]@adj(X[later])@adj(TV)).real/3))
                        Wlist.append(tr(X@Utime[j]@adj(X[later])@adj(Utime)).real/3)
                        ann=tr(Utime@G[later,later[j]]@adj(Utime[j])@G[j,ar])/9
                        Blist.append((pair*pair[j].conj()+ann).real)
                    for label,x in [('W',Wlist),('B',Blist)]:add(label+str(R)+'t'+str(t),np.mean(x))
        rows.append(vals)
    print(dim,start,len(rows),'done',flush=True)
    if save:np.savetxt(prefix+'d%d_%d.dat'%(dim,start),rows,header=' '.join(keys),fmt='%.13g')
if __name__=='__main__':
    for dim in [4,2]:
        for start in [0,1]:run(dim,start)
