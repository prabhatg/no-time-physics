"""WAIST and twin audits. Simulations use count records over independent orders."""
import numpy as np
import sympy as sy
from scipy.special import roots_legendre
from scipy.optimize import brentq


def expected_pair(C):
    t,u = sy.symbols('t u')
    c = sy.cosh(sy.Rational(1,2))
    T,R2 = c/2,(c*c-1)/4
    a = sy.Rational(1,8)
    g = 8*(1-8*t)**4*(1+32*t-C*(8*t)**2)
    r=1+512*sy.integrate(t**3*g,(t,0,a))
    print('AP ratio',r)
    assert r==(1 if C!=15 else sy.Rational(503,504))
    early = (sy.integrate(t**3*(1+g),(t,0,a/4))+sy.integrate((a/2-t)**3*(1+g),(t,a/4,a/2)))*32*16/a**4
    print('early marker ratio',early,'error',.5*np.exp(-384*.0625*(np.sqrt(float(early))-1)**2/2))
    for n in [64,128]:
        q,w=roots_legendre(n)
        O=(1+sy.lambdify(t,g,'numpy')((q+1)/16))**.25
        F=lambda f: (float(c)-.25)*f(1.)+np.dot(w,f(O))/8
        p=brentq(lambda p:F(lambda y:p/np.hypot(p,y))-np.sinh(.5),0,2)
        print('nodes p duration',n,p,F(lambda y:y*y/np.hypot(y,p)))

    h = sy.Rational(1,4)-2*T*t+t*t
    V = h*h-6*h*t*t/5+3*t**4/7+4*R2*t*t/5+8*t**4/35
    lin = sy.integrate(sy.expand(t**3*g*V),(t,0,a))/18
    quad = 16*sy.integrate(t**3*g*sy.integrate(g.subs(t,u)*(u-t)**3,(u,t,a)),(t,0,a))/9
    delta = sy.simplify(2*(lin+quad)*384**2)
    print('linear quadratic changes',*(float(2*x*384**2) for x in (lin,quad)))
    print('pair change exact',delta,'decimal',float(delta))
    return float((sy.Rational(1,10)+delta)/r**2),float(r)


def ap_sample(rng,n,twin):
    # Unboosted A at origin, P at time .5, in AP rest frame.
    pts=[]
    while n>0:
        k=10*n if twin else n
        rad=.25*rng.random(k)**.25
        time=np.where(rng.random(k)<.5,rad,.5-rad)
        pos=rng.normal(size=(k,3))
        pos*= (rad*rng.random(k)**(1/3)/np.linalg.norm(pos,axis=1))[:,None]
        z=np.c_[time,pos]
        if twin:
            u=np.minimum(1.,8*(np.cosh(.5)*time+np.sinh(.5)*pos[:,0]))
            weight=1+8*(1-u)**4*(1+4*u-(12.5 if twin==1 else 15)*u**2)
            assert np.min(weight)>0 and np.max(weight)<=9.
            z=z[rng.random(k)*9<weight][:n]
        pts.append(z)
        n-=len(z)
    return np.vstack(pts)


def twin_test(out):
    rng=np.random.default_rng(34221)
    targets=[(.1,1),expected_pair(sy.Rational(25,2)),expected_pair(15)]
    data=[]
    for i,(target,ratio) in enumerate(targets):
        values=[]
        for j in range(384):
            n=rng.poisson(256*ratio)
            if n<2:
                edges=0
                frac=0.
            else:
                x=ap_sample(rng,n,i)
                a,b=np.triu_indices(n,1)
                y=x[a]-x[b]
                edges=int(np.sum(np.square(y[:,0])>np.square(y[:,1:]).sum(1)))
                frac=2*edges/(n*(n-1))
            print('pairs',i,j,n,edges,file=out)
            values.append(frac)
        data.append((np.mean(values),np.std(values,ddof=1)/np.sqrt(len(values))))
        print('twin index target antichain-at-two mean SE z',i,target,1-target,*data[-1],(data[-1][0]-target)/data[-1][1])
    print('separation in SE',(data[1][0]-data[0][0])/np.hypot(data[1][1],data[0][1]))


def star_delta(n,p=8):
    # Dimensionless AP volume fractions. Integrate change only in the initial slab.
    X,w=roots_legendre(n)
    u=(X+1)/2
    T,R=.5*np.cosh(.5),.5*np.sinh(.5)
    g=lambda x:8*(1-x)**4*(1+4*x-12.5*x*x)
    t=u[:,None,None]/8
    r=t*u[None,:,None]
    z=X[None,None,:]
    v=((T-t)**2-R**2-r*r+2*R*r*z)**2*16
    a=u[:,None]+(1-u[:,None])*u[None,:]
    change=1/8*np.sum((1-u[:,None])*w[None,:]*.5*g(a)*(a-u[:,None])**3,axis=1)
    # 512 /8^4 =1/8
    twin=v+change[:,None,None]
    return np.sum((((1+g(8*t))*twin**p-v**p)*(u[:,None,None]**3*u[None,:,None]**2))*
                  w[:,None,None]*w[None,:,None]*w[None,None,:])*(3/64)
    # measure 4pi/V_AP × δ^4 × du × dy × dz/2 = 3/8 × du × dy × dz/2


