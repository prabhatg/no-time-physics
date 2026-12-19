from grow import *
from scipy.special import xlogy
from scipy.linalg import solve_triangular
from math import pi,comb
profiles=[(0,2),(.45,2),(.7,2),(.9,2),(.7,3)]
def profile(u,v,a,k,sg):
    return 1+a*np.sin(pi*u)**2*np.sin(pi*v)**2*np.cos(2*pi*k*(u+sg*v))
def template(a,k,sg):
    t=(np.arange(512)+.5)/512;u=t[:,None];v=t[None,:]
    S=lambda u:np.sin(pi*u)**2
    R=lambda u:pi*np.sin(2*pi*u)
    z=2*pi*k*(u+sg*v)
    P=a*np.cos(z);Q=-a*2*pi*k*np.sin(z)
    Du=(R(u)*P+S(u)*Q)*S(v)
    Dv=(R(v)*P+sg*S(v)*Q)*S(u)
    return -np.mean(Du*Dv/(2*profile(u,v,a,k,sg)**2))/(24*pi)
def green(a,k,sg,m,n):
    # midpoint product integration for G=1/2-m²/2 integral F G
    t=(np.arange(n)+.5)/n
    w=profile(t[:,None],t[None,:],a,k,sg)*m*m/(2*n*n)
    upper=np.zeros(n)
    for row in w:
        # solve within-row 1D triangular problem for cumulative integral
        f=row/(1+row*.25)
        v=np.cumprod(1-f/2)
        q=f*(.5-upper.cumsum()+upper*.5)
        left=v*np.cumsum(q/v)
        upper+=q-.5*f*np.r_[0,left[:-1]]
    return .5-upper.sum()
def draw(rng,n,a,k):
    u=rng.random(n);v=rng.random(n)
    bad=rng.random(n)*(1+a)>profile(u,v,a,k,1)
    while bad.any():
        v[bad]=rng.random(bad.sum())
        z=rng.random(bad.sum())*(1+a)>profile(u[bad],v[bad],a,k,1)
        bad[bad]=z
    return u,v
def entropy(E,U,I,coef=1):
    ix=E>=coef*np.sqrt(len(E))/(4*pi)
    W=(U[I][:,ix]*E[ix])@U[I][:,ix].conj().T
    z,Q=np.linalg.eigh(W-W.conj())
    ix=abs(z)>=coef*np.sqrt(sum(I))/(4*pi)
    if not ix.any():return 0.
    q=Q[:,ix]
    e=np.linalg.eigvals((q.conj().T@W@q)/z[ix,None])
    assert max(abs(e.imag))<1e-6
    return xlogy(e.real,abs(e.real)).sum()
def observ(u,v):
    n=len(u);idx=np.argsort(u);u=u[idx];v=v[idx];c=adj(v).astype(float)
    sub=(abs(u-.5)<.25)&(abs(v-.5)<.25)
    l=(c@c)[c>0]
    action=.2*(n-.4*np.sum(.8**l*(1-.5*l+l*(l-1)/32)))
    E,U=np.linalg.eigh(.5j*(c-c.T))
    out=[c.sum()/comb(n,2),action,sub.sum(),*[entropy(E,U,sub,x) for x in (1,.75,1.25)],1-(1+(E[-1]/n**2)**2)**-12]
    I=np.eye(n)
    for m in (0,1,8):
        B=I+c*(m*m/(2*n))
        K=solve_triangular(B,.5*c)
        end=.5-.25*m*m/n*solve_triangular(B,np.ones(n)).sum()
        for scale in (1,1/n):
            H=K*scale
            out.extend([np.linalg.slogdet(I+H-H.T)[1],np.linalg.slogdet(I+H@H.T)[1]])
        out.append(end)
    return out
def run():
    for n in (50,100,200):
        rng=np.random.default_rng(323800+n);rows=[]
        for a,k in profiles:
            for j in range(64):
                u,v=draw(rng,n,a,k)
                for sg in ([1,-1] if a else [1]):
                    y=v if sg==1 else 1-v
                    obs=observ(u,y)
                    rows.append([a,k,sg,j,*obs])
        save('curved%d.dat'%n,rows)
        print('tested',n,len(rows),flush=True)
if __name__=='__main__':run()
