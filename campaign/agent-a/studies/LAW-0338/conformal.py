"""LAW-0338 independent conformal audit. python -B conformal.py >conformal.log"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
from itertools import permutations
from math import prod,comb,pi,factorial
from fractions import Fraction as F
from collections import defaultdict
from flint import fmpz_mat,arb,acb,ctx
import numpy as np
from numpy.polynomial import Polynomial
from scipy.stats import t
from scipy.sparse.csgraph import connected_components
ctx.prec=144
y=Polynomial([-1,2])
f=2*(1-y*y)*y;g=(1-y*y)*(5*y*y-1)
def poly(p):
    return list(map(int,p.coef))
def integral(p):
    return sum(F(v,i+1) for i,v in enumerate(poly(p)))
def ball(q):return arb(int(q.numerator))/int(q.denominator)
def fmt(x):return arb(x).str(11)
assert integral(f)==integral(g)==0
A=integral(f.deriv()*g)
E=ball(integral(f.deriv()**2)*integral(g**2)+integral(g.deriv()**2)*integral(f**2))/(48*arb.pi())
P=-ball(A*A)/(24*arb.pi())
print('marked score derivative',2*integral(f*f)*integral(g*g),'Euclidean',fmt(E),'Lorentz + and -',fmt(P),fmt(-P))
def rising(i,r):return prod(range(i,i+r))
def score(n):
    d=rising(n+1,8)
    def M(u,v,i,j):
        if i>j:return M(v,u,j,i)
        return sum(a*b*rising(i,r)*rising(j+r,s)*(d//rising(n+1,r+s))
                   for r,a in enumerate(poly(u)) for s,b in enumerate(poly(v)))
    one=Polynomial([1])
    F1,G1=([M(h,one,i,i) for i in range(1,n+1)] for h in (f,g))
    ff,fg,gf,gg=([[M(u,v,i,j) for j in range(1,n+1)] for i in range(1,n+1)]
                  for u,v in [(f,f),(f,g),(g,f),(g,g)])
    def coeff(p):
        aa=ab=ba=bb=0
        for i,x in enumerate(p):
            aa+=F1[i]*G1[x];ab+=G1[i]*F1[x]
            for j in range(i):
                z=p[j]
                ba+=ff[j][i]*gg[z][x]+gg[j][i]*ff[z][x]
                bb+=fg[j][i]*gf[z][x]+gf[j][i]*fg[z][x]
        return aa+ab,ba+bb,aa-ab,ba-bb
    return d*d,coeff

def exact(n):
    den,coeff=score(n)
    sums=defaultdict(lambda:[0]*5)
    scale=2**n
    for p in permutations(range(n)):
        H=[0]*(n-1);M=[[0]*n for _ in p];G=[[0]*n for _ in p]
        root=list(range(n))
        for i,x in enumerate(p):
            M[i][i]=-9*scale//16
            for j in range(i):
                if x<=p[j]:continue
                k=sum(p[j]<v<x for v in p[j+1:i]);H[k]+=1
                M[i][j]=M[j][i]=(1-2*k+comb(k,2))*(scale>>(k+2))
                if k==0:
                    G[i][i]+=1;G[j][j]+=1;G[i][j]=G[j][i]=-1
                    r=root[i];q=root[j]
                    root=[q if v==r else v for v in root]
        for a in set(root):G[a][a]+=1
        T=int(fmpz_mat(G).det())
        a=list(map(int,fmpz_mat(M).charpoly().coeffs()))
        signs=[u>0 for u in a if u]
        sig=2*sum(i!=j for i,j in zip(signs,signs[1:]))-n
        key=(tuple(H),abs(a[0]),T,sig)
        group=sums[key];group[0]+=den
        for j,u in enumerate(coeff(p)):group[j+1]+=u
    assert [sum(g[j] for g in sums.values()) for j in range(5)]==[den*factorial(n),0,0,0,0]
    singular=sum(m[0] for (_,D,_,_),m in sums.items() if D==0)//den
    print('n permutations groups singular',n,factorial(n),len(sums),singular)
    assert singular==0
    data=[]
    for (H,D,T,sig),v in sums.items():
        S=2*n-2*sum((1-2*j+comb(j,2))*arb(h)/2**j for j,h in enumerate(H))
        L=-(arb(D)/scale**n).log()/2
        phase=arb.pi()*sig/4
        data.append((S,(S,*map(arb,H),L,-arb(T).log()/2,phase),v))
    for beta in [0,1]:
        print('beta',beta/10)
        dct={}
        for tag in ['prior','M','tree','Fresnel']:
            z=[acb(0) for _ in range(5)]
            num=[[arb(0) for _ in range(5)] for j in range(n+3)]
            for S,V,v in data:
                w=(-beta*S/10).exp()
                W={'prior':acb(w),'M':acb(w*V[-3].exp()),'tree':acb(w*V[-2].exp()),
                   'Fresnel':acb(w)*acb(V[-3],V[-1]).exp()}[tag]
                for i,x in enumerate(v):
                    z[i]+=W*x
                    if tag=='prior':
                        for h,y in enumerate(V):num[h][i]+=w*x*y
            assert not z[0].contains(0)
            for sign,i in [(1,1),(-1,3)]:
                u=z[i]/z[0];q=z[i+1]/z[0]-u*u/2
                if tag=='prior':
                    dct[sign]=(u,q)
                    print('shape',sign,'mean observable, first, second')
                    for heading,b in zip(['S']+['H'+str(j) for j in range(n-1)]+['M','tree','phase'],num):
                        a=b[0]/z[0].real
                        r=b[i]/z[0].real-a*u.real
                        s=b[i+1]/z[0].real-r*u.real-a*z[i+1].real/z[0].real
                        print(heading,fmt(a),fmt(r),fmt(s))
                        if beta==0 and heading in ('M','tree','phase'):
                            target=sign*P if heading=='phase' else E
                            fits.append((heading,n,sign,float(r/target),float(s/target)))
                else:u-=dct[sign][0];q-=dct[sign][1]
                print('logZ',tag,sign,fmt(u.real),fmt(q.real),'imag',fmt(u.imag),fmt(q.imag))
fits=[]
for n in (4,6,8):exact(n)
for name in ['M','tree','phase']:
    u=np.array([[x,y] for tag,n,s,x,y in fits if tag==name and n>=6])
    for c in ([1,-1,u[:,1].mean()] if name=='phase' else [1,u[:,1].mean()]):
        print('score',name,'scale %.9g penaltyScore %.9g'%(c,np.sum(((u-[0,c])/.2)**2)+2*(abs(c)!=1)))

# Paired finite-displacement simulations. The first coordinates are held fixed.
def order(p):
    n=len(p)
    A=np.triu(p[:,None]<p[None,:],1)
    U=A.astype(float)
    k=(U@U).astype(int)
    mask=A&(k==0);G=mask|mask.T
    _,comp=connected_components(G,directed=False)
    B=np.diag(G.sum(0))-G.astype(float)
    roots=np.unique(comp,return_index=True)[1]
    B[roots,roots]+=1
    TT=np.linalg.slogdet(B)
    assert TT[0]==1
    W=A*np.ldexp(1.-2*k+k*(k-1)/2,-k)
    e=np.linalg.eigvalsh((W+W.T)*.25)-9/16
    return [2*n-2*W.sum(),mask.sum(),-.5*np.log(abs(e)).sum(),-.5*TT[1],pi*np.sign(e).sum()/4,*[-.25*np.log(e**2+d*d).sum() for d in [.01,.5]]],min(abs(e))
def calc(t0,sign):
    x,w=np.polynomial.legendre.leggauss(80)
    x=(x+1)/2;w=w/2
    u=x[:,None];v=x[None,:]
    hy=f(u)*g(v)+sign*g(u)*f(v)
    du=(f.deriv()(u)*g(v)+sign*g.deriv()(u)*f(v))*.5/(1+t0*hy)
    dv=(f(u)*g.deriv()(v)+sign*g(u)*f.deriv()(v))*.5/(1+t0*hy)
    return np.array([w@(du**2+dv**2)@w,w@(-2*du*dv)@w])/(24*pi)
rng=np.random.default_rng(338717)
tick=.4
for sign in [1,-1]:
    a,b=(calc(tick,sign)+calc(-tick,sign))/2
    print('finite benchmark',sign,'Euclidean %.9g Lorentzian %.9g'%(a,b))
def show(row):
    return ' '.join('%.6g'%x for x in row)
batch=[]
for n in [50,80,160]:
    u=np.sort(rng.random((12,40,n)),axis=2)
    v=rng.random((12,40,n))
    F0=f.integ();G0=g.integ()
    x=f(u);y=g(u)
    print('sim',n,'paired independent batches 12 x 40. S links M tree phase damp01 damp50 marked')
    C=[order(z) for z in v.reshape(-1,n)]
    refs=np.array([a for a,mn in C]).reshape(12,40,7)
    print('baseline minAbsEigen %.6g'%min(b for a,b in C))
    for sign in [1,-1]:
        ref=np.concatenate([refs,(x*g(v)+sign*y*f(v)).mean(axis=-1)[:,:,None]],axis=-1)
        values=[]
        mineig=1
        for t0 in [tick,-tick]:
            lo=np.zeros_like(v);hi=np.ones_like(v)
            for j in range(50):
                q=(lo+hi)/2
                H=q+t0*(x*G0(q)+sign*y*F0(q))
                lo=np.where(H<v,q,lo);hi=np.where(H>=v,q,hi)
            assert np.max(abs(H-v))<1e-11
            assert np.min(np.diff(np.sort(q,axis=2),axis=2))>1e-12
            vv=[]
            for z in q.reshape(-1,n):
                V,mine=order(z);mineig=min(mine,mineig)
                vv.append(V)
            v1=np.array(vv).reshape(12,40,7)
            values.append(np.concatenate([v1,(x*g(q)+sign*y*f(q)).mean(axis=-1)[:,:,None]],axis=-1))
        d1=((values[0]-values[1])/(2*tick)).mean(axis=1)
        d2=(((values[0]+values[1])/2-ref)/tick**2).mean(axis=1)
        print('shape',sign,'minAbsEigen %.6g'%mineig)
        for j,d in enumerate([d1,d2]):
            for r,row in enumerate(d):batch.append([n,sign,j+1,r,*row])
            print('order',j+1,'mean',show(d.mean(axis=0)),'95half',show(d.std(axis=0,ddof=1)*t.ppf(.975,11)/np.sqrt(12)))
np.savetxt('conformal.dat',np.array(batch),fmt='%.9g')
