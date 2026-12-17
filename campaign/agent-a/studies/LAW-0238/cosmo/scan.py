from mpmath import mp as m
m.dps=45
p0=m.mpf('.0086543123993')
u0=m.mpf('1.003')
x0=p0/(1-2*p0)*(u0**3-1)
t0=x0/(u0**2*(x0+3*u0*(u0-1)))
def fmt(*args): return ' '.join(m.nstr(a,9) for a in args)
def state(p,t,E,start=None):
    c=p/(1-2*p)
    e=[E*t/(1+t),E/(1+t)]
    def F(x,u,v):
        return (x-c*(u**3+v**3-2),*[x-z/y**2+3*y*(y-1) for z,y in zip(e,(u,v))])
    root=m.findroot(F,start or (p*E,1,1),tol=m.mpf('1e-35'),maxsteps=35)
    x,u,v=root
    assert max(map(abs,F(x,u,v)))<1e-28
    y=m.matrix([u,v])
    J=[6*a-3+2*z/a**3 for z,a in zip(e,y)]
    b=[3*c*a*a/j for a,j in zip(y,J)]
    g=4*sum(k*z/a**2 for k,z,a in zip(b,e,y))/(x*(1+sum(b)))
    D=x*(g/2-1)
    w=[1+(g*x-4*z/a**2)/(j*a) for z,a,j in zip(e,y,J)]
    if min(*J,*w,x,u,v)<=0:raise ValueError('irregular')
    L=[3*z/(a**2*x) for z,a in zip(e,y)]
    K=m.diag([a*a*(3+2*D/a)/r for a,r in zip(y,w)])+3*c*m.matrix([u*u,v*v])*m.matrix([[u*u,v*v]])
    G=m.diag([a*a*(3*r-(4*x*r-2*D)/(3*a)) for a,r in zip(y,w)])+c*m.matrix([[y[i]**2*y[j]**2*(2*w[i]+2*w[j]-1) for j in range(2)] for i in range(2)])
    C=K/4+m.diag([a*a*l/(2*r) for a,l,r in zip(y,L,w)])
    T=m.diag([2*(1+r)/a for r,a in zip(w,y)])
    B=m.diag([a*l for a,l in zip(y,L)])
    S0=B*C**-1*B+3*c*y*y.T-m.diag([r*(2*l-3) for r,l in zip(w,L)])
    S1=T-B*C**-1-C**-1*B
    mins=[m.eigsy(H,eigvals_only=True)[0] for H in (K,C,S0,S1,G)]
    return (x,u,v),[2+(2-g)/w[0],2+(2-g)/w[1],m.sqrt(3/x)*u,p*e[0]/u**4,*mins]
def series(p,t):
    last=None
    for i in range(-12,13):
        a=m.power(10,m.mpf(i)/12)
        try:
            last,r=state(p,t,a,last)
        except ValueError:
            return ('stop',a)
        if i in [-12,0,12]:yielded.append((a,r))
    return ('ok',a)
def hub(p,D):
    d=m.findroot(lambda d:3*d*(1-d)+2*p*d**3-D,(0,.5),tol=m.mpf('1e-35'))
    assert 0<d<.5
    X=3*d*(1-d)
    L=3-6*d
    C=4-4*D*L/(X*(L+6*p*d*d))
    return X,C,-2*d**3*L/(X*(L+6*p*d*d))
def leaf(p,t,Z):
    c=p/(1-2*p)
    def eq(x,u,v):
        return x-c*(u**3+v**3-2),x-Z*u**2/p+3*u*(u-1),t*(x*v*v+3*v**3*(v-1))-Z*u**4/p
    x,u,v=m.findroot(eq,((1+1/t)*Z,1,1),tol=m.mpf('1e-35'))
    assert min(x,u,v)>0
    return m.log(x/u**2)
def fisher(p,t):
    Zs=[m.mpf(z) for z in ['.00001','.0001','.001','.003']]
    def d(f,a,h):return (f(a+h)-f(a-h))/(2*h)
    out=[]
    for h in [m.mpf('1e-8'),m.mpf('1e-11')]:
        J=m.matrix([[d(lambda a:leaf(a,t,z),p,h), d(lambda a:leaf(p,a,z),t,h)] for z in Zs])
        F=10000*J.T*J
        out.append([F[0,0],F[0,1],F[1,1],m.det(F)/F[1,1]])
    err=max(abs(1-a/b) for a,b in zip(*out))
    print('F pp pt tt profiled_pp relative error',fmt(*out[-1],err))
    assert err<1e-7
if __name__=='__main__':
    f=m.mpf(5)/27
    print('reference ratio',fmt(t0))
    for t,E in [(t0,m.mpf('.009241')),(f,1),(f,m.mpf('2.19')),(t0,m.mpf('10.33'))]:
        print('reference t E/p CL CR m/H_L Z min(K C S0 S1 G)',fmt(t,E,*state(p0,t,E)[1]))
    for t in [f,t0]:
        print('fixed t',fmt(t))
        for p in [m.mpf(s) for s in ['.000001','.0001','.001',str(p0),'.01','.05','.1','.25','.4','.49']]:
            yielded=[]
            status=series(p,t)
            for a,r in yielded:print('p E/p CL CR m/H_L Z min(K C S0 S1 G)',fmt(p,a,*r))
            if status[0]!='ok':print('stop p E/p',fmt(p,status[1]))
    print('Fisher leaf at fitted p, t=5/27')
    fisher(p0,f)
    for p in [p0,m.mpf('.25'),m.mpf('.49')]:
        vals=[hub(p,m.mpf(z)) for z in ['.1','.3','.5','.7']]
        print('hub p C1 C2 C3 C4 Ipp',fmt(p,*[v[1] for v in vals],10000*sum(v[2]**2 for v in vals)))
def evidence():
    import numpy as np
    from scipy.optimize import brentq
    from scipy.integrate import quad
    Ds=np.array([.1,.3,.5,.7])
    def ll(p,shift):
        def one(z):
            d=brentq(lambda d:3*d*(1-d)+2*p*d**3-z,0,.5,xtol=1e-15)
            return np.log(3*d*(1-d)/z)+shift
        return -5000*sum(one(z)**2 for z in Ds)
    for shift in [0,.01]:
        for end in [.5,.01]:
            val,err=quad(lambda p:np.exp(ll(p,shift)-ll(0,shift))/end,0,end,epsabs=1e-12,epsrel=1e-12)
            print('synthetic null log gain, p max, evidence vs Einstein','%.5g %.5g %.8g'%(shift,end,val))
            assert err<1e-9
evidence()
