from score import jk, np, Path, sys
base=Path(sys.argv[1])
X=np.vstack([np.loadtxt(base/(f'26{i}1.fields')) for i in (0,1)])
Y=np.loadtxt(base/'joint.dat')[:,2:]
U=np.concatenate([np.fromfile(base/f'26{i}1.bin').reshape(128,12,6,6,4) for i in (0,1)])
def norm(a):
    v=np.exp(a-a.max())
    return v/v.sum()
w=norm(X[:,2])
def fmt(v):return ' '.join('%.6g'%a for a in np.atleast_1d(v))
def row(z,t,r):
    G=z[:14].reshape(2,7)
    C=z[14:].reshape(3,6)
    def E(A,j):
        v=A[:,[j-r,j,j+r]]
        return np.where(v.min(1)>0,np.arccosh((v[:,0]+v[:,2])/(2*v[:,1]))/r,np.nan)
    g=E(G,t)
    c=E(C,t-1)
    return np.r_[g,c,np.sqrt(c[1:]**2-c[0]**2)/g]
for n in [16,32]:
    s=[]
    for i in [19,56,None]:
        if i is None:ww=w;M=X[:,17:53]
        else:ww=norm(X[:,2]+Y[:,i]);M=Y[:,i+1:i+37]
        a=np.column_stack([X[:,3:17],(M[:,:18]+M[:,18:])/2])*ww[:,None]
        loo=(a.sum(0)-a.reshape(-1,n,32).sum(1))/(1-ww.reshape(-1,n,1).sum(1))
        s.append(np.vstack([a.sum(0),loo]))
    for t,r in [(2,1),(3,1),(3,2),(4,1),(4,2)]:
        u,v,b=[np.array([row(z,t,r) for z in a]) for a in s]
        for tag,result in [('base',b),('eta diff',v-u)]:
            print(n,tag,t,r,fmt(result[0]),'err',fmt(result[1:].std(0)*np.sqrt(len(b)-2)))
P=np.exp(1j*U[...,3].sum(1))
C=[]
for group in [[(1,0),(0,1)],[(1,1),(1,-1)],[(2,0),(0,2)]]:
    C.append(sum((P*np.roll(P,a,(1,2)).conj()).real.mean((1,2)) for a in group)/len(group))
def logdrop(z):
    H=np.log(z[1:]/z[0]**2)/12
    return np.r_[H,-np.log(H[1]/H[0])]
v,e=jk(np.column_stack([P.real.mean((1,2)),*C]),w,logdrop)
print('static sym',fmt(v),'err',fmt(e))
q=U[...,0].sum((2,3))
for F in [0,2,5,10,20]:
    d=np.column_stack([np.cos(F*(q-np.roll(q,h,1))).mean(1) for h in range(1,7)])
    v,e=jk(d,w,lambda x:x)
    ok=np.all(v[:2]>5*e[:2])
    print('pulse',F,fmt(v),'err',fmt(e),'pass',ok)
    assert bool(ok)==(F==0)
