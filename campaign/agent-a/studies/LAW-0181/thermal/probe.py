"""Exact two-state swaps at fixed energy, plus canonical neutral projection."""
from gas import np,pi,exp,log,sqrt,asinh,fermion,combinations_with_replacement
from numpy.polynomial.legendre import leggauss
def projected(L,M):
    m=.1; t=16
    j=np.array(list(combinations_with_replacement(range(L//2+1),3)))
    a,b,c=j.T
    w=np.where(a==c,1,np.where((a==b)|(b==c),3,6))*np.prod(1+((j>0)&(j<L//2)),axis=1)
    assert tuple(j[1])==(0,0,1) and w.sum()==L**3
    k=j*(2*pi/L)
    e=fermion(m,(4*np.sin(k/2)**2).sum(1),(np.sin(k)**2).sum(1))
    f=1/(1+np.exp(e*t))
    v=f*(1-f)
    Z=U=Dn=0.
    for x in np.array_split(np.cos(np.arange(M)*2*pi/M),M//64):
        C=1-2*(1-x[:,None])*v
        z=np.exp(np.log(C)@(2*w))
        Z+=z.sum()
        U+=z@(((v*x[:,None]+f*f)/C)@(4*w*e))
        Dn+=z@(1/C[:,1])
    # M grid aliases only charge tails |Q|>=M; Markov with exp(Q)
    logbound=log(2)+np.log1p(2*v*(np.cosh(1)-1))@(2*w)-M
    assert logbound<-250
    u=(4*w*e)@f
    return np.array([Z/M,u*t**4/L**3,U/Z*t**4/L**3,Dn/Z*f[1]**2,Dn/Z*(1-f[1])**2,e[1]])
def light(L,h):
    e=2*asinh(np.sin(pi/L))
    p=exp(-16*e)
    n=np.arange(128)
    w=(1-p)*p**n
    a=w@np.sin(h*np.sqrt(n))**2
    b=w@np.sin(h*np.sqrt(n+1))**2
    assert abs(a-p*b)<1e-12
    return a,b,e
def photongrid(t,n):
    x,w=leggauss(n)
    w=w/2
    d=4*np.sin((x+1)*pi/4)**2
    # break into x-largest sectors with variable coordinates u,v
    x=(x+1)*pi/2
    X=x[:,None,None]
    d=4*(np.sin(X/2)**2+np.sin(X*x[None,:,None]/(2*pi))**2+np.sin(X*x[None,None,:]/(2*pi))**2)
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]*3*(X/pi)**2
    e=2*np.arcsinh(np.sqrt(d)/2)
    return 2*t**4*(W*e/np.expm1(e*t)).sum()
for t in (8,16,32,64):
    a,b=photongrid(t,32),photongrid(t,64)
    print('infinite',t,'u/T^4 %.10g %.10g relative %.6f'%(a,b,b/(pi*pi/15)-1))
print('L Pr(Q=0) grand neutral pair-up pair-down E')
for L in (16,32,64):
    y=projected(L,2048)
    z=projected(L,4096)
    assert max(abs(y-z))<1e-9
    print(L,*['%.10g'%q for q in y])
    f,g,e=y[-3:]
    assert abs(f/g-exp(-32*e))<1e-11
for name,u,v,G in [('photon',*light(64,.7)),('pair',f,g,2*e)]:
    print(name,'gap %.10g up %.10g no %.10g down %.10g no %.10g beta %.10g'%(G,u,1-u,v,1-v,log(v/u)/G))
    assert abs(log(v/u)/G-16)<1e-11
a,b,d=light(64,.7)
print('random unresolved bath beta, lower gap assumed %.10g'% (log((b+g)/(a+f))/d))
