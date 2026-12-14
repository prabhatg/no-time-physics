"""Project commutators onto independent product bra/ket pairs. Exact arithmetic."""
import numpy as np,csv
from rotor import build

def residue(A,p):
    # Block Schur reduction using binary64 GEMM on exact small integers.
    # All unreduced intermediates < 2^53 in these dimensions.
    A=np.asarray(A,float,order='C')
    m,n=A.shape
    assert max(m,n)*p*p<2**52
    pivot=[];r=0
    for lo in range(0,n,48):
        hi=min(n,lo+48)
        active=A[r:]
        B=active[:,lo:hi].copy()
        nr=0
        # Compute echelon pivot rows by tracking original row combinations.
        ids=[]
        for j in range(hi-lo):
            sel=np.flatnonzero(B[:,j])
            if not len(sel):continue
            i=sel[0];inv=pow(int(B[i,j]),-1,p)
            ids.append(i);pivot.append(lo+j)
            row=B[i]*inv%p
            q=B[:,j].copy()
            B=(B-q[:,None]*row)%p
            nr+=1
        # Selected original rows span this block. Solve triangular factors by Gauss-Jordan.
        if nr:
            cols=pivot[-nr:]
            P=active[ids,lo:].copy()
            for i,k in enumerate(cols):
                j=k-lo
                P[i]=(P[i]*pow(int(P[i,j]),-1,p))%p
                c=P[:,j].copy();c[i]=0
                P=(P-c[:,None]*P[i])%p
            assert np.array_equal(P[:,np.array(cols)-lo],np.eye(nr))
            W=active[:,cols].copy()
            active[:,hi:]=(active[:,hi:]-W@P[:,hi-lo:])%p
            # Each selected row has become zero, discard only those rows.
            A[r+nr:,hi:]=np.delete(active[:,hi:],ids,axis=0)
            r+=nr
    return pivot

def test(L,K,p,mode,tilt):
    ds,O,H=build(L,K,p,mode,tilt)
    # eliminate identities by omitting last diagonal entry on each factor
    extra=[t for t in H if t[-1] in ('pair','loop','contact')]
    n=sum(d*d-1 for d in ds)+len(extra)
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
    A=np.hstack(blocks);assert A.shape==(N,n) and not np.any(A@coeff%p)
    comm=[int(np.any(A@q%p)) for q in charges]
    piv=residue(A,p)
    print(L,K,mode,tilt,p,n,len(piv),n-len(piv),comm,flush=True)
    return [L,K,mode,tilt,p,n,len(piv),n-len(piv),*comm,' '.join(map(str,sorted(set(range(n))-set(piv))))]
if __name__=='__main__':
    with open('rank.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('L,K,mode,tilt,p,columns,minor,nullity_bound,Zbroken,Pbroken,Mbroken,nonpivot'.split(','))
        for L,K in [(1,1),(1,2),(2,1),(2,2)]:
            for mode,tilt in [('free',0),('free',1),('pins',1),('cut',1)]:
                for p in [1009,2521]:out.writerow(test(L,K,p,mode,tilt))
