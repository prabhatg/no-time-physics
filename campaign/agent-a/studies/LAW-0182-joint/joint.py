from score import jk, eff, np, Path, sys
from sample import winding,invert
base=Path(sys.argv[1])
X=np.vstack([np.loadtxt(base/(f'26{i}1.fields')) for i in (0,1)])
Y=np.loadtxt(base/'joint.dat')
assert Y.shape==(256,95) and np.array_equal(X[:,:2],Y[:,:2])
Y=Y[:,2:]
U=np.concatenate([np.fromfile(base/f'26{i}1.bin').reshape(128,12,6,6,4) for i in (0,1)])
theta=U[...,0]
A=U[...,1:]
D=lambda a,i:np.roll(a,-1,3-i)-a
F=lambda i,j:D(A[...,j],i)-D(A[...,i],j)
ts=np.stack([A[...,2],-D(theta,2)-A[...,2],F(0,2),F(1,2)],axis=-1)
fs=np.stack([A[...,0],-D(theta,0)-A[...,0],A[...,1],-D(theta,1)-A[...,1],F(0,1)],axis=-1)
avg=lambda z:z.reshape(len(X),-1).mean(1)
x=.10652
def b(l=1,m=x):
    return ((m*m+1+l)**2-1-l*l)**2/(2*l*l)-1
assert np.isclose(b(),np.cosh(8*np.arcsinh(x/2)))
cost=lambda F,l=1,m=x:np.log(2*l*l*(b(l,m)-np.cos(F)))
def temporal(l):return (cost(ts)-cost(ts,l)).reshape(len(X),-1).sum(1)
cos=avg(np.cos(ts)-1)*1728
C=X[:,3:17]
matt=(X[:,17:35]+X[:,35:])/2
def ratio(z):
    g=z[:14];c=z[14:32]
    z2=eff(np.r_[g,c,c]).reshape(3,-1)
    # Keep both axes and report matter rest.
    a=z2[1]
    return np.r_[a[:5],a[8:10],z2[2,8:10],a[0]/(a[0]+np.sqrt(a[3]**2-a[2]**2))]
def new(o):return (Y[:,o+1:o+19]+Y[:,o+19:o+37])/2
cases=[('base',0,matt),('eta-.02',Y[:,19],new(19)),('eta+.02',Y[:,56],new(56)),
       ('lambda-.02',temporal(.98),matt),('lambda+.02',temporal(1.02),matt),('J+.02',cos*.02,matt),('J+.04',cos*.04,matt)]
def fmt(a):return ' '.join('%.8g'%v for v in np.atleast_1d(a))
def normalize(z):
    p=np.exp(z-z.max())
    return p/p.sum()
w=normalize(X[:,2])
def estimates(data,w,f,n):
    z=data*w[:,None]
    v=z.reshape(-1,n,z.shape[1]).sum(1)
    l=(z.sum(0)-v)/(1-w.reshape(-1,n,1).sum(1))
    return np.array([f(z.sum(0)),*[f(q) for q in l]])
def report(name,a):
    print(name,fmt(a[0]),'err',fmt(a[1:].std(0)*np.sqrt(len(a)-2)))
for n in [16,32]:
    print('block',n,'gA gD c0 cA cD RA RD RA3 RD3 race')
    results=[]
    for name,d,M in cases:
        q=normalize(X[:,2]+d)
        row=estimates(np.column_stack([C,M]),q,ratio,n)
        results.append(row)
        print('overlap',name,fmt([1/(q@q),q.max(),q[:128].sum()]))
        report(name,row)
    for i,j in [(2,1),(4,3),(6,0),(5,0)]:
        report('paired '+cases[i][0]+' minus '+cases[j][0],results[i]-results[j])
    data=Y[:,3:9]
    def pair(z):
        value=ratio(z[:32])
        p=z[32:]
        E=np.arccosh((p[:-2]+p[2:])/(2*p[1:-1]))
        return np.r_[E,E[0]-2*value[2],E[1]-2*eff(np.r_[z[:32],z[14:32]]).reshape(3,-1)[2,2]]
    report('neutral t2..5, excess t2..3',estimates(np.column_stack([C,matt,data]),w,pair,n))
    report('chi, two secants',estimates(Y[:,:3]/3,w,lambda x:x,n))
    report('dressed',estimates(Y[:,9:19],w,lambda x:x,n))
    d=np.stack([D(theta,i) for i in [0,1]],-1)
    p=np.sin(d);q=np.cos(d)
    def basis(g):
        return np.column_stack([avg((1+q)*g)]+[avg(g*p*np.roll(p,h,1)) for h in range(7)])
    def rival(z):
        C=z[:8];R=np.column_stack([z[8:16],z[16:24]])
        a,b0=np.linalg.solve(R[:2],C[:2])
        return np.r_[a,b0,C[2:]-a*R[2:,0]-b0*R[2:,1],C[2]-C[1]*R[2,0]/R[1,0]]
    report('endpoint a b residuals + single lag1',estimates(np.column_stack([Y[:,9:11].mean(1),Y[:,12:19],basis(1),basis(1-q)]),w,rival,n))
    # Probe measuring two oriented length-two paths over a yz face.
    f=F(0,1)
    port=avg(np.cos(f))
    r=np.exp(-8*np.arcsinh(x/2))
    z=np.stack([port,(1+port)/4,(1-port)/4,port*r/3,avg(np.cos(2*f)),avg(np.cos(ts)),avg(np.cos(fs))],1)
    report('V ++ +- tr3 cos2 temporal spatial',estimates(z,w,lambda x:x,n))
    # Perturb the mass on projected elementary squares at half of y sites.
    mass=np.concatenate([ts,fs],4)
    wall=mass[:,:,:,:3,:]
    delta=cost(wall,m=np.sqrt(x*x+.0001))-cost(wall)
    dw=delta.reshape(256,-1).sum(1)
    def gravity(z):
        return np.r_[-np.log(z[0]),z[1]/z[0]-z[2],z[3],z[4]]
    data=np.stack([np.exp(-dw),port*np.exp(-dw),port,avg(1/(b()-np.cos(mass)))*(x*x+2)*((x*x+2)**2-2)*2,avg(cost(mass))],1)
    report('wall work, change V, dS/dm2 per square, S per square',estimates(data,w,gravity,n))
    # Static log line correlation as in parent and a film spring network.
    P=np.exp(1j*A[...,2].sum(1))
    Y0=[avg(P.real)]
    for v in [(1,0),(1,1),(1,-1),(2,0)]:
        Y0.append(avg((P*np.roll(P,v,(1,2)).conj()).real))
    def static(z):
        R=np.log(z[1:]/z[0]**2)/12
        return np.r_[R,-np.log(R[1:]/R[0])]
    report('static and log drops',estimates(np.stack(Y0,1),w,static,n))
zero=np.zeros_like(U[0])
print('chi zero field',fmt(np.array(winding(zero,invert(zero,2)[1],True))/3))
print('color isolated F,adj',fmt([r/3,r*r/8]))
# Unit length estimator for the mechanical standard, Green function of grounded springs.
k=np.arange(6)*2*np.pi/6
d=2-2*np.cos(k)
g=np.fft.ifft2(1/(2+d[:,None]+d[None,:])).real
print('spring axial,diagonal,log drop',fmt([g[1,0],g[1,1],-np.log(g[1,1]/g[1,0])]))
