from rate import *
from scipy.special import roots_legendre
from scipy.interpolate import PchipInterpolator
from math import exp,log,sqrt
G=1555848.307;m=9059.32;L=1100.
rho0=.5*G**4;Hi=sqrt(rho0/3)/Mpl;gamma0=m**3/(32*pi*f2)/Hi
B=np.array([.10766812212,.006747442738,.01379455747,.00058879204,.00003064873])
end=log(5e7)
def kernels(temp,order):
    # Integrate soft kernel over relative target momentum.
    K=np.geomspace(.00001,200,141)
    x,w=roots_legendre(order)
    t=60*((1+x)/2)**2
    W=30*w*(1+x)*np.exp(-t/2)
    rates=[]
    for T in temp:
        al=alpha(T);u=(K[:,None]*2)*t
        c=np.zeros((2,len(K)))
        for n,M in [(4,30000),(3,100000)]:
            for i in (0,1):
                z=(M/T)**2+i*4*pi*al/3
                a=u/(z+u);F=-np.log1p(-a)-a-a*a/2
                F=np.where(a<.0001,a**3/3+a**4/4,F)
                b=2*z/K
                s=(F@(W*np.exp(-z/(2*t)))+np.exp(-b/2)*(2*np.arcsinh(np.sqrt(t/b[:,None]))@W))
                c[i]+=s*n*M*M
        rates.append(c*al*T/(pi*pi*f2*Hi)*(-np.expm1(-K))/K)
    return np.log(K),np.log(np.maximum(np.array(rates),1e-80))
class Bath:
    def __init__(self,n=140,order=64):
        T=np.unique(np.r_[np.geomspace(200,1e6,n),3e4,1e5])
        self.lt=np.log(T);self.lk,self.s=kernels(T,order)
        g,h=np.array([gstar(t) for t in T]).T
        V=g*pi*pi/30*T**4
        hrd=[gamma(t)/Hi for t in T]
        self.v=PchipInterpolator(np.log(V/rho0),np.c_[self.lt,g,h,np.log(np.maximum(hrd,1e-80))])
        self.first=V[0]/rho0
    def state(self,v):
        if v<self.first:return (0.,106.75,106.75,0.)
        lt,g,h,z=self.v(log(v))
        return exp(lt),g,h,exp(z)
    def absorption(self,T,p,mode,r):
        if mode=='inert' or T==0:return np.zeros(len(p))
        if mode=='hot':return np.full(len(p),r)
        a=log(T)
        j=max(0,np.searchsorted(self.lt,a)-1)
        d=(a-self.lt[j])/(self.lt[j+1]-self.lt[j]);h=int(mode=='shifted')
        table=(1-d)*self.s[j,h]+d*self.s[j+1,h]
        return np.exp(np.interp(np.log(p/T),self.lk,table))
def branch(T,blocked):
    if not blocked or T<1:return B
    u=max(0,1-4*(L**2+.0831*T*T)/m**2)/(1-4*L*L/m**2)
    v=np.sqrt(np.maximum(0,1-4*4*pi*np.array([.073566,.031694*7/6,.010753*7/6])*T*T/m**2))/np.tanh(m/(4*T))
    return B*np.array([u**1.5*np.tanh(m/(4*T)),sqrt(u)/np.tanh(m/(4*T)),*v])
def project(grid,p,energy):
    # Split number between adjacent nodes preserving energy and particle count.
    j=np.searchsorted(grid,p)
    assert j.min()>0 and j.max()<len(grid)
    q=(p-grid[j-1])/(grid[j]-grid[j-1])
    n=energy/p
    return grid*(np.bincount(j,weights=n*q,minlength=len(grid))+np.bincount(j-1,weights=n*(1-q),minlength=len(grid)))
