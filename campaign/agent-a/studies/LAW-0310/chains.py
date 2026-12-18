from color import *
rng=np.random.default_rng(3102026)
def count(n):
    m=int(n**.2)
    return m+int((m+1)**5<=n)
def rank(a):return np.argsort(np.argsort(a))
def chains(x,y,m):
    n=len(x);i=rank(x)*m//n;k=rank(y)*m**2//n;cell=i*m*m+k
    order=np.lexsort((x,cell))
    sizes=np.bincount(cell,minlength=m**3)
    r=np.empty(n,dtype=np.int64);r[order]=np.arange(n)-(np.cumsum(sizes)-sizes)[cell[order]]
    _,l,s=np.unique((k-i)*n+r,return_inverse=True,return_counts=True)
    ix=np.lexsort((x,l));same=np.diff(l[ix])==0
    assert max(s)<=m and np.all(np.diff(y[ix])[same]>0)
    return l,ix,s
def fields(x,y,c,marks):
    l,ix,s=c;n=len(x)
    p=np.roll(ix,1)
    prev=np.full(n,-1)
    prev[ix]=np.where(l[p]==l[ix],y[p],-1)
    G=np.tile(I,(n,1,1));E=G.copy()
    for a,b,U in marks:
        j=(x>a)&(y>=b)
        G[j]=U@G[j]
        j&=(prev<b)&(prev>=0)
        E[j]=U@E[j]
    v=E[ix];d=1
    while d<s.max():
        j=np.where(l[ix[d:]]==l[ix[:-d]])[0]+d
        v[j]=v[j]@v[j-d];d*=2
    V=np.empty_like(v);V[ix]=v
    assert np.max(abs(dag(V)@V-I))<1e-9
    return V,G
def measure(c,V,n,m,mask):
    l,ix,s=c
    summed=np.add.reduceat((V*mask[:,None,None])[ix],np.cumsum(s)-s,axis=0)
    return (abs(summed)**2).sum()/(3*n*m)
def marks(x,y,law):
    U=jumps(rng,len(x),1/len(x),law)
    return [(x[i],y[i],U[i]) for i in np.argsort(y) if abs(U[i]-I).max()>1e-13]
def cycles(x,y,R,L):
    # Each pair of horizontal chains can meet the same pair of vertical chains.
    l,ix,s=R;col=L[0];seen={};out=[]
    for d in range(1,s.max()):
        jj=np.where(l[ix[d:]]==l[ix[:-d]])[0]
        for i,j in zip(ix[jj],ix[jj+d]):
            key=(col[i],col[j])
            if key[0]==key[1]:continue
            for a,b in seen.get(key,[]):
                if l[a]==l[i]:continue
                if x[a]<x[i] and x[b]<x[j] and x[b]>x[i] and y[b]<y[i]:out.append((a,b,i,j))
                if x[a]>x[i] and x[b]>x[j] and x[j]>x[a] and y[j]<y[a]:out.append((i,j,a,b))
            seen.setdefault(key,[]).append((i,j))
    return out
def loop(C,R,L):
    a,b,c,d=np.asarray(C).T
    P=L[d]@dag(L[b])@R[b]@dag(R[a])
    Q=R[d]@dag(R[c])@L[c]@dag(L[a])
    return characters(dag(P)@Q)[:,0]
for m in [2,3,4,6,8]:
    n=m**5;x=np.arange(n)
    for rep in range(8):
        y=rng.permutation(x);cs=[chains(x,y,m),chains(y,x,m)]
        mask=(x>=n/4)&(y>=n/4)&(x<3*n/4)&(y<3*n/4)
        h=mask.sum();k=count(h)
        C=cycles(x,y,*cs)
        log('geometry m rep count cycles rankR rankL',m,rep,h,len(C),len(cs[0][2]),len(cs[1][2]))
        if m<4:continue
        B=marks(x,y,'B')
        V=[]
        for t,(a,b) in enumerate([(x,y),(y,x)]):
            c=cs[t];l=chains(a[mask],b[mask],k)
            v,g=fields(x,y,c,B);V.append(v)
            w,f=fields(x[mask],y[mask],l,B)
            assert np.max(abs(g[mask]-f))<1e-9
            if t:v=dag(g)@v;w=dag(f)@w
            log('weak m rep spin active free full restricted rebuilt',m,rep,t,len(B),np.sum(c[2]**2)/(n*m),measure(c,v,n,m,np.ones(n)),measure(c,v,n,m,mask),measure(l,w,h,k,np.ones(h))/8)
        if C:
            H=Haar(rng,n)
            Z=loop(C,*V)
            assert np.max(abs(loop(C,H@V[0],H@V[1])-Z))<1e-9
            assert np.max(abs(loop(C,H,H)-1))<1e-9
            J=fields(x,y,cs[1],marks(x,y,'B'))[0]
            log('loops m rep number mean matched independent',m,rep,len(C),Z.mean(),loop(C,V[0],J).mean())
# Directed input lengths give the singular spectrum exactly.
for m in [4,6,8,10,12,16]:
    n=m**5;x=np.arange(n);y=rng.permutation(n);c=chains(x,y,m)
    for d in [2,32]:
        mask=y<n//d;h=mask.sum();k=count(h)
        L=np.bincount(c[0][mask])/m;L=L[L>0]
        K=chains(x[mask],y[mask],k)[2]/k
        p=max(len(K),len(L))
        sorted_pad=lambda a:np.pad(np.sort(a),(p-len(a),0))
        bound=abs(sorted_pad(L)-sorted_pad(K)).max()
        log('strip m d k rankX rankY purityX purityY normLower',m,d,k,len(L),len(K),L@L/L.sum(),K@K/K.sum(),bound)
