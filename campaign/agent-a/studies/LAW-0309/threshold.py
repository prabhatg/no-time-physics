"""Validated phase boundaries and numerical finite-section checks."""
from orders import *
from flint import arb as A,ctx
import numpy as np
from scipy.linalg import toeplitz
ctx.prec=200
u=A('0.344043410837');s=A(6).sqrt();c=s/(2*A.pi());f=1/(2*A.pi()*s);D=s/4
def m(t):return t-c*(1-u*t).log()
def root():
    l=A(0);h=A(1)
    for i in range(145):
        x=(l+h)/2
        if m(x)<D:l=x
        else:
            assert m(x)>D;h=x
    print('K root bracket',l.str(47),h.str(47))
    return l+A(0,'3e-44')
x0=root()
print('threshold K and F',x0.str(15),(1/u).str(15))
for d in range(1,33):
    b=3*d+4*d*d
    print('critical radii',d,(f*b*x0**(-1)).sqrt().str(11),(f*b*u).sqrt().str(11))
for r in [2,4,8]:
    ok=[];finite=[]
    for d in range(1,33):
        b=3*d+4*d*d;t=f*b/r**2
        row=[r,d,t.str(10)]
        if t*u<1:
            finite.append(d)
            M=m(t);row.append(M.str(10))
            if M<D:
                ok.append(d)
                row.append((1/(D-M)).str(10))
                # expected number of B factors in a normalized path expansion
                mean=t*(1+c*u/(1-u*t))
                row.extend([(mean/M).str(9),(mean/(D-M)).str(9)])
            else:assert M>D;row.append('K-unbounded')
        else:assert t*u>1;row.append('both-unbounded')
        print('r d t F K meanF meanK',*row)
    print('bounded d through',r,max(finite),max(ok))
# Nonnegative power-series transfer after alternating sign conjugation.
def series(d,r,n):
    a=3*d*f/r**2;b=4*d*d*f/r**2
    # log derivative: l'=u y'/(1-u y)
    w=[];h=[];k=[]
    for j in range(n):
        if j==0:w.append(A(0));h.append(A(0));k.append(1/D);continue
        y=a if j==1 else b if j==2 else A(0)
        w.append(u*(j*y+a*w[-1]+(b*w[-2] if j>1 else 0)))
        h.append(y+c*w[j]/j)
        k.append(sum(h[i]*k[j-i] for i in range(1,j+1))/D)
    return h,k
def tri(v):return toeplitz(list(map(float,v)),np.zeros(len(v)))
def direct(B,r):
    n=len(B);X=B*float(f)/r**2
    F=X.copy();v=np.eye(n)
    for i in range(1,n):
        v=v@(-float(u)*X)
        F-=float(c)/i*v
    return F,np.linalg.inv(float(D)*np.eye(n)+F)
def op(M):return np.linalg.norm(M,2)
for d in [1,2,5,6,13,14]:
    h,k=series(d,4,128)
    for n in [4,8,16,32,64,128]:
        S=np.eye(n,k=-1)
        M,N=tri(h[:n]),tri(k[:n])
        # Alternating inputs supply explicit certified lower bounds.
        lower=lambda v:sum((n-j)*x for j,x in enumerate(v[:n]))/n
        print('depth d n F K lowerF lowerK',d,n,'%.8g'%op(M),'%.8g'%op(N),lower(h).str(9),lower(k).str(9))
        if n<=8 and d<=6:
            F,K=direct(3*d*S-4*d*d*S@S,4)
            z=np.diag([(-1)**j for j in range(n)])
            assert abs(F+z@M@z).max()<1e-10 and abs(K-z@N@z).max()<1e-10
# Validate finite-height extremal inequalities on every small order.
count=0
for n in range(1,7):
    for P in multiplicity[n]:
        C=np.zeros((n,n));T=C.copy();height=[]
        for i,v in enumerate(P):
            height.append(1+max([height[j] for j in range(i) if v>>j&1] or [0]))
            for j in range(i):
                if v>>j&1:
                    m0=sum((v>>k&1)*(P[k]>>j&1) for k in range(j+1,i))
                    if m0==0:C[i,j]=1
                    if m0==1:T[i,j]=1
        d=int(max(C.sum(0).max(),C.sum(1).max(),1));a=max(height)
        F,K=direct(3*C-4*T,4)
        u1,u2=series(d,4,a)
        assert op(F)<=op(tri(u1))+1e-10 and op(K)<=op(tri(u2))+1e-10
        count+=1
print('finite height checks',count)
# Critical and supercritical examples, scale chosen by boundary, not fitted.
for d in [1,2,5]:
    b=3*d+4*d*d
    for name,t in [('K',x0),('F',1/u)]:
        r=(f*b/t).sqrt()
        h,k=series(d,r,128)
        print('boundary',name,d,*[v.str(9) for v in (k if name=='K' else h)[15::16]])
