from wilson import gamma, np, sys, coo_matrix,zgetrf
import ctypes as c
from itertools import combinations
p=c.CDLL(sys.argv[1]+'/exact.so')
p.proposal.argtypes=[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS'),c.c_double,c.c_int]
m=float(sys.argv[2])
hot=int(sys.argv[3])
seed=18200000+int(1e5*m)+100000*hot
rng=np.random.default_rng(seed)
p.init(seed)
b=np.cosh(8*np.arcsinh(m/2))
A=(rng.random((256,4))-.5)*2*np.pi*hot
coords=np.indices((4,)*4).reshape(4,-1)[::-1]
src=np.arange(256)
dst=np.array([src+4**i*(1-4*(u==3)) for i,u in enumerate(coords)])
pairs=list(combinations(range(4),2))
pos=np.argsort(np.argsort(coords.sum(0)%2,kind='stable'))
def setup():
    row=[];col=[];weight=[];link=[]
    for i in range(4):
        for sign in [1,-1]:
            a,d=(src,dst[i]) if sign==1 else (dst[i],src)
            E=-(np.eye(4)-sign*gamma[i])/2
            u,v=np.nonzero(E)
            row.extend((4*pos[a,None]+u).ravel())
            col.extend((4*pos[d,None]+v).ravel())
            weight.extend(((1-2*((i==3)&(coords[i]==3)))[:,None]*E[u,v]).ravel())
            link.extend(np.repeat((0 if sign==1 else 1024)+4*src+i,len(u)))
    return np.array(row),np.array(col),np.array(weight),np.array(link)
row,col,weight,link=setup()
def logdet(A,check=False):
    H=coo_matrix((weight*np.exp(1j*np.r_[A.ravel(),-A.ravel()])[link],(row,col)),shape=(1024,1024)).tocsr()
    D=(-H[512:,:512]@H[:512,512:]/4.1).toarray(order='F')
    D[np.diag_indices(512)]+=4.1
    lu,ip,err=zgetrf(D,overwrite_a=True)
    assert err==0
    z=lu.diagonal()
    assert abs(np.exp(1j*np.angle(z).sum())*(-1)**int((ip!=np.arange(512)).sum())-1)<1e-8
    value=np.log(abs(z)).sum()+512*np.log(4.1)
    if check:assert abs(np.linalg.slogdet(H.toarray()+4.1*np.eye(1024))[1]-value)<1e-8
    return value
def obs(A):
    P=np.array([A[:,i]+A[dst[i],j]-A[dst[j],i]-A[:,j] for i,j in pairs])
    v=np.cos(P)
    g=np.sin(P)/(b-v)
    h=np.mean(v/(b-v)-g*g)-np.mean(g.sum(1)**2)/256
    f=np.angle(np.exp(1j*P))/(2*np.pi)
    def diff(i,j,k):
        w=f[pairs.index((j,k))]
        return w[dst[i]]-w
    q=np.array([diff(i,j,k)-diff(j,i,k)+diff(k,i,j) for i,j,k in combinations(range(4),3)])
    assert abs(q-np.rint(q)).max()<1e-12
    out=[]
    for i in range(3):
        F=np.sin(P[[pairs.index(tuple(sorted((i,j)))) for j in range(3) if i!=j]])
        a=np.sum((F*np.exp(.5j*np.pi*coords[i])).reshape(2,4,64),2)/8
        out.extend((np.fft.ifft(abs(np.fft.fft(a))**2).real.mean(0)/4)[:3])
    return [v.mean(),abs(q).mean(),h,((f.sum(1)/16)**2).sum(),*out]
p.proposal(A,b,4800)
w=logdet(A,True)
for t in range(-256,512):
    B=A.copy()
    moves=p.proposal(B,b,6)
    x=logdet(B)
    ok=np.log(rng.random())<x-w
    if ok:A,w=B,x
    print(t,int(ok),moves*int(ok),*('%.9f'%a for a in [w,*obs(A)]))
