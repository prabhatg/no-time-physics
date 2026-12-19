from order import *
from scipy.special import k0
from scipy.integrate import quad
def collect(n,g):
    u=np.sort(g.random(n));v=g.random(n)
    C=np.triu(v[:,None]<v,1).astype(float)
    inn=(u>.08)&(u<.92)&(v>.08)&(v<.92)
    i,j=np.where(np.triu((v[:,None]>v)&inn[:,None]&inn[None,:],1))
    rapid=.5*np.log((u[j]-u[i])/(v[i]-v[j]))
    i=i[abs(rapid)<.45];j=j[abs(rapid)<.45]
    tau=np.sqrt(2*np.abs((u[:,None]-u)*(v[:,None]-v)))
    out=[]
    for mass in [2,4,6]:
        y=mass*tau[i,j];z=(10*y).astype(int)
        def hist(a):return np.bincount(z,weights=a,minlength=20)[:20]
        row=[hist(np.ones(len(i))),hist(k0(y)/(2*np.pi)),hist((k0(y)/(2*np.pi))**2)]
        K=solve_triangular(np.eye(n)+mass**2/(2*n)*C,.5*C)
        for B in (K,.5*C*j0(mass*tau)):
            # Re W = |iΔ|/2, real symmetric diagonalization
            D=B-B.T
            e,U=np.linalg.eigh(D.T@D)
            W=((U*np.sqrt(e.clip(0)))@U.T)/2
            r=W[i,j]
            row.extend([hist(r),hist(r*r)])
        out.append(row)
    return np.array(out)
def analyze(A):
    h=len(A)//2
    wt=12*np.pi**2*((np.arange(20)+.5)/10)**3/10
    def stat(a,b):
        R=a.sum(0);S=b.sum(0)
        valid=(R[0]*S[0])>0
        def ratio(x,y):return x/y.clip(1)
        ans=[valid.sum()]
        for i in [1,3,5]:
            cross=ratio(R[i],R[0])*ratio(S[i],S[0])
            raw=ratio(R[i+1]+S[i+1],R[0]+S[0])
            ans.extend([(wt*valid)@cross,(wt*valid)@raw])
        ans.extend([ans[3]-ans[1],ans[4]-ans[2]])
        return np.array(ans)
    v=stat(A[:h],A[h:]);var=0
    for part in (0,1):
        r=np.array([stat(np.delete(A[:h],j,0),A[h:]) if part==0 else stat(A[:h],np.delete(A[h:],j,0)) for j in range(h)])
        var+=(h-1)*r.var(0)
    print('bins split/raw continuum order KG, order errors',fmt(*v));print('SE',fmt(*np.sqrt(var)))
if __name__=='__main__':
    print('infinite vacuum moment y<=2',fmt(*quad(lambda y:3*y**3*k0(y)**2,0,2)))
    for n in (400,800):
        rng=np.random.default_rng(324500+n)
        a=np.stack([collect(n,rng) for _ in range(20)])
        save('spatial%d.dat'%n,a.reshape(-1,20))
        for l in range(3):
            print('size mass',n,2*l+2);analyze(a[:,l])
