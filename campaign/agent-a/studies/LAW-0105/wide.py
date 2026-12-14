from rank import residue,build,np,csv
def test(L,K,p,mode,tilt):
    ds,O,H=build(L,K,p,mode,tilt)
    # eliminate identities by omitting last diagonal entry on each factor
    extra=[t for t in H if t[-1] in ('pair','loop','contact')]
    n=sum(d*d-1 for d in ds)+len(extra)
    edges=[(0,2),(0,3),(1,2),(1,3),(0,4),(1,5),(0,6),(1,7)]
    assert L==K==1
    n+=sum((ds[i]**2-1)*(ds[j]**2-1) for i,j in edges)-8
    N=n+52
    rng=np.random.default_rng(105+17*K+31*L+p)
    v=[];u=[]
    for d in ds:
        a,b=rng.integers(0,p,(2,N,d))
        a[:,0]=1;b[:,0]=(1-(a[:,1:]*b[:,1:]).sum(1))%p
        v.append(a);u.append(b)
    lv={};rv={};ev={}
    def read(i,key):
        if (i,key) not in ev:
            lv[i,key]=u[i]@O[key]%p
            rv[i,key]=v[i]@O[key].T%p
            ev[i,key]=(lv[i,key]*v[i]).sum(1)%p
        return ev[i,key]
    def prod(seq,x=1):
        for a in seq:x=x*a%p
        return x
    left=[np.zeros_like(a) for a in u];right=[np.zeros_like(a) for a in v]
    W=[]
    for name,h,x,ops,kind in H:
        for f,B in ops:
            w=(f*h)%p
            W.append((B,w))
            for i,t in B.items():
                c=prod((read(j,r) for j,r in B.items() if j!=i),np.full(N,w))
                read(i,t)
                left[i]=(left[i]+c[:,None]*lv[i,t])%p
                right[i]=(right[i]+c[:,None]*rv[i,t])%p
    blocks=[]
    def outer(a,b):return (a[:,:,None]*b[:,None,:]).reshape(N,-1)
    coeff=[];charges=[[],[],[]]
    for i,d in enumerate(ds):
        blocks.append((outer(left[i],v[i])-outer(u[i],right[i]))[:,:-1]%p)
        def flat(R):return ((R-np.eye(d,dtype=int)*R[-1,-1]).ravel()[:-1])%p
        A=sum(w*O[B[i]] for B,w in W if len(B)==1 and i in B)
        coeff.extend(flat(A))
        for row,op in zip(charges,'zpm'):
            row.extend(flat(O[op+'0']+O[op+'1'] if d>2 else np.zeros((d,d),int)))
    def pair(i,a,b):return (lv[i,a]*rv[i,b]).sum(1)%p
    for name,h,x,ops,kind in extra:
        coeff.append(h)
        col=np.zeros(N,dtype=int)
        for f,Q in ops:
            for B,w in W:
                common=B.keys()&Q.keys()
                if not common:continue
                c=prod((read(i,t) for i,t in B.items() if i not in common),w*f%p)
                c=prod((read(i,t) for i,t in Q.items() if i not in common),c)
                y=prod(pair(i,B[i],Q[i]) for i in sorted(common))
                z=prod(pair(i,Q[i],B[i]) for i in sorted(common))
                col=(col+c*(y-z))%p
        blocks.append(col[:,None])
        for row in charges:row.append(0)
    # Drop the original pair and contact columns. They lie in these pair spaces.
    blocks=blocks[:len(ds)]+[col for col,t in zip(blocks[len(ds):],extra) if t[-1]=='loop']
    base=[outer(a,b)[:,:-1]%p for a,b in zip(u,v)]
    for i,j in edges:
        D=outer(blocks[i],base[j])+outer(base[i],blocks[j])
        def delta(i,k,side):
            single=outer(lv[i,k],v[i]) if side else outer(u[i],rv[i,k])
            return (single[:,:-1]-read(i,k)[:,None]*base[i])%p
        for B,w in W:
            if i in B and j in B:
                c=prod((read(k,t) for k,t in B.items() if k not in (i,j)),np.full(N,w))
                for side in [0,1]:
                    D+=(1 if side else -1)*c[:,None]*outer(delta(i,B[i],side),delta(j,B[j],side))
        blocks.append(D%p)
    A=np.hstack(blocks)
    assert A.shape==(N,n)
    piv=residue(A,p)
    print(mode,p,n,len(piv),n-len(piv),sorted(set(range(n))-set(piv)),flush=True)
for mode in ['free','pins']:test(1,1,1009,mode,1)
