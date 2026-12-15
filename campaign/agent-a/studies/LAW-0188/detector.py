from charged import *
from certify import certificate
from gravity.shape import geometry,distort

def detector(d,P,R):
    n=len(R)
    ix=P[:,0].argsort()
    P=P[ix];R=R[np.ix_(ix,ix)]
    m=np.where(abs(P[:,0]-1)+np.linalg.norm(P[:,1:],axis=1)<(.5 if d==2 else .7))[0]
    a,b=certificate(R[np.ix_(m,m)])
    k0=int(.5*len(m)**(1-1/d))
    k=min(len(a),k0)
    U=np.exp(1j*phase(P))
    L=covers(R)
    K=solve(base(d,n,R)*(U if d==4 else extend(L,U)),1,n/volume(d))
    C=1j*(K.T-K.conj())
    assert not np.any(C[~(R|R.T)])
    v,M=eigh(C,driver='evd')
    out=[k0,k]
    assert k>0
    for region in (slice(0,k),slice(-k,None)):
        q=m[np.r_[a[region],b[region]]]
        Y=C[np.ix_(q,q)]
        j=np.linalg.svd(Y,compute_uv=False)[-1]
        assert j>1e-10
        W=(M[q]*v.clip(min=0))@M[q].conj().T
        z=eigvals(W,Y)
        assert abs(z.imag).max()<1e-7
        z=z.real
        assert not ((z>1e-7)&(z<1-1e-7)).any()
        out.extend([j,sum(xlogy(z,abs(z))+xlogy(1-z,abs(1-z)))])
    return out
def fmt(x):return '%.6g(%.3g)'%(x.mean(),x.std(ddof=1)/np.sqrt(len(x)))
if __name__=='__main__':
    for d in D:
        for n in Ns:
            batch=[]
            for r in reps:
                P,R=get(d,n,r)
                z=[detector(d,P,R)]
                if d==4:
                    for u in (.18,-.18):z.append(detector(d,*distort(P,0,u)))
                print(d,n,r,*['%.8g'%x for x in np.ravel(z)])
                batch.append(z)
            a=np.array(batch)
            x,y=a[:,0,3],a[:,0,5]
            print('summary',d,n,'min singular',a[:,:,[2,4]].min(),'shortfalls',np.sum(a[:,:,0]>a[:,:,1]),'entropies',fmt(x),fmt(y),'5% passes',sum(abs(y/x-1)<.05))
            if d==4:
                g=(geometry(0,.18)[0]-geometry(0,-.18)[0])/.36
                for j in [3,5]:
                    v=(a[:,1,j]-a[:,2,j])/.36
                    print('slope target difference',fmt(v),fmt(g*a[:,0,j]),fmt(v-g*a[:,0,j]))
