"""Tree-level test of a resolved S -> photon photon chi bin."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import sqrt
eta=np.diag([1.,-1.,-1.,-1.])
p=np.array([1.,0.,0.,0.])
outer=np.outer
def dot(a,b):return a@eta@b
def F(k,e):return outer(k,e)-outer(e,k)
def phot(k,e,l,f):
    a,b=F(k,e),F(l,f)
    x=a@eta@b.T
    return x+x.T-eta*np.trace(x@eta)/2
def matter(k,e,l,f,q,frac=1.,checks=False):
    K=k+l
    D=dot(k,l)*dot(e,f)-dot(k,f)*dot(l,e)
    TS=outer(p,K)+outer(K,p)-eta*(dot(p,K)-1)
    contact=phot(k,e,l,f)
    T=frac*contact-D*TS/(dot(K,K)-1)
    for a,b,c,d in ((k,e,l,f),(l,f,k,e)):
        V=a+q
        J=dot(c,V)*d-dot(d,V)*c
        if checks:
            assert abs(dot(V,J))<1e-12
            assert np.max(abs(phot(a,b,-V,V)))<1e-12
        T+=phot(a,b,-V,J)/dot(V,V)
    return T,contact
def amp(t,b):
    s=1-t-b
    return s*(t+b)/(2*t*b)-s*s/(t+b)
def maximum(A):return np.max(np.abs(A))
def solve(t,x):
    b=(1-t)*(1-x)
    E=(1-b)/2
    X=sqrt(t*x*(1-x))
    z=x-E
    k=np.array([E,X,0.,z])
    l=np.array([(1-t)/2,0.,0.,-(1-t)/2])
    q=p-k-l
    assert maximum(k+l+q-p)<1e-14
    assert max(abs(dot(v,v)) for v in [k,l,q])<1e-14
    assert abs(2*dot(k,q)-t)<1e-14 and abs(2*dot(l,q)-b)<1e-14
    bases=[np.array([0.,z/E,0.,-X/E]),np.array([0.,0.,1.,0.])]
    truth=amp(t,b)
    scale=max(1.,abs(truth))
    mat=np.zeros((2,2))
    nc=0.
    err=0.
    for i,e in enumerate(bases):
        for j,f in enumerate(np.eye(4)[1:3]):
            T,C=matter(k,e,l,f,q,checks=True)
            mat[i,j]=np.trace(T)
            err=max(err,maximum(T-matter(l,f,k,e,q)[0])/scale,
                    maximum(matter(k,k,l,f,q)[0])/scale,
                    maximum(matter(k,e,l,l,q)[0])/scale,
                    maximum(q@eta@T)/scale,
                    abs(np.trace(C)-(1-i-j)*t*b)/scale)
            nc=max(nc,maximum(q@eta@(T-C)))
    err=max(err,maximum(mat-truth*np.eye(2))/scale)
    assert err<1e-8,(t,x,err,mat,truth)
    if t==.2 and x==.5:
        print('missing contact max Ward residual %.7f'%nc)
        assert nc>1e-4
    residue=t*t*np.sum(mat**2)/.5
    if t==1e-6:assert abs(residue/x**2-1)<.001
    return residue,err
def bin_rate(T,N):
    z,w=leggauss(N)
    t=T*(1.5+.5*z[:,None]);x=.5+.25*z[None,:]
    b=(1-t)*(1-x)
    def integral(f):return T/8*(w@((1-t)*f)@w)
    k=integral(4*amp(t,b)**2)
    # Additional scalar contact with the same χB photon tensor. Its
    # interference vanishes after summing the two diagonal polarizations.
    shift=integral(4*(t*b)**2)
    base=(.75**3-.25**3)/(6*T)
    return np.array([k,k/base,shift/k])
for t in (1e-6,.001,.03,.2,.51):
    vals=[solve(t,x) for x in [.1,.25,.5,.75,.9]]
    print('t %.6f residues'%t,*['%.9f'%v[0] for v in vals],'tensor checks passed')
print('T integral ratio_to_leading relative_extra_contact')
for T in [.01,.001,.0001,.00001]:
    c,d=[bin_rate(T,n) for n in (20,40)]
    assert maximum(c/d-1)<1e-9
    if T<=.001:assert abs(d[1]-1)<.03
    print('%.5f %.11g %.11g %.9g'%(T,*d))
t=1e-5
print('symmetric soft 2tA %.9f'%(2*t*amp(t,t)))
assert abs(2*t*amp(t,t)-1)<.001

# Extension after the first numerical trial. Project polynomial contacts.
from fractions import Fraction as FQ
from math import comb,log,pi
edges=list(map(FQ,('.02','.05','.15','.30','.50')))
def moment(a,b,k):
    return sum((-1)**i*comb(k,i)*(b**(k+i+1)-a**(k+i+1))/(k+i+1) for i in range(k+1))
def row(k):return [moment(a,b,k) for a,b in zip(edges,edges[1:])]
def solve_linear(A):
    A=[r[:] for r in A]
    for i in range(4):
        A[i]=[v/A[i][i] for v in A[i]]
        for h in range(4):
            if h!=i:
                A[h]=[x-A[h][i]*y for x,y in zip(A[h],A[i])]
    return [r[-1] for r in A]
W=solve_linear([row(k)+[int(k==0)] for k in (0,1,2,4)])
def dotw(k,n=1):return sum(w**n*x for w,x in zip(W,row(k)))
assert [dotw(k) for k in (0,1,2,4)]==[1,0,0,0]
print('projection weights',*['%.11f'%float(w) for w in W])
print('third moment %.11f'%float(dotw(3)))
assert dotw(3)!=0
def v(n):
    a=FQ(1,4);b=FQ(3,4)
    return log(3)+float(sum((-1)**i*comb(n,i)*(b**i-a**i)/i for i in range(1,n+1)))
I0=log(3)-.75
I2=float(dotw(2,2))*v(2)-4*float(dotw(3,2))*v(3)+4*float(dotw(4,2))*v(4)
def count_integral(y):
    ell=log(y/(1-y))
    return (-1/y+1/(1-y)+2*ell)*v(2)-4*ell*v(3)+4*y*v(4)
C=count_integral(.5)-count_integral(.02)
def stats(N,mode):
    A,w=leggauss(N); u=.5+A[:,None]/4
    out=np.zeros(3)
    for a,b,c in zip(edges,edges[1:],W):
        dy=float(b-a)/2
        y=float(b+a)/2+dy*A[None,:]
        z=y*(1-y)
        s=1-u
        k=amp(u*y,u*(1-y))
        if mode==1:
            k+=7+u;B=(2-u)*u*u*z
        elif mode==2:
            k+=z*z;B=0.
        else:B=0.
        rate=4*(k*k+B*B)
        q=float(c)*z*z
        for n in range(3):
            out[n]+=dy/4*(w@((u*rate)*(q**n))@w)
    return out
for mode in range(3):
    a=stats(32,mode)
    print('control',mode,'count weighted second',*['%.10g'%r for r in a])
    if mode==0: assert maximum(a-[C,I0,I2])<1e-10
    if mode!=2: assert abs(a[1]-I0)<1e-10
    else: assert abs(a[1]-I0)>1e-5
    print('effective fraction %.10g'%(a[1]**2/(a[0]*a[2])))
print('ideal Born trials per 25 squared SNR times g^2 M^2','%.9g'%(25*8*pi**2*I2/I0**2))

# Untagged tensor contribution. Same ordered phase space as scalar.
Itt=(v(0)+v(4))*float(dotw(4,2))
print('tensor variance %.11g, ratio to scalar before couplings %.11g'%(Itt,Itt/I2))
for a in [9.19128e-7,1.512374e-5]:
    print('a %.7g untagged cost times g^2 M^2 %.9g'%(a,25*8*pi**2*(I2+(4/a-2)*Itt)/I0**2))

# Additional independent symbolic polarization check following TT exploration.
import sympy as sy
t,x,X=sy.symbols('t x X',real=True)
b=(1-t)*(1-x);u=t+b;s=1-u
E=(1-b)/2;z=x-E
V=sy.Matrix
p=V([1,0,0,0]);k=V([E,X,0,z]);l=(1-t)*V([1,0,0,-1])/2;q=p-k-l
Y=V([0,0,1,0]);K=2*V([0,q[3],0,-q[1]])/u
eta=sy.diag(1,-1,-1,-1)
def ch(a):
    num=sy.together(a).as_numer_denom()[0]
    assert sy.rem(sy.expand(num),X**2-t*x*(1-x),X)==0
def dot(a,b):return (a.T*eta*b)[0]
def phot(k,e,l,f):
    x=(k*e.T-e*k.T)*eta*(l*f.T-f*l.T).T
    return x+x.T-eta*sy.trace(x*eta)/2
for i,e in enumerate([V([0,z,0,-X])/E,Y]):
    for j,f in enumerate([V([0,1,0,0]),Y]):
        CT=phot(k,e,l,f)
        D=dot(k,l)*dot(e,f)-dot(k,f)*dot(l,e)
        h=k+l
        T=CT+D*(p*h.T+h*p.T-eta*(dot(p,h)-1))/u
        for a,c,d,r,m in [(k,e,l,f,t),(l,f,k,e,b)]:
            L=a+q
            J=dot(d,L)*r-dot(r,L)*d
            ch(dot(J,L))
            T+=phot(a,c,-L,J)/m
        for a in q.T*eta*T:ch(a)
        ch(sy.trace(T)-(s*u/(2*t*b)-s*s/u)*(i==j and 1 or 0))
        ch((K.T*T*K-Y.T*T*Y)[0]-((1+s*s)/(2*u) if i==j else 0))
        ch(2*(K.T*T*Y)[0]-(j-i)*(1+s)/2)
        print(i,j,'exact scalar and TT projections')
