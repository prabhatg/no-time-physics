import json,numpy as np
from scipy.integrate import solve_ivp
from vacuum import grid,richardson,D,L,kv,pi
lam=np.sqrt(D['eig'])
def split(n):
    i,j=grid(n)
    def fn(v):
        p,s,z=v*[1.,np.sqrt(2),np.sqrt(2)]
        R=(i+L*z*j)**2/(L*np.exp(s))+L*np.exp(s)*j*j
        t=np.sqrt(R/np.exp(p));A=np.exp(4*p)/(pi*R)**3
        def term(x):return A@(x**3*kv(3,x)/8)
        base=term(t)
        return np.array([term(t*(1+d))-base for d in [-.01,-.001,0,.001,.01]])
    print('mediator residual V, dp, ds, dz, H00',n)
    V,G,H=richardson(fn,.002)
    print(np.c_[V,G,H[:,0,0]])
def potential(q,w,F2,ns=None):
    z=(q[:6]+1j*q[6:12])/np.sqrt(2)
    t,x=z[:3],z[3:]
    W=w+sum(x*lam*np.sinh(t))
    DW=np.r_[x*lam*np.cosh(t),lam*np.sinh(t)]+z.conj()*W
    K=np.vdot(z,z).real
    R=-3.
    if ns is not None:
        k,e=ns
        u=complex(*q[12:])/np.sqrt(6)
        y=1+2*u.real;r=abs(u)**2
        K+=-3*np.log(y)+e/y**2-k*r**2
        Kup=-3/y-2*e/y**3-2*k*r*u.conjugate()
        Gu=3/y**2+6*e/y**4-4*k*r
        assert Gu>0
        R+=abs(Kup)**2/Gu
    return np.exp(K)*(np.vdot(DW,DW).real+R*abs(W)**2+F2)
def diff(fun,h,n):
    A=np.eye(n)*h;V=fun(np.zeros(n))
    M=np.zeros((n,n));g=[]
    for i,b in enumerate(A):
        y,z=fun(b),fun(-b)
        M[i,i]=(y+z-2*V)/h**2
        g.append((y-z)/(2*h))
        for j,a in enumerate(A[:i]):
            M[i,j]=M[j,i]=(fun(b+a)-fun(b-a)-fun(a-b)+fun(-b-a))/(4*h*h)
    return np.r_[V,g,np.linalg.eigvalsh(M)]
def test():
    for w in (0,1,10,100):
        for r in ([0,.99,1,1.01] if w else [0]):
            F=3*r*w*w;V=F-3*w*w
            f=lambda z:potential(z,w,F)
            ev=np.sort(np.repeat([lam**2+w*w+V+s*lam*w for s in [1,-1]],2))
            a,b=[diff(f,h,12) for h in (.002,.001)]
            E=abs((4*b-a)/3-np.r_[V,np.zeros(12),ev])
            print('w uplift V min max refinement extrap-error',w,r,V,ev.min(),ev.max(),max(abs(b-a)),max(E))
            assert max(E)<.001
    for k in (0,1):
        for e in [0,1.e-5,-1.e-5]:
            f=lambda z:potential(z,1,0,(k,e))
            a,b=[diff(f,h,14) for h in (.002,.001)]
            x=(4*b-a)/3
            print('quartic epsilon V dU curvature pair',k,e,x[0],x[13],x[15:17])
            if e==0:
                ev=np.sort(np.repeat(np.r_[4*k/3,(lam-1)**2,(lam+1)**2],2))
                assert max(abs(x[15:]-ev))<1.e-4
    # The following polynomial terms both have R charge 2.
    for t,x in [(0.,0.),(1.,1.)]:
        W=x*(t-4*t**3/9)-2*x**4/9
        Dt=x*(1-4*t*t/3)+t*W
        Dx=t-4*t**3/9-8*x**3/9+x*W
        print('counterexample',t,x,W,Dt,Dx,np.exp(t*t+x*x)*(Dt*Dt+Dx*Dx-3*W*W))
        assert abs(Dt)+abs(Dx)<1.e-12
    print('1 TeV w and relative vacuum budget',1000*2.435e18/1.e12,(2.3e-12)**4/(3.e6*2.435e18**2))
def evolve(linear,tol):
    def field(q):
        t=q/np.sqrt(2)
        u,v=(t,1) if linear else (np.sinh(t),np.cosh(t))
        V=np.exp(t@t)*(lam*u)@(lam*u)
        return V,q*V+np.sqrt(2)*np.exp(t@t)*lam**2*u*v
    def ode(_,y):
        q=y[:3];p=y[3:6];H=y[6]
        return np.r_[p,-3*H*p-field(q)[1],-.5*p@p,H]
    q=np.array([.25,-.17,.11]);H=np.sqrt(field(q)[0]/3)
    sol=solve_ivp(ode,(0,4),np.r_[q,0.,0.,0.,H,0.],rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,4,1601))
    assert sol.success
    err=max(abs(3*y[6]**2-.5*y[3:6]@y[3:6]-field(y[:3])[0]) for y in sol.y.T)
    print('linear tolerance constraint log(a)',linear,tol,err,sol.y[-1,-1])
    assert err<1e-6
    return np.c_[sol.t,sol.y.T]
if __name__=='__main__':
    for n in (24,48):split(n)
    test()
    rows=[]
    for lin in [False,True]:
        a,b=[evolve(lin,tol) for tol in (1e-9,1.e-11)]
        err=abs(a-b).max();print('trajectory refinement',err)
        assert err<1e-6
        rows.append(b)
    print('maximum separations first half',abs(rows[0][:800]-rows[1][:800]).max(0))
    np.savetxt('roll.csv',np.c_[rows[0],rows[1][:,1:]][::4],fmt='%.11g',delimiter=',',comments='',
        header='time,'+','.join(v+'_'+s for s in ('sinh','linear') for v in ('q1','q2','q3','v1','v2','v3','H','N')))
