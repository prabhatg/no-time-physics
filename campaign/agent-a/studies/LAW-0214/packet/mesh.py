import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
pi=np.pi
MP=np.sqrt(8*np.log(2)/3/(2*pi))
GeV=MP/1.22089e19
m=.00051099895069*GeV
Z=4*pi*137.036
alpha=1/137.036
U=.126280761715
light=[(m,1),(206.7682830*m,1),(3477.23*m,1)]+[(l*GeV,w/3) for l,w in [(.35,4),(.35,1),(.35,1),(1.5,4),(4.8,1),(173,4)]]
rows=[(r,2*w,-2*w/3) for r,w in light]+[(8.292849387e14*GeV,36,0),(1.1645666498e18*GeV,104,-2/3)]
def line(order):
    x,w=roots_legendre(order)
    samples=np.linspace(-80,80,4001)
    Q=np.exp(samples)
    ans=0
    for mass,c,d in rows:
        a=4*mass**2
        H=np.arccosh(np.sqrt(U/a))
        y=(x+1)*H/2
        t=a*np.cosh(y)**2
        v=np.tanh(y)**2
        rho=H*w*v*(c+d*v)/Z
        ans+=np.sum(rho[:,None]/(1+Q/t[:,None]),axis=0)
    return CubicSpline(samples,1/(.01+ans))
h=line(256)
s=np.linspace(-48,56,5201)
print('interpolation nodes, h low/high and max discrepancy to 160-node rapidity rule',len(h.x),'%.9f'%h(-48),'%.9f'%h(56),'%.3g'%np.max(abs(h(s)-line(160)(s))))
def matrices(dx,M,N,control,extra):
    x=np.arange(-8-extra,24+extra,dx)+dx/2
    ii,kk=np.triu_indices(len(x))
    mid=(x[ii]+x[kk])/2
    d=(kk-ii)*dx
    X,V=roots_legendre(M)
    y,w=roots_legendre(N)
    a,b,g=np.zeros((3,len(mid)))
    for sign in [-1,1]:
      for v,t in zip(X,V):
        u=d+sign*dx*(v+1)/2
        p=np.exp(mid-u/2);q=np.exp(mid+u/2)
        Ep=np.hypot(m,p);Eq=np.hypot(m,q)
        pm=(2*np.exp(mid)*np.sinh(u/2))
        delta=pm*(p+q)/(Ep+Eq)
        pq=p*q
        low=2*np.log(abs(pm));high=2*np.log(p+q)
        s=(high-low)/2
        avgA=0;avgB=0
        for yi,wi in zip(y,w):
            L=low+(yi+1)*s
            Q=np.exp(L)
            cos=1-(Q-pm*pm)/(2*pq)
            A=(1+(m*m+pq*cos)/(Ep*Eq))/2
            r=delta*delta/Q
            F=2-m*m/(Ep*Eq)-A*r
            if np.min(L)<-80 or np.max(L)>80: raise ValueError("quadrature outside interpolator")
            term=wi*(100 if control else h(L))*F
            avgA+=term
            avgB+=term/(1+4*r)
        fac=alpha/(4*pi)*np.sqrt(pq/(Ep*Eq))*s*dx*t*(1-v)/4
        a+=fac*avgA
        b+=fac*avgB
        g+=fac*(avgA-avgB)*(Ep+Eq)/(2*delta)
    def form(j,sign):
        z=np.empty((len(x),len(x)))
        z[ii,kk]=j
        z[kk,ii]=sign*j
        if sign==-1:np.fill_diagonal(z,0)
        return z
    A=form(a,1);B=form(b,1)
    G=form(g,-1)+(B-A)/2
    P=(A+B)@G
    T=B-(P+P.T)/2
    return A,B,G,T
def top(T,n):
    a,f=eigh(T[:n,:n],subset_by_index=[n-1,n-1])
    return a[0],f[:,0]
print('intermediate margin, W_line, step, separation order, angular order, upper log p, max tree, max tapered, max induced, packet residual')
for control,dx,M,N,extra in [(*j,0) for j in [(True,.125,5,36),(False,.25,3,20),(False,.125,3,20),(False,.125,5,36),(False,.0625,4,30)]]+[(False,.125,5,36,8)]:
    A,B,G,T=matrices(dx,M,N,control,extra)
    cut=round(extra/dx)
    for end in [8,16,24]:
        n=round((8+end)/dx)
        t,f=top(T[cut:,cut:],n)
        fm=np.zeros(T.shape[0]);fm[cut:cut+n]=f
        a=fm@A@fm;b=fm@B@fm
        error=np.linalg.norm(G@fm)*(np.linalg.norm(A@fm-a*fm)+np.linalg.norm(B@fm-b*fm))
        assert abs(t-b-(a*a-b*b)/2)<=error+1e-12
        print(extra,int(control),dx,M,N,end,*('%.8f'%x for x in (top(A[cut:,cut:],n)[0],top(B[cut:,cut:],n)[0],t,error)))
