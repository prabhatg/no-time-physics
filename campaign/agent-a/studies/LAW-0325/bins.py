from ring import *
def model(z,j):
    return 1+[0,.6,-.6,.35][j]*np.cos(4*pi*z)+.15*(j==3)*np.sin(2*pi*z)
def draw(n,j,g):
    x=g.random(n);bad=np.where(g.random(n)*2.56>model(x,j)**2)[0]
    while len(bad):
        x[bad]=g.random(len(bad));bad=bad[g.random(len(bad))*2.56>model(x[bad],j)**2]
    u=g.random(n);v=(u-x)%1
    rank=lambda u: u.argsort().argsort()/n
    return rank(u)-rank(v)
k=np.arange(1,5)
z=np.arange(2048)/2048
basis=np.exp(2j*pi*np.outer(k,z))
def infer(x):
    a=np.exp(-2j*pi*np.outer(x,k)).mean(0)
    raw=1+2*(a@basis).real
    y=np.sqrt(np.maximum(.02,raw))
    return y/y.mean(),np.mean(raw<.02)
def metrics(y):
    S=np.log(y[0]*y[len(y)//2])/6
    d=np.diff(np.log(np.r_[y,y[0]]))*len(y)
    return np.array([y[0]/y[512],y[:512].sum()/y[512:1024].sum(),S,-(d*d).mean()/(24*pi)])
def chain(y,n=256):
    # midpoint integration for cumulative proper length
    a=np.r_[y,y[0]]
    Y=np.r_[0,np.cumsum((a[1:]+a[:-1])/2)/len(y)]
    N=np.interp(np.arange(1,n+1)/n,Y,a)
    cut=round(n*Y[len(y)//2])
    T=-n*N/2;T[-1]*=-1
    H=np.zeros((n,n));i=np.arange(n);H[i,(i+1)%n]=T;H+=H.T.copy()
    E,Q=eigh(H,driver='evd');B=Q[:cut,:n//2]
    p=eigvalsh(B@B.T).clip(0,1)
    return np.array([-(xlogy(p,p)+xlogy(1-p,1-p)).sum(),E[:n//2].sum()+n*N.sum()/pi,E[n//2]/pi])
if __name__=='__main__':
    S0,E0,_=chain(np.ones(len(z)))
    for n in (512,2048,8192):
        g=np.random.default_rng(325400+n)
        for j in range(4):
            m=metrics(model(z,j));out=[];A=[]
            for t in range(100):
                y,f=infer(draw(n,j,g))
                r=metrics(y)
                out.append([*r,f])
                if n==8192 and t<12:A.append(chain(y)-[S0,E0,1])
            O=np.array(out)
            print(n,j,'target, errors redshift length S E, floor',fmt(*m,*np.mean(abs(O[:,:4]-m),0),O[:,-1].mean()))
            assert np.allclose(np.delete(np.loadtxt('sample%d-%d.dat'%(n,j)),1,1),np.delete(O,1,1))
            if A:
                A=np.array(A);save('chain%d.dat'%j,A)
                print('chain mean SE and abs errors vs inferred S E gap',fmt(*A.mean(0),*A.std(0,ddof=1)/np.sqrt(12),*np.mean(abs(A[:,:2]-O[:12,2:4]),0),np.mean(abs(A[:,2]))))
