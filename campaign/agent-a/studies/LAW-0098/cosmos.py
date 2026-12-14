import numpy as np,json
from scipy.integrate import solve_ivp,quad
from scipy.special import kv
from math import exp,sqrt
def universe(p0,s0,n,step,method):
    raw=np.load('poly%d.npz'%n)
    P,Z=raw['P'],raw['Z']
    def stress(p,s):
        if max(abs(p),abs(s))>.025:raise ValueError('outside fit')
        u=np.array([1,p,p*p,p**3,p**4,p**5,p**6,p**7,p**8])
        v=np.array([1,s,s*s,s**3,s**4,s**5,s**6,s**7,s**8])
        du=np.array([0,1,2*p,3*p*p,4*p**3,5*p**4,6*p**5,7*p**6,8*p**7])
        dv=np.array([0,1,2*s,3*s*s,4*s**3,5*s**4,6*s**5,7*s**6,8*s**7])
        return u@P@v,du@P@v,u@P@dv,u@Z@v
    def rhs(t,Y,check=False):
        p,s,r,b,a,H,z,w=Y
        V,D,G,U=stress(p,s)
        YM=.0002*exp(p/3)/a**4
        R=.001/a**4+YM
        kin=.5*r*r+.25*b*b
        if check:return [V,kin,YM,R,3*H**2-kin-V-R]
        return [r,b,-3*H*r-D-YM/3,-3*H*b-2*G,H*a,-kin-2*R/3,w,-(3*H-2*b)*w-2*exp(2*s)*U*z]
    H=sqrt((stress(p0,s0)[0]+.001+.0002*exp(p0/3))/3)
    y=[p0,s0,0.,0.,1.,H,1.,0.]
    T=np.linspace(0,20,4001)
    z=solve_ivp(rhs,[0,20],y,method=method,atol=1.e-12,rtol=2.e-10,t_eval=T,max_step=step)
    assert z.success
    extra=np.array([rhs(t,v,True) for t,v in zip(T,z.y.T)])
    return np.column_stack((T,z.y.T,extra))
def triad(h):
    # Conformal e-fold scale frozen during one microscopic pulse.
    g=.65
    initial=[1.,0.,0.,0.]
    def rhs(t,u):
        x,p,m,b=u
        return [p/h,-2*h*g*g*x**3,p*p/h,h*g*g*x**4]
    def cross(t,u):return u[0]
    cross.terminal=True
    sol=solve_ivp(rhs,(0,10),initial,events=cross,rtol=1e-12,atol=1e-14,method='DOP853')
    _,_,m,b=sol.y[:,-1]
    print('gauge kinetic fraction',h,m/(m+b),'gauge derivative', (m-b)/(m+b))
    assert abs(m/(m+b)-2/3)<1e-9
if __name__=='__main__':
    data={}
    for name,p,s in [('start',0,0),('opposed',.0002,-.0002),('aligned',.0002,.0002)]:
        q=universe(p,s,96,.02,'DOP853')
        z=universe(p,s,128,.01,'RK45')
        err=np.max(abs(q[:,1:7]-z[:,1:7]))
        print(name,'max |p,s|',np.max(abs(z[:,1:3]),0),'a H',z[-1,5:7],'shear max',max(abs(z[:,7])),
              'Friedmann',max(abs(z[:,-1])),'refine',err,'field/rad at end',sum(z[-1,9:11])/z[-1,12])
        assert max(abs(z[:,-1]))<1e-6 and err<1e-5
        data[name]=z
    np.savez('history.npz',**data)
    np.savetxt('evolution.csv',np.column_stack([data[k][::40,j] for k in data for j in [0,1,2,5,6,7,9,10,11,12,13]]),
        delimiter=',',fmt='%.12g',header=','.join(k+'_'+v for k in data for v in 't p s a H shear potential kinetic gauge radiation constraint'.split()),comments='')
    for h in [.7,1,1.5]:triad(h)
    T=(30*.001/(100*np.pi**2))**.25
    x=.3/T
    # exact thermal Bose integral for the light periodic sector
    rho=32768*T**4/(2*np.pi**2)*quad(lambda k:k*k*np.hypot(k,x)/np.expm1(np.hypot(k,x)),0,100)[0]
    print('T/S',T,'thermal lower bound',rho,'relative to assumed visible bath',rho/.001)
