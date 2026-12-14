"""Build complete battery permutations, restrict to populated energy sectors after checking invariance."""
import itertools as it, numpy as np,json
from scipy.sparse import csr_matrix
from evolve import make
def local(capacity,f,d,k):
    delta=d-f
    if not 0<=k+delta<capacity:return (f,d,k),True
    return (d,f,k+delta),False
def world(n,s,cap,tag,reverse,twirl=False):
    L,z,U=make(n,s)
    # Continuous local waiting in the charge sectors. Integral of site energy / hbar.
    dwell=np.pi/8 if reverse else 0.
    phase=np.array([np.exp(-8j*dwell*(k+a)) for k,m,a,b in L])
    U=phase[:,None]*U
    levels=list(it.product((0,1),(0,1),range(cap)))
    for x in levels:
        y,_=local(cap,*x)
        assert local(cap,*y)[0]==x and sum(x[1:])==sum(y[1:])
    bank=list(it.product(levels,repeat=2))
    # All possible inputs to the writing stage on both registers.
    perms={}
    for a,b in it.product(range(2),repeat=2):
        moves=[]
        for x,y in bank:
            j,fail=local(cap,x[0]^a,x[1],x[2])
            k,miss=local(cap,y[0]^b,y[1],y[2])
            moves.append((bank.index((j,k)),int(fail or miss)))
        assert len(set(i for i,_ in moves))==len(bank)
        perms[a,b]=moves
    out=np.zeros((12,5))
    echo=0.; active=0
    for r,t in it.product((0,1),repeat=2):
        # Charge invariant for each D and its finite work ladder.
        inds=[i for i,(x,y) in enumerate(bank) if sum(x[1:])==r+1 and sum(y[1:])==t+1]
        codes=list(it.product(range(len(L)),inds))
        dim=len(codes);m=len(inds)
        ix={v:i for i,v in enumerate(codes)}
        metric=[];cols=[];rows=[];amps=[];logs=[];charges=[]
        for i,(u,k) in enumerate(codes):
            x,y=bank[k]
            left,right,a,b=L[u]
            d=x[1]+y[1]
            metric.append([(-1)**(a+b),(-1)**d,d,(2-x[2]-y[2])*np.log(15)])
            logs.append([0,2*x[2]+y[2] if cap==2 else 3*x[2]+y[2],x[2]+y[2]][tag])
            charges.append(left+a)
            for v in np.flatnonzero(abs(U[:,u])>1e-12):
                h,j=L[v][-2:]
                end,fail=perms[h,j][k]
                assert end in inds
                rows.append(ix[v,end]);cols.append(i)
                amps.append(U[v,u]*np.exp(-1j*(.21*(sum(x[1:]))+.73*(sum(y[1:]))+.41*(n+1))))
        G=csr_matrix((amps,(rows,cols)),shape=(dim,dim))
        mask=np.equal.outer(logs,logs)
        E=np.array(metric)
        failflag=np.zeros(dim)
        for v,k in codes:
            h,j=L[v][-2:]
            q,fail=perms[h,j][k]
            failflag[ix[v,q]]=fail
        # Each column labels a possible F preparation in this block.
        initial=np.zeros((dim,4),complex)
        for f,g in it.product((0,1),repeat=2):
            k=bank.index(((f,r,1),(g,t,1)))
            initial[inds.index(k)::m,2*f+g]=z*np.sqrt(15**(4-r-t-f-g)/16**4)
        rho=initial@initial.conj().T
        for j in range(12):
            rho=(G@(G@rho).T.conj()).T.conj()*mask
            if twirl and j==0:rho*=np.equal.outer(charges,charges)
            p=rho.diagonal().real
            out[j,:4]+=p@E
            out[j,4]+=p@failflag
        # Probability of returning to the launched pure signal+token state, any memory.
        R=G.getH().tocsr()
        for j in range(12):rho=(R@(R@rho).T.conj()).T.conj()
        echo+=float(z@np.trace(rho.reshape(len(z),m,len(z),m),axis1=1,axis2=3).real@z)
        active+=float(np.trace(rho).real)
    assert abs(active-1)<1e-9
    if not tag and not twirl:assert abs(echo-1)<1e-9
    return out,echo
if __name__=='__main__':
    data=[]
    for n in (2,4,6):
        for s in (1,-1):
            trials=[]
            for args in [(3,0,False),(3,1,False),(3,2,False),(2,0,False),(3,0,True),
                         (3,0,False,True),(3,0,True,True)]:
                a,b=world(n,s,*args)
                trials.append([a.round(11).tolist(),round(b,11)])
            data.append(trials)
    print(json.dumps(data,separators=(',',':')))
