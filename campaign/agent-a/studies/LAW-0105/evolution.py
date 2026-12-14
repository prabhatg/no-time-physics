"""Real Chebyshev recurrence on the field, four neutral spins in a matrix block."""
from rotor import build
import numpy as np,scipy.sparse as sp,csv
from scipy.special import jv
from scipy.integrate import simpson
from functools import reduce

def product(ds,O,Q):
    return reduce(lambda x,y:sp.kron(x,y,format='csr'),
                  [sp.csr_matrix(O[Q[i]]) if i in Q else sp.eye(d,format='csr') for i,d in enumerate(ds)])
def setup(L,K):
    ds,O,H=build(L,K,tilt=0)
    E=len(ds)-4;dim=int(np.prod(ds[:-4]))
    def spin(Q):return product(ds[-4:],O,{i-E:v for i,v in Q.items()}).toarray()
    field=[sp.csr_matrix((dim,dim)) for _ in range(2*L+1)]
    app=[np.zeros((16,16)) for _ in field];parts=[]
    contacts=[]
    for name,w,x,ops,kind in H:
        if kind=='spin':
            S=w*spin(ops[0][1]);app[x]+=S;parts.append(S)
        elif kind=='contact':
            q=ops[0][1]
            contacts.append((x,product(ds[:-4],O,{i:t for i,t in q.items() if i<E}),
                             w*spin({i:t for i,t in q.items() if i>=E}).diagonal()))
        else:
            for r,Q in ops:field[x]+=w*r*product(ds[:-4],O,Q)
    def operator(weights):
        F=sum(s*x for s,x in zip(weights,field)).tocsr()
        assert np.max(abs(F-F.T))<1e-13
        S=sum(s*x for s,x in zip(weights,app))
        R=[(r,c*weights[x]) for x,r,c in contacts if weights[x]]
        bound=np.max(abs(F).sum(1))+np.linalg.norm(S,np.inf)+sum(np.max(abs(r).sum(1))*abs(c).max() for r,c in R)
        def apply(y):
            z=F@y+y.reshape(-1,16).dot(S.T).reshape(y.shape)
            for r,c in R:z+=(r@y).reshape(-1,16).__mul__(c).reshape(y.shape)
            return z
        return apply,float(bound)
    a=np.zeros((dim,32));a[0,[0,4,8,12]]=1/np.sqrt(8)
    a[:,16:]=product(ds[:-4],O,{L+1:'T'})@a[:,:16]
    assert abs(np.sum(a*a)-1)<1e-12
    read=[spin({E:'X'}),spin({E+1:'X'}),parts[4]+parts[5],parts[6]+parts[7]]
    far=product(ds[:-4],O,{L:'C'}).diagonal()
    loop=sum(r*product(ds[:-4],O,Q) for name,w,x,B,k in H if name=='loop'+str(L-1) for r,Q in B)
    return a,operator,read,far,loop

def states(a,apply,b,t,pad):
    order=int(np.ceil(b*t[-1]+14*np.cbrt(b*t[-1])+20))+pad
    # Form the basis first. Synthesize each requested time independently.
    data=np.empty((order+1,a.size))
    data[0]=a.ravel()
    data[1]=apply(a).ravel()/b
    for k in range(2,order+1):
        data[k]=2/b*apply(data[k-1].reshape(a.shape)).ravel()-data[k-2]
    print('dimension,bound,order',a.size//2,b,order,flush=True)
    co=jv(np.arange(order+1)[None,:],b*t[:,None])*2
    co[:,0]*=.5
    co[:,2::4]*=-1;co[:,1::4]*=-1
    for u in co:
        real=(u[::2]@data[::2]).reshape(a.shape)
        imag=(u[1::2]@data[1::2]).reshape(a.shape)
        yield real,imag

def run(L,K,tilt,ref=0):
    a,mk,read,far,loop=setup(L,K)
    x=np.arange(2*L+1)
    weights=1+.1*tilt*x/(2*L)
    H,b=mk(weights);bare=mk(np.ones_like(x))[0]
    left=mk(weights*(x<=L))[0]
    ts=np.linspace(0,5,41 if ref else 21)
    data=[]
    for t,(re,im) in zip(ts,states(a,H,b,ts,10*ref)):
        rec=[]
        for sign in [1,-1]:
            y=(re[:,:16]-sign*im[:,16:])+1j*(im[:,:16]+sign*re[:,16:])
            hy=H(y);z=left(y)
            def ex(v):return np.vdot(y,v).real
            obs=[ex(y),ex(hy),ex(bare(y)) if tilt else ex(hy),ex(z),2*np.vdot(hy,z).imag]
            obs.extend(ex(y@q) for q in read)
            obs.extend([ex(far[:,None]*y),ex(loop@y)])
            out.writerow([L,K,tilt,ref,t,sign,*obs]);rec.append(obs)
        data.append(rec)
    data=np.array(data)
    dr=abs(data-data[:1]).max((0,1))
    print('L,K,tilt,ref',L,K,tilt,ref,'drift',dr[:3],'peaks',abs(data[:,0,5:]-data[:,1,5:]).max(0),
          'cut Simpson error',np.max(abs(simpson(data[:,:,4],x=ts,axis=0)+data[-1,:,3]-data[0,:,3])),flush=True)
    assert max(dr[:2])<1.e-8
    return data
if __name__=='__main__':
    with open('records.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('L,K,tilt,ref,t,sign,norm,H,bare,left,outflow,A,B,C,D,far,loop'.split(','))
        for L,K in [(1,1),(1,2),(2,1)]:
            for tilt in [0,1]:
                data=run(L,K,tilt)
                if tilt:
                    ref=run(L,K,tilt,1)
                    print('refinement',abs(ref[::2]-data).max(),flush=True)
