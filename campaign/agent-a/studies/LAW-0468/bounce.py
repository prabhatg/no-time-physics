"""Even Euclidean radial bounce at fixed Noether charge. No collective amplitude truncation."""
from states import *
from scipy.sparse import diags,kron,eye,bmat
def diff(n):
    return diags([-1.,1.],[0,1],shape=(n-1,n))
class Bounce:
    def __init__(self,q,h,L,nt,umax):
        r,u,z,w,E=state(q,'A',h,L)
        _,uc,zc,_,_=state(q,'C',h,L)
        self.q=q
        self.O=sqrt(spectrum(initial(q,'A')[-1],L,len(r)+1))
        self.dt=dt=umax/nt/self.O
        self.h=h
        self.n=n=len(r)
        self.nt=nt
        self.r=R=np.tile(r,nt+1)
        self.u0=np.tile(u,nt+1)
        self.w=w
        self.weight=d=np.repeat(np.r_[.5,np.ones(nt-1),.5],n)
        self.source=np.zeros_like(R)
        self.source[-n:]=u*u*w/dt
        self.time=T=np.repeat(np.arange(nt+1)*dt,n)
        self.phi0=w*T
        dr=diff(n)/h
        A=kron(diff(nt+1)/dt,eye(n))
        B=kron(diags(np.sqrt(d[::n])),dr)
        self.D=sp.vstack((A,B),format='csr')
        self.av=sp.vstack((abs(A)*(.5*dt),kron(eye(nt+1),abs(dr)*(.5*h))),format='csr')
        self.lap=(kron(diags(d[::n]),lap(n,h))+A.T@A).tocsr()
        self.active=np.r_[0:len(R)-n,len(R):2*len(R)-n,2*len(R)+n:3*len(R)]
        self.scale=np.r_[np.ones(2*len(R)),1./np.maximum(self.u0,1e-10)][self.active]
        self.delta=np.tile(uc-u,nt+1)
        self.s=np.tile(zc,nt+1)
    def seed(self,fac=1.,stretch=1.):
        g=sqrt(2)*fac/np.cosh(self.time*self.O/stretch)
        g[-self.n:]=0
        return np.r_[self.u0+g*g*self.delta,g*self.s,self.phi0]
    def system(self,y,full=True,ell=0,shift=0.):
        u,z,t=np.split(y,3)
        D,A=self.D,self.av
        e=D@t
        b=A@(u*u)
        c=A.T@(e*e)
        v1,v2,v11,v22,v12=V(u,z,self.r)
        G=np.r_[self.lap@u+self.weight*v1-u*c,
                self.lap@z+self.weight*v2,self.source-D.T@(e*b)][self.active]
        if not full:return G*self.scale
        F=self.lap+diags(self.weight*v11-c)
        K=self.lap+diags(self.weight*v22)
        J=diags(self.weight*v12)
        H=-2*diags(u)@A.T@diags(e)@D
        P=-D.T@diags(b)@D
        ang=ell*(ell+1)/self.r**2
        F+=diags(self.weight*(ang+shift))
        K+=diags(self.weight*(ang+shift))
        P-=diags(self.weight*ang*u*u)
        mat=bmat([[F,J,H],[J,K,None],[H.T,None,P]],format='csr')[self.active][:,self.active]
        W=diags(self.scale)
        return G*self.scale,(W@mat@W).tocsc()
    def action(self,y):
        u,z,t=np.split(y,3)
        a=self.u0
        diff=.5*((u-a)@(self.lap@(u+a))+z@(self.lap@z))
        diff+=self.weight@(potential(u,z,self.r)-potential(a,z*0,self.r))
        d=self.D@t
        b=self.av@(u*u)
        diff+=self.source@(t-self.phi0)-.5*(b@(d*d)-(self.av@(a*a))@((self.D@self.phi0)**2))
        return 8*pi*self.h*self.dt*diff
    def solve(self,y,verbose=False):
        for it in range(32):
            g,M=self.system(y)
            val=max(abs(g))
            if verbose:out(it,val,self.action(y),max(y[len(self.r):2*len(self.r)]))
            if val<2.e-9:return y
            step=spsolve(M,-g)*self.scale
            damp=1.
            while damp>=.001:
                trial=y.copy()
                trial[self.active]+=damp*step
                if np.linalg.norm(self.system(trial,False))<np.linalg.norm(g)*(1-.005*damp):break
                damp/=2
            if damp<.001: break
            y=trial
        raise ValueError((self.q,it,val))
def index(b,y,ell,odd=False,shift=0.):
    # Negative directions after maximizing over phase. Eliminate in time slabs.
    from scipy.linalg import ldl, solve
    n=b.n
    ids=np.arange(len(y)).reshape(3,b.nt+1,n).transpose(1,0,2)
    ids[-1,:2]=-1
    if odd:
        ids[0,:2]=-1
        if ell==0:ids[0,2,0]=-1 # remove constant phase
    else:ids[0,2]=-1
    active=b.active,b.scale
    b.active=ids[ids>=0]
    b.scale=np.r_[np.ones(2*len(b.r)),1/np.maximum(b.u0,1e-10)][b.active]
    _,H=b.system(y,True,ell,shift)
    b.active,b.scale=active
    neg=-int((ids[:,2]>=0).sum())
    i=0
    for j in range(b.nt+1):
        k=i+int((ids[j]>=0).sum())
        M=H[i:k,i:k].toarray()
        if j:M-=corr
        D=ldl(M,check_finite=False)[1]
        signs=D.diagonal().copy()
        pair=np.nonzero(D.diagonal(1))[0]
        # every 2x2 block with negative determinant has one negative pivot
        assert np.all(signs[pair]*signs[pair+1]<D[pair,pair+1]**2)
        signs[pair],signs[pair+1]=-1,1
        neg+=int(np.sum(signs<0))
        if j<b.nt:
            end=k+int((ids[j+1]>=0).sum())
            Z=H[i:k,k:end].toarray()
            corr=Z.T@solve(M,Z,assume_a='sym',check_finite=False)
        i=k
    return neg
def charge_error(b,y):
    u,z,p=np.split(y.reshape(3,b.nt+1,b.n),3)
    m=u[0]**2
    return max(abs(4*pi*b.h*np.sum(.5*(m[1:]+m[:-1])*np.diff(p[0],axis=0)/b.dt,axis=1)/b.q-1))

if __name__=='__main__':
    for q in [3000,10000,13000,14000]:
        for h,L,n,T in [(.4,28,48,9),(.25,30,80,10),(.2,30,96,9),(.16,32,125,10)]:
            if q>10000 and h!=.25:continue
            b=Bounce(q,h,L,n,T)
            y=b.solve(b.seed())
            u,z,p=np.split(y,3)
            out('Q h L N T*Omega action central f s',q,h,L,n,T,b.action(y),u[0]/h,z[0]/h)
            assert charge_error(b,y)<1e-7
            if q<=10000 and h==.4:
                for stretch in [.9,1.25]:
                    try:
                        yy=b.solve(b.seed(1.,stretch))
                        out('stretch action',stretch,b.action(yy))
                    except ValueError:out('stretch failed',stretch)
            if q<=10000 and h>=.25:
                for ell in (0,1,2,3):out('index ell even odd',ell,index(b,y,ell),index(b,y,ell,True))
