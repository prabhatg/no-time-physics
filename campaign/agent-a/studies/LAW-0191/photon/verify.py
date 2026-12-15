from cell import assemble
import numpy as np
from numpy import cos,sin,pi
import itertools
from pole import *
def weights(a): return 3*2**a.bit_count()/81

# Independent uniform permutation construction.
def compute(p,m,q,coeff):
    x,y,u,v=p
    c=(cos(y/2),cos(u/2),cos(v/2))
    d=(cos((y+q[0])/2),cos((u+q[1])/2),c[2])
    h=lambda z:m*m+1.5*(1-(2+cos(x))*(1+2*z[0]**2)*(1+2*z[1]**2)*(1+2*z[2]**2)/81)
    V=W=0
    for a in range(8):
        indices=[j for j in range(3) if a>>j&1]
        prod=lambda z:np.prod(np.broadcast_arrays(1.,*[z[j] for j in indices]),axis=0)
        ps=list(itertools.permutations(indices+[3]))
        def mixed(X,Y):
            return sum(
                prod([Y[j] if j in r[:r.index(3)] else X[j] for j in range(3)])*f for f,r in zip(P,ps))/len(ps)
        P=[sum(val*(-1)**sum((k>>j)&1 for j in r[r.index(3)+1:]) for k,val in enumerate(coeff)) for r in ps]
        A=mixed(c,d);B=mixed(d,c)
        V=V+weights(a)*sin(x)/4*(A*prod(d)+B*prod(c))
        W=W+weights(a)*.5*(cos(x/2)**2*prod(c)**2*np.mean(np.square(P))-sin(x/2)**2*A*A)
    return 2*(W-V*V/h(d))/h(c)
rng=np.random.default_rng(191)
for n in [3]:
    p=2*pi*np.indices((n,)*4)/n
    for j in range(3):
        coef=rng.normal(size=8)/2
        q=2*pi*np.array([1,1])/n
        a=compute(p,.1,q,coef).mean()
        b=assemble(n,.1,q,191,opt=coef)
        print(j,'permutations %.9f links %.9f'%(a,b))
        assert abs(a-b)<1e-7

n=5
k=2*pi*np.arange(n)/n
wt=np.ones(n)/n
q=np.array([4*pi/n,1.45])
p=np.ix_(k,k,2*pi*np.arange(256)/256,k)
out=np.zeros((8,8))
lib.response(n,k,wt,.1,q[0],1,np.cos(q[1:]/2),out,0)
M=A@(out+np.triu(out,1).T)@A
for j in range(4):
    coef=rng.normal(size=8)/2
    a=compute(p,.1,q,coef).mean()
    b=coef@M@coef
    print(j,'real mesh %.12f contour %.12f'%(a,b))
    assert abs(a-b)<1e-10
for m in (.1,.0125):
    p=2*np.arcsinh(m)
    M=mask(44,m,0,[1])[0]
    Q=mask(44,m,p,[1],1)[0]
    print(m,'p=0 acoustic defect %.4g contact removed %.7g'%(abs(M[0]).max(),Q[0,0]))
    assert abs(M[0]).max()<1e-9 and Q[0,0]<0
# Direct check of polynomial and residue decomposition.
# With one symmetrized node kx=kz=k, ky=±k−p/2, the two energies interchange.
def node(k,m,p,b):
    karr=np.array([k])
    u=np.array([-.8,-.3,.4,.95,1.04,.2])
    h=np.sqrt((1+u)/2)
    E=[]
    for x in [k-p/2,k+p/2]:
        B=(2+cos(k))**2*(2+cos(x))/27
        E.append(2*np.arcsinh(np.sqrt((m*m+1.5*(1-B))/B)))
    D0=np.cosh(sum(E))
    assert u.max()<D0
    out=np.zeros((len(u),8,8))
    lib.response(1,karr,np.ones(1),m,p,len(h),h,out,0)
    out+=np.triu(out,1).transpose(0,2,1)
    for i,a in enumerate(h):
        R=np.diag([1/a if j&2 else 1 for j in range(8)])
        wil=np.diag([16*b*(np.sin((p+2*pi*(j&1))/4)**2+(1-(-1)**((j&2)//2)*a)/2+int(bool(j&4))) for j in range(8)])
        out[i]=R@(out[i]+A@wil@A/64)@R
    Q=np.stack([np.ones_like(u),-u,1/(1+u),-1/(D0-u)],axis=1)
    coeff=np.linalg.solve(Q[:4],out[:4].reshape(4,-1))
    err=np.max(abs(out[4:].reshape(2,-1)-Q[4:]@coeff))
    A0,L,J,S=coeff.reshape(4,8,8)
    T=np.array([j&2!=0 for j in range(8)])
    assert max(err,abs(L[T]).max(),abs(J[~T]).max(),abs(A0[T][:,T]).max())<1e-10
    eig=np.linalg.eigvalsh
    assert eig(S).min()>-1e-10 and eig(S)[-3]<1e-10 and eig(S)[-1]>0
    # Check independently constructed L on the untimed block.
    basis=np.eye(8)[~T]
    test=np.zeros_like(L)
    for y in [k-p/2,-k-p/2]:
        B=(2+cos(k))**2*(2+cos(y))/27
        Bp=(2+cos(k))**2*(2+cos(y+p))/27
        E=2*np.arcsinh(np.sqrt((m*m+1.5*(1-B))/B))
        pref=np.sin(k/2)**2*2*np.exp(-E)/(4*B*np.sinh(E))
        x=cos(y/2); yp=cos((y+p)/2); z=cos(k/2)
        t,j,s,r=basis
        f=np.array([t/2,t*yp/3+j*x/6,t*z/3+s*z/6,
                    z*(t*yp/4+j*x/12+s*yp/12+r*x/12)])
        w=6*np.array([1.,2,2,4])/81
        g=(w*np.array([1,yp,z,yp*z]))@f
        test+=pref*(f.T@(w[:,None]*f)-cos(k/2)**2/Bp*np.outer(g,g))
    print('single node',k,'reconstruct %.3g slope %.3g'%(err,abs(test-L).max()))
    assert abs(test-L).max()<1e-10
    assert eig(L[~T][:,~T]).min()>0
for k in [.2,.37,.55]:
    node(k,.1,.33,.13)
