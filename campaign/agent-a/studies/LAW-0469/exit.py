"""Follow the ordered branch through a fold and check loss from a permeable bath."""
from cool import *
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize_scalar
def curve(h,T,q0=12375):
    pars=temp(T)
    r,u,z,w,_=state(q0,'B',h,32)
    st=(u,z,w)
    for t in np.linspace(0,T,5):
        st,E=step(q0,r,st,temp(t))
    data=[]
    for q in np.arange(q0,1850,-25):
        try: st,E=step(q,r,st,pars)
        except ValueError:break
        u,z,w=st
        if z[0]/h<1.43:break
        R=np.interp((u/r)[0]/sqrt(2),(u/r)[::-1],r[::-1])
        data.append([q,E/q,w,R,z[0]/h])
        if z[0]/h<1.7:break
    m,d,l=pars
    n=len(r)
    D=lap(n,h)
    P=sp.csr_matrix(([1.],([0],[n])),shape=(1,2*n))
    for s in np.arange(z[0]/h-.01,1.03,-.01):
        for _ in range(20):
            a,b=(u/r)**2,(z/r)**2
            f=m-2*d*a+1.5*a*a-b-w*w
            j=l-a+b/3
            g=np.r_[D@u+u*f,D@z+z*j,z[0]-s*h]
            if max(abs(g))<1e-9:break
            C=sp.diags(-2*u*z/r**2)
            H=sp.bmat([[D+sp.diags(f-4*d*a+6*a*a),C],[C,D+sp.diags(j+2*b/3)]])
            M=sp.bmat([[H,sp.csr_matrix(np.r_[-2*w*u,0*z][:,None])],[P,None]],format='csc')
            Y=spsolve(M,-g)
            u,z,w=u+Y[:n],z+Y[n:-1],w+Y[-1]
        else:raise ValueError(s)
        q=4*pi*h*w*(u@u)
        E=2*pi*h*(u@(D@u)+z@(D@z)+sum(u*u*(m-d*a+.5*a*a)+z*z*(l-a+b/6)))+.5*w*q
        R=np.interp((u/r)[0]/sqrt(2),(u/r)[::-1],r[::-1])
        data.append([q,E/q,w,R,z[0]/h])
    tab=np.array(data)
    i=tab[:,0].argmin()
    assert 3<i<len(tab)-3
    p=np.polyfit(tab[i-2:i+3,4],tab[i-2:i+3,0],2)
    out(h,T,'qmin centre lastq',np.polyval(p,-p[1]/(2*p[0])),-p[1]/(2*p[0]),tab[-1,0])
    return tab[:i+1][::-1].T

def track(tab,a,T0,history=None):
    q,b,w,R,s=tab
    m=mu*sqrt(1.5)
    omega,rad=[PchipInterpolator(q,t) for t in [w,R]]
    temps=np.array([0.,.4,.75])**2
    if history:
        tables=[(t[0,0],*[PchipInterpolator((t[0]-t[0,0])/(12375-t[0,0]),a) for a in (t[2],t[3])]) for t in history]
    def low(T):
        return np.interp(T*T,temps,[v[0] for v in tables]) if history else q[0]
    def rhs(x,u):
        Q=float(np.clip(u[0],q[0],q[-1]))
        T=T0*exp(-x)
        if history:
            z=np.clip((u[0]-low(T))/(12375-low(T)),0,1)
            freq,radius=[np.interp(T*T,temps,[t[j](z) for t in tables]) for j in (1,2)]
        else:freq,radius=omega(Q),rad(Q)
        return [-a*(radius/mu)**2*(m+T)*exp(-m/T)*np.expm1(mu*freq/T)/(pi*H1*rho**2)]
    def event(x,u):return u[0]-low(T0*exp(-x))
    event.terminal=True
    sol=solve_ivp(rhs,(0.,log(T0/.05)),[12375.],rtol=1e-9,atol=1e-8,max_step=.015,events=event)
    assert sol.success
    T=T0*exp(-sol.t[-1])
    dt=6.582119569e-25*(T**-2-T0**-2)/(2*H1)
    out(a,T0,'fold hit Tlast qlast elapsed seconds',bool(sol.status),T,sol.y[0,-1],dt)
if __name__=='__main__':
    for h in [.1,.0625]:
        cold=curve(h,0.)
        q,b,w,R,s=cold
        assert max(np.diff(b))<0
        Eb=PchipInterpolator(q,q*b)
        small=np.linspace(q[0],12375/2,501)
        out('two B fragments lowest excess',min(Eb(small)+Eb(12375-small)-Eb(12375)))
        out('A fragment linear lower bound on excess',1-b[-1])
        history=[cold]
        for t in [.4,.75]:
            tab=curve(h,t)
            history.append(tab)
            if t==.75:
                for a in [1.e-16,1.e-14,1.e-13,1.e-12]:
                    track(tab,a,.75)
                track(tab,1.e-12,.5)
        track(cold,1.e-12,.75)
        out('changing profiles')
        for a in [1.e-16,1.e-13,3.e-13,1.e-12]:track(cold,a,.75,history)