def stars(out):
    from math import prod
    rng=np.random.default_rng(34223)
    for i in [1,8]:
        for n in [48,64]:
            delta=star_delta(n,i)
            print('star order n delta',i,n,delta)
    # For flat AP, integrating (u v)^(2p) in null coordinates gives inverse moment
    flat=12/(17*18*18*19)
    print('flat8',flat)
    data=[]
    for i in [0,1]:
        values=[]
        for j in range(384):
            n=rng.poisson(256)
            if n<9:
                count=0
            else:
                x=ap_sample(rng,n,i)
                # Orient comparable pairs with the earlier site as root.
                a,b=np.triu_indices(n,1)
                z=x[b]-x[a]
                mask=np.square(z[:,0])>np.square(z[:,1:]).sum(1)
                idx=np.where(z[:,0]>0,a,b)[mask]
                k=np.bincount(idx,minlength=n)
                count=sum(prod(range(int(r)-7,int(r)+1)) for r in k if r>=8)
            print('stars',i,j,n,count,file=out)
            values.append(count/max(1,prod(range(n-8,n+1))))
        data.append((np.mean(values),np.std(values,ddof=1)/np.sqrt(len(values))))
        print('stars index mean SE',i,*data[-1])
    print('star separation SE',(data[1][0]-data[0][0])/np.hypot(data[1][1],data[0][1]))


def controls(out):
    twin_test(out)
    stars(out)


# The scale calibration is DENS=2πρ c² δ², with c=1.
width=.1
c,C,h=1.,1.6,.4
centers=(np.arange(10)-4.5)*width


def sample(rng,rate,d,N,trials):
    # Split by receiver-centered cells. Each point contributes once to a ring.
    # For two B tags on both sides of the slice, forward and reverse can overlap.
    bound=(c+width/2)**2
    mu=N*bound*np.exp(rate*(centers+width/2))
    count=rng.poisson(mu,size=(trials,len(centers)))
    idx=np.repeat(np.arange(count.size),count.ravel())
    n=len(idx)
    y=(rng.random(n)-rng.random(n))*width/2
    w=width-2*abs(y)
    r=c+(rng.random(n)-.5)*w
    valid=rng.random(n)*bound<r*r*np.exp(rate*(y-width/2))
    idx=idx[valid];r=r[valid];y=y[valid]
    rB=np.sqrt(r*r+d*d-2*d*r*(2*rng.random(len(idx))-1))
    mc,past,future=[np.bincount(ix,minlength=count.size).reshape(count.shape)
                    for ix in [idx,idx[abs(rB-c-y)<h],idx[abs(rB-c+y)<h]]]
    # Larger ring independent. Exact one-dimensional quadrature of its Poisson mean.
    x,v=roots_legendre(32)
    u=width*(x+1)/4
    w=width-2*u
    def m(a):
        return N*2/width**2*np.sum(v*width/4*w*(a*a+w*w/12)*2*np.cosh(rate*u))*np.exp(rate*centers)
    M=rng.poisson(m(C),size=count.shape)
    X=(past+future)*.5
    if h+width/2<=d<=2*c-h-width/2:
        meanX=(m(C)-m(c))*c*c*h/((C*C-c*c)*d)
        print('z mc, M, X (last conservative)',*['%.6g'%((q.sum()-trials*pred.sum())/np.sqrt(trials*pred.sum())) for q,pred in [(mc,m(c)),(M,m(C)),(X,meanX)]])
    return np.stack([mc,M,past,future],axis=-1)


def read(raw,N):
    little,large,f,b=[raw[:,:,j] for j in range(4)]
    Z=(large-little)*c*c/(C*C-c*c)
    W=Z/N
    local=np.maximum(0.,W)**.25
    time=width*local.sum(1)
    dist=h*np.maximum(0,Z.sum(1))/(.5*(f+b).sum(1)+.5)
    return np.stack([time,dist*local[:,2],dist*local[:,7],
                      dist,dist*time],axis=1)


def summary(f,name,a):
    E=a-1
    y=np.sqrt(np.mean(E*E))
    se=np.std(E*E,ddof=1)/np.sqrt(len(E))/(2*y)
    print(name,'bias RMS half q025 q975 miss05 zero',*['%.7g'%v for v in [E.mean(),y,1.96*se,*np.quantile(E,[.025,.975]),sum(abs(E)>.05),sum(a==0)]],file=f)


def rails(out):
    import sys
    rng=np.random.default_rng(34222)
    cases=[(gamma,d) for gamma in (0,2,4) for d in (.65,1.35)]+[(2,.1),(2,1.9)]
    for i,(rate,d) in enumerate(cases):
        for N in (256,1024):
            print('case gamma d N',i,rate,d,N)
            raw=sample(rng,rate,d,N,256)
            for j,row in enumerate(raw):
                print('r',i,N,j,*row.ravel(),file=out)
            estimates=read(raw,N)
            true=[8*np.sinh(rate/8)/rate if rate else 1.,
                  d*np.exp(-rate/16),d*np.exp(rate/16),d,d*np.exp(rate/16)]
            print('truth',*true,'empty bins',sum((raw[:,:,0]>=raw[:,:,1]).ravel()),'empty B',sum(raw[:,:,2:].sum((1,2))==0))
            for j,name in enumerate(['duration','early','late','comoving','static-late']):
                summary(sys.stdout,name,estimates[:,j]/true[j])


if __name__=='__main__':
    with open('records.dat','w') as out:
        controls(out)
        rails(out)
