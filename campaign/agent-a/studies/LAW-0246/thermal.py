"""Single thermodynamic potential, common nonlinear response. T in GeV."""
from inverse import Response,hub,out,mfit,family,np,solve_ivp
from scipy.interpolate import CubicSpline
T,w,dw,gr,dgr,gs,dgs=np.loadtxt('sm.csv',delimiter=',',skiprows=1).T
assert len(T)==791 and np.max(abs(np.diff(np.log(T))-.005227))<.00001
xdata=np.log(T/170)
xmax=np.log(10000/170)
e0,f0,g0=34.50342350519143,.5869782958233656,.3159615898014326
p0=(e0-f0)/3
model=family('base')
eos=CubicSpline(xdata,np.array([1-3*w,3*dw,gr*np.pi**2/30]).T)
def smooth(u):
    a=np.clip(u,0,1)
    return a*a*(3-2*a)
def samples(x,c,width=.12):
    u,s,e=eos(x).T
    # Two coherent error modes, partition unity. Joined to common cold data.
    b=smooth((x-2.1)/.7)
    delta=c[:,0,None]*(1-b)+c[:,1,None]*b
    blend=smooth(x/width)
    return (1-blend)*(f0+(g0-4*f0)*x)+blend*e*(u+s*delta)
class History:
    def __init__(self,c=(0.,0.),n=32,width=.12,fun=samples):
        c=np.atleast_2d(c)
        x=np.arange(int(np.ceil(xmax*n))+1)/n
        self.n=len(c)
        self.f=CubicSpline(x,fun(x,c,width).T,bc_type=((1,np.full(len(c),g0-4*f0)),'not-a-knot'))
        self.p=self.f.antiderivative()
    def at(self,x):
        f=self.f(x)
        p=p0+self.p(x)
        e=3*p+f
        D=1+(4*f+self.f(x,1))/(3*(e+p))
        return e,f,D
def move(R,H,Z,reverse=False,step=.018,end=xmax):
    def ode(x,y):
        Y,V=y.reshape(2,-1)
        e,f,d=H.at(x)
        c=R.unit*(170*np.exp(x))**4
        h=hub(c*e,Y,V)
        return np.r_[-d*V/h,d*((Y-c*f)/h+3*V)]
    span=(0,end)
    sol=solve_ivp(ode,span if reverse else span[::-1],np.asarray(Z).ravel(),rtol=2e-11,atol=2e-18,max_step=step,method='DOP853')
    assert sol.success
    return sol.y[:,-1].reshape(2,-1)
def screen(R,H,Z=None,step=.018):
    r,F,p,v,k,s=R.i
    if Z is None:Z=np.zeros((2,H.n))
    end=move(R,H,Z,step=step)
    end[0]-=F
    a=R.energy(end,R.i)**.5
    score=R.energy(R.evolve(end,False,.045),R.f)
    start=move(R,H,np.tile([[F+p],[v]],(1,H.n)),True,step=step)
    return np.vstack((end-[ [p],[v] ],a,score,start))
def main():
    H=History()
    x=xdata[(xdata>0)&(xdata<xmax)]
    sel=(xdata>0)&(xdata<xmax)
    e,f,d=[t.ravel() for t in H.at(x)]
    out('maxabs in table error units: gr gs w ; cs2 extrema',max(abs(30*e/np.pi**2-gr[sel])/dgr[sel]),max(abs(22.5*(4*e-f)/(3*np.pi**2)-gs[sel])/dgs[sel]),max(abs(f/e-1+3*w[sel])/(3*dw[sel])),min(1/(3*d)),max(1/(3*d)))
    data=np.loadtxt('gstar.csv',delimiter=',',skiprows=1)
    for t in (170,200,300,500,1000,2000,5000,10000):
        x=np.log(t/170)
        a,b,c,l=np.polynomial.polynomial.polyval(np.log(t),data)
        e,f,d=H.at(x)
        out('GeV trace error fit trace_used g_rho',t,*eos(x)[:2],4*c/(c+l),*(f/e),*(e*30/np.pi**2))
    for m in (mfit,20.):
        R=Response(model,m)
        out('m join r F p v k s',m,*R.i)
        for n,width in [(32,.12),(64,.12),(128,.06),(128,.24)]:
            h=History(n=n,width=width)
            out('mesh join deltaY Vfree A cold Y10 V10',n,width,*screen(R,h).ravel())
        c=np.array([[0,0],[1,1],[-1,-1],[1,-1],[-1,1]])
        for row,z in zip(c,screen(R,History(c),step=.007).T):out('c',*row,*z)
if __name__=='__main__':main()
