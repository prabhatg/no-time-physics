from solve import Box,np,Path,sys,picks
from itertools import combinations
b=Box()
d=Path(sys.argv[1])
T=b.T
def fmt(a):
    return ' '.join('%.7g'%x for x in np.ravel(a))
def observables(A):
    P=b.faces(A)
    f=np.angle(np.exp(1j*P))/(2*np.pi)
    idx={p:i for i,p in enumerate(combinations(range(4),2))}
    def diff(i,j,k):
        z=f[idx[j,k]]
        return z[b.dst[i]]*b.flip[i]-z
    defects=np.array([diff(i,j,k)-diff(j,i,k)+diff(k,i,j) for i,j,k in combinations(range(4),3)])
    assert np.max(abs(defects-np.rint(defects)))<1e-10
    out=[np.cos(P).mean(),abs(defects).mean()]
    # Temporal Polyakov phases. x+4 is the conjugate copy.
    p=A[:,3].reshape(b.shape).sum(axis=0)
    p=np.concatenate([p,-p],axis=2)
    for q in [1,2]:
        for s in [(0,0,1),(0,1,0),(0,0,2),(0,2,0),(0,1,1),(0,1,2)]:
            a=np.mean([np.cos(q*(p-np.roll(p,k,(0,1,2)))).mean() for k in [s,(s[1],s[0],s[2])]])
            out.append(a)
    # Magnetic 2x2 matrix at common C-odd momenta.
    ds=np.sum(4*np.sin(b.k[:4]/2)**2,1)
    h=P[[0,1,3]]
    z=np.stack([np.sin(2*h),2*np.sin(h)]).reshape(2,3,T,64)@b.waves[:4].T
    for t in range(5):
        C=np.einsum('aitk,bitk->abk',z,np.roll(z.conj(),t,2)).real/(2*T*ds)
        out.extend(np.stack([C[0,0],.5*(C[0,1]+C[1,0]),C[1,1]]).ravel())
    # Temporal lag interference of an equal-slice loop tag, no external drive.
    for q in [1,2]:
        W=np.exp(2j*q*P[3].reshape(T,64))
        out.extend([(W*np.roll(W.conj(),t,0)).real.mean() for t in range(3)])
    return np.array(out)
def av(a):return np.stack([a[...,0],(a[...,1]+a[...,2])/2,a[...,3]],-1)
def eff(A,i):return np.arccosh((A[i+1]+A[i-1])/(2*A[i]))
k=b.k[[0,1,3]]
def predicted(mass):
    w=np.exp(mass)+np.sum(1-np.cos(k),1)
    return np.arccosh((1+w*w+np.sum(np.sin(k)**2,1))/(2*w))
d0=np.sum(4*np.sin(k/2)**2,1)
light=2*np.arcsinh(np.sqrt(d0)/2)
np.seterr(invalid='ignore',divide='ignore')
# Spatial inverse Laplacian for C* in x.
kx=np.pi*(2*np.arange(4)+1)/4
ky=np.pi*np.arange(4)/2
K=np.stack(np.meshgrid(kx,ky,ky,indexing='ij'),-1)
def pot(v):
    return np.mean(np.cos(K@np.array(v))/np.sum(4*np.sin(K/2)**2,3))
ds0=np.array([pot([0,0,0])-pot(v) for v in [(1,0,0),(0,1,0),(2,0,0),(0,2,0),(1,1,0),(2,1,0)]])
def energy(r):
    a=r[1:33].reshape(8,4).T
    f=r[38+14:38+74].reshape(5,3,4)
    out=[]
    for t in [2,3]:
        c=eff(a,t-1);g=eff(av(f[:,0,:]),t);sec=np.sqrt(av(c[:4])**2-c[4]**2)
        out.extend(np.r_[c,g,sec/g,sec/light,av(c[:4])-predicted(c[4]),eff(r[33:38],t)])
    p=r[40:52].reshape(2,6)
    V=-np.log(p)/T
    out.extend(np.r_[V.ravel(),4*np.pi*ds0/V[1],(V[1]/(4*V[0])),r[-6:]])
    return np.array(out)
def report(key,X):
    w=np.exp(X[:,0]-np.max(X[:,0]));w/=w.sum()
    m=w@X
    v=energy(m)
    def jk(n):
        z=(X*w[:,None]).reshape(-1,n,len(m)).sum(1)
        Y=np.array([energy((m-i)/(1-j)) for i,j in zip(z,w.reshape(-1,n).sum(1))])
        return Y.std(axis=0)*np.sqrt(len(Y)-1)
    e=np.maximum(jk(6),jk(12))
    print('sample',key,'N ESS maxw logPf mean+sd P defects',fmt([len(X),1/(w@w),max(w),X[:,0].mean(),X[:,0].std(),*m[38:40]]))
    if len(key)==2:
        print('lag1 logPf Codd(t2) P UU(t2)',fmt([np.corrcoef(x[:-1],x[1:])[0,1] for x in X[:,[0,2,38,76]].T]))
    print('magnetic UU UV VV, 4 directions at each lag',fmt(m[52:112]))
    for j in range(2):
        z=21*j
        for name,n in [('carrier',8),('field',3),('R',3),('R_free_light',3),('shift_from_rest',3),('neutral',1)]:
            print(2+j,name,fmt(v[z:z+n]),'err',fmt(e[z:z+n]));z+=n
    for name in ['halfV','physicalV','inverse','ratio','tag']:
        print(name,fmt(v[z:z+6]),'err',fmt(e[z:z+6]));z+=6
    assert z==len(v)
def group(a):
    A=np.fromfile(d/(a+'.bin')).reshape(-1,b.V,4)
    Y=np.array(list(map(observables,A)))
    assert np.max(abs(Y[:,0]-np.loadtxt(d/(a+'.obs'))[-len(Y):,2]))<1e-8
    X=np.column_stack([np.loadtxt(d/(a+'.rows')),Y])
    report(a,X)
    return X
print('free charge, light, R',fmt(predicted(np.log(1.1))),fmt(light),fmt(np.sqrt(predicted(np.log(1.1))**2-np.log(1.1)**2)/light))
print('C* Coulomb drops',fmt(ds0))
for names in [['10','30','40','11'],['20','50','60','21']]:
    X=list(map(group,names))
    report('smooth'+names[0],np.vstack(X[:3]))