def solve(bath,case,path='base640',mode='bare',blocked=False,dt=.004,nk=96,nq=8,eta=1.,audit=False):
    k,angular,R,_=np.loadtxt('../waves/'+path+'.dat').T
    assert abs(sum(angular)+sum(R)-1)<1e-5
    k=np.maximum(k,0.)
    q=np.geomspace(.001,5000,nk)
    x,w=roots_legendre(nq);w*=.5
    R=R.copy();R[k==0]+=angular[k==0];angular[k==0]=0
    S=project(q,np.maximum(k,k[k>0].min()),angular)
    R/=R.sum()+S.sum()
    S*= (1-R.sum())/S.sum()
    assert min(S)>-1e-7 and min(R)>-1e-7
    A=V=N=clock=Lpaid=Gpaid=0.
    n90=t90=-1
    wi=(1-(R/(1+k*k)).sum())/3
    Tpeak=0
    spent=np.zeros(7);seen=set()
    for i in range(100000):
        a=exp(N);total=R.sum()+A+S.sum()+V
        rho=total/a**4
        Hh=sqrt(rho)
        T,g,gs,hr=bath.state(V/a**4)
        Tpeak=max(T,Tpeak)
        if audit:
            for label,when in [('first',N>=.92846),('late',N>=3.872),('cross',V/total>=.9),('final',end+log(rho)<1e-10)]:
                if when and label not in seen:
                    seen.add(label)
                    print('channel',case,label,*['%.8g'%u for u in (N,V/total,*list(spent/total))],flush=True)

        xi=4*(1-gs/g)
        b=1/(1+(k/a)**2)
        trace=(b@R+xi*V)/total
        y=-log(rho)
        if V/total>=.9 and n90<0:n90=N;t90=clock
        if end-y<1e-10:break
        dn=min(dt,2e-7+.05*N,(end-y)/(4-trace))
        u=dn/Hh
        clock+=u
        # Exact free radial redshift over the substep, midpoint decay.
        am=a*exp(dn/2)
        e=np.sqrt(1+(k/am)**2)
        R*=sqrt(exp(dn))*e*np.sqrt(b)
        V*=exp(xi*dn/2)
        weights=branch(T,blocked)
        norm=1+sum(weights)
        lost=R*(-np.expm1(-norm*gamma0*u/e))
        R-=lost
        # two-body daughter flight direction integrated in the radial rest frame
        p=.5*(am*e[:,None]+k[:,None]*x)
        EA=(lost/norm/e/am)[:,None]*(2*p)*w
        S+=project(q,p.ravel(),EA.ravel())
        Ladd=lost.sum()*sum(weights[:2])/norm
        Gadd=lost.sum()*sum(weights[2:])/norm
        V+=Ladd+Gadd;Lpaid+=Ladd;Gpaid+=Gadd
        assert abs(lost.sum()-Ladd-Gadd-EA.sum())<1e-9
        tau=eta*bath.absorption(T,q*m/am,mode,hr)*u
        moved=S*(-np.expm1(-tau));S-=moved;V+=moved.sum()
        # thermal axion component reversibly coupled to heat.
        change=(V-g*A)/(1+g)*(-np.expm1(-hr*(1+1/g)*u))
        V-=change;A+=change
        if audit:
            spent[:5]+=lost.sum()*weights/norm
            spent[5]+=moved.sum();spent[6]-=change

        V*=exp(xi*dn/2)
        R*=sqrt(exp(dn))*np.sqrt(1+(k/(a*exp(dn)))**2)/e
        N+=dn
    else:raise RuntimeError
    assert min(A,V,R.min(),S.min())>=-1e-9 and abs(end-y)<1e-4
    yL=relic if T>1000 else -1
    out=[n90,N,N-end/4,V/total,S.sum()/total,A/total,R.sum()/total,yL,T,g,gs,(S/q).sum()/max(S.sum(),1e-200)*a/m,(1-trace)/3,t90,wi,Lpaid/total,Gpaid/total,Tpeak]
    print(case,*['%.8g'%u for u in out],flush=True)
    return np.array(out)
def freeze(cross=2e-9):
    # Assume post-handoff thermal coannihilation with a supplied constant cross section.
    from scipy.integrate import solve_ivp
    g=86.25
    def rhs(s,l):
        x=exp(s);T=L/x
        Yeq=45*8*x*x*kv(2,x)/(4*pi**4*g)
        c=(2*pi*pi*g/45)*T*cross*Mpl/sqrt(pi*pi*g/90)
        return [-c*(exp(l[0])-Yeq**2*exp(-l[0]))]
    z=solve_ivp(rhs,[log(3),log(1e6)],[log(45*8*9*kv(2,3)/(4*pi**4*g))],method='Radau',atol=1e-9,rtol=1e-9)
    assert z.success
    return exp(z.y[0,-1])
relic=freeze()
if __name__=='__main__':
    fn=Bath()
    print('# case n90 N shift vis soft hard radial yL T g gs weightedInvP w t90Hi wInit cumL cumGauge Tpeak')
    for mode in ['bare','shifted','inert','hot']:solve(fn,mode,mode=mode)
    solve(fn,'blocked',mode='shifted',blocked=True)
    for label,path in [('fine','fine640'),('late','base1600')]:
        for mode in ['bare','shifted']:solve(fn,label+('Bare' if mode=='bare' else 'Shift'),path,mode)
