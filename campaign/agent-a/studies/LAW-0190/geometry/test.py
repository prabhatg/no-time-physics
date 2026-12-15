"""Analytic time integral and spatial product quadrature, one scalar component."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
h=.25
def setup(n):
    global W,B,ax,Byz,oneB
    z,w=roots_legendre(n)
    z=(z+1)*.5
    w=w*1.5*z**2
    a=np.pi*z**3
    ax=a[:,None,None]
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    B=F(ax)*F(a[None,:,None])*F(a[None,None,:])
    Byz=F(a[None,:,None])*F(a[None,None,:])
    d=2*np.sin(a*.5)**2/3
    oneB=d[:,None,None]+F(ax)*(d[None,:,None]+F(a[None,:,None])*d[None,None,:])
def F(k):
    return (2+np.cos(k))/3
def avg(x):
    return np.sum(W*x)
def energy(x,b,l):
    d=oneB if b is B else 1-b
    return 2*np.arcsinh(l*np.sqrt((x+1.5*d)/b))
def calc(x,b,l):
    E=energy(x,b,l)
    a=l/(2*h*b*np.sinh(E))
    return E,a
def L(x,l=1.):
    return avg(np.log(h*B/l)+energy(x,B,l))
def J(x,l=1.):
    return avg(calc(x,B,l)[1])
def rest(x):return 2*np.arcsinh(np.sqrt(x))
def pair(x,l=1,p=0.,diag=False):
    if diag:
        d=p/(2*np.sqrt(2))
        v=F(ax-d);w=F(ax+d);z=F(ax).reshape(1,1,-1)
        a0=v*v.reshape(1,-1,1)*z; b0=w*w.reshape(1,-1,1)*z
        a1=v*w.reshape(1,-1,1)*z; b1=w*v.reshape(1,-1,1)*z
        a=np.stack([a0,a1]); b=np.stack([b0,b1]);
    else:
        a=Byz*F(ax-p*.5)
        b=Byz*F(ax+p*.5)
    e,A=calc(x,a,l)
    f,D=calc(x,b,l)
    S=e+f
    C=np.sinh(S)*A*D*W/(2 if diag else 1)
    U=2*np.sinh(S*.5)**2
    def bubble(Y):
        return np.sum(C/(U-2*np.sinh(Y*.5)**2))
    def rates(Y):
        den=U-2*np.sinh(Y*.5)**2
        T=C/den
        c=1/np.tanh(S)-np.sinh(S)/den
        ea=c-1/np.tanh(e)
        fa=c-1/np.tanh(f)
        xx=np.sum(T*l*(A*ea+D*fa))
        ll=np.sum(T*(2+2*np.tanh(e*.5)*ea+2*np.tanh(f*.5)*fa))
        yy=np.sum(T*np.sinh(Y)/den)
        return np.sum(T),xx,ll,yy
    return bubble,rates,2*energy(x,F(p/(2*np.sqrt(2)))**2 if diag else F(p*.5),l)
def examine(m,details=False):
    x=m*m
    M=1.5*rest(x)
    g=1/pair(x)[0](M)
    c=J(x)
    i=pair(x)[0](0)
    stable=L(x)
    result=[]
    j0=J(0)
    l0=L(0)
    for r in (2,4,8,16,32,64,128):
        t=x*r
        slope=(j0+J(2*t)-2*c)/x
        diff=t*t/g+l0+L(2*t)-2*stable-2*c*(t-x)
        result.append((r,slope,diff/t**2,diff/t**2+3/g))
    if details:
        print(f'm={m:g} g={g:.10f} 1/g−Π0={1/g-i:.8f} J={c:.8f}')
        for a in result:print('%3d %12.6f %12.6f %12.6f'%a)
    return np.array(result)
u=2.
def pole(x,g,l,p):
    bubble,rates,edge=pair(x,l,p)
    assert bubble(0)*g*l<1
    y=brentq(lambda y:bubble(y)*g*l-1,0,edge*.9999999,xtol=1e-15)
    return y,rates(y)
def run(m,kind,detail=False,fd=False):
    x=m*m
    M=1.5*rest(x)
    g=1/pair(x)[0](M)
    c=J(x)
    b=x-2*u*c if kind else x
    w=rest(x)
    E,A=calc(x,B,1.)
    Jl=-avg(A*np.tanh(E*.5)**2)
    Jx=-avg(A*A/np.tanh(E))
    dx0=2*u*Jl/(1-2*u*Jx) if kind else 0.
    r=2*np.tanh(w*.5)
    dx1=2*x*(w/r-1)
    Xs=[dx0,dx1,dx1]
    ys=[]
    for p in (0.,w):
        Y,(a,xx,ll,yy)=pole(x,g,1,p)
        if p==0:
            assert abs(Y-M)<1e-10
            tune=-1-(yy*Y+ll+xx*dx1)/a
        bare=F(p*.5)
        e=energy(x,bare,1)
        z=4*np.arcsinh(np.sin(p*.25))
        out=[p,Y,e]
        for regime,(xp,eta) in enumerate(zip(Xs,(0.,0.,tune))):
            bp=xp*(1-2*u*Jx)-2*u*Jl if kind else xp
            # Charge, moving composite, Wilson photon
            ep=2*np.tanh(e*.5)+xp/(2*h*bare*np.sinh(e))
            yp=-((1+eta)*a+ll+xx*xp)/yy
            ph=4*np.tanh(z*.25)/z if p else 1.
            v=2*avg(-1+2*np.tanh(E*.5))
            v+=2*c*bp-((x-b)**2/(2*u) if kind else 0.)
            if fd:
                def pert(d):
                    l=1+d
                    xg=brentq(lambda xx:xx-b-d*bp-2*u*J(xx,l),.5*x,1.5*x,xtol=1e-15) if kind else x+d*bp
                    g1=g*(1+d*eta)
                    h1=2*L(xg,l)-(l*(xg-b-d*bp)**2/(2*u) if kind else 0.)
                    return np.array([xg,energy(xg,bare,l),pole(xg,g1,l,p)[0],h1])
                hstep=min(1.e-5,4.e-5*x/max(abs(xp),.000001))
                slope=(pert(hstep)-pert(-hstep))/(2*hstep)
                expected=np.array([xp,ep,yp,v])
                diff=np.max(np.abs(expected-slope)/(1+np.abs(expected)))
                assert diff<1.e-6,(m,kind,regime,p,diff,slope,expected)
            out.extend([bp,xp,eta,ep/e,yp/Y,ph,v])
            if detail:
                print('%7.4f %s %d %3s %11.7f %11.7f %11.7f %11.6f %12.6f %10.6f %11.6f'%(m,'quart' if kind else 'bound',regime,'mov' if p else '0',bp,xp,eta,ep/e,yp/Y,ph,v))
        ys.append(out)
    return np.array(ys)
def study(n,details=False):
    setup(n)
    print('nodes',n)
    out=[]
    for m in (.1,.05,.025,.0125):
        out.extend(examine(m,details).ravel())
    g0=1/pair(.1**2)[0](1.5*rest(.1**2))
    if details:
        print('fixed g(m=.1), m, 1/g−Π(0)')
        for m in (.1,.05,.025,.0125):
            print(m,'%.9f'%(1/g0-pair(m*m)[0](0)))
        print('m  model regime p  b_dot  x_dot  dlogg  r_charge  r_pair  r_light  f_dot')
    for kind in [False,True]:
        for m in (.1,.05,.025,.0125):
            out.extend(run(m,kind,details,details).ravel())
    return np.array(out)
if __name__=='__main__':
    a=study(36)
    b=study(52,True)
    c=study(64)
    for left,right in ((a,b),(b,c)):
        print('scaled quadrature drift %.3g'%np.max(abs(left-right)/(1+abs(right))))
    assert np.max(abs(b-c)/(1+abs(c)))<1e-5
    print('central differences verified')
