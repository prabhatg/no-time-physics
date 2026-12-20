"""Channel audit. Run python -B conformal.py >conformal.log; writes conformal.dat."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from itertools import permutations
from math import comb,prod,factorial
from fractions import Fraction as F
from flint import acb,arb,ctx,acb_mat
import numpy as np
from numpy.polynomial import Polynomial
from scipy.linalg import eigvalsh
from scipy.stats import t
ctx.prec=160

def fmt(x):
    return arb(x).str(10)
# Source functions and integer rank moments adapted from LAW-0338/conformal.py.
y=Polynomial([-1,2])
f=2*(1-y*y)*y;g=(1-y*y)*(5*y*y-1)
def integral(p):
    return sum(F(int(v),i+1) for i,v in enumerate(p.coef))
def ball(x):
    return arb(x.numerator)/x.denominator
assert integral(f)==integral(g)==integral(f*g)==0
E=ball(integral(f.deriv()**2)*integral(g*g)+integral(g.deriv()**2)*integral(f*f))/(48*arb.pi())
J=-ball(integral(f.deriv()*g)**2)/(24*arb.pi())
control=2*integral(f*f)*integral(g*g)
print('target E J+ J- marked',fmt(E),fmt(J),fmt(-J),control)
def rising(i,k):return prod(range(i,i+k))
def score(n):
    den=rising(n+1,8)
    def M(h,v,i,j):
        if i>j:return M(v,h,j,i)
        return sum(int(a)*int(b)*rising(i,r)*rising(j+r,s)*(den//rising(n+1,r+s))
                   for r,a in enumerate(h.coef) for s,b in enumerate(v.coef))
    one=Polynomial([1])
    F1,G1=([M(h,one,i,i) for i in range(1,n+1)] for h in (f,g))
    ff,fg,gf,gg=([[M(u,v,i,j) for j in range(1,n+1)] for i in range(1,n+1)]
                  for u,v in [(f,f),(f,g),(g,f),(g,g)])
    def coeff(p):
        a=b=c=d=0
        for i,x in enumerate(p):
            a+=F1[i]*G1[x];b+=G1[i]*F1[x]
            for j in range(i):
                z=p[j]
                c+=ff[j][i]*gg[z][x]+gg[j][i]*ff[z][x]
                d+=fg[j][i]*gf[z][x]+gf[j][i]*fg[z][x]
        return [den*den,a+b,c+d,a-b,c-d]
    return coeff,den*den

def channel(p):
    n=len(p)
    scale=9*2**n
    D=np.eye(n,dtype=np.int64)*scale
    A=2*n*2**n
    for i,x in enumerate(p):
        for j in range(i):
            if p[j]>=x:continue
            k=sum(p[j]<v<x for v in p[j+1:i])
            w=(1-2*k+comb(k,2))<<(n-k)
            A-=2*w; D[i,j]=-8*w
    # Products fit int64 for the fixed n<=8. All normalization below uses ball arithmetic.
    assert n<=8 and np.max(np.abs(D))<=scale
    R=D.T@D+scale*scale*np.eye(n,dtype=np.int64)
    I=2*scale*np.eye(n,dtype=np.int64)-D-D.T
    B=[[acb(arb(int(R[i,j]))/(2*scale**2),arb(int(I[i,j]))/(4*scale)) for j in range(n)] for i in range(n)]
    det=acb_mat(B).det()
    # Gaussian pivot continuation avoids taking a square root of an unwrapped determinant.
    z=acb(1)
    for i in range(n):
        pivot=B[i][i]
        assert pivot.real>0
        z/=pivot.sqrt()
        for j in range(i+1,n):
            w=B[j][i]/pivot
            for k in range(i+1,j+1):B[j][k]-=w*B[k][i]
    assert (det*z*z).contains(1)
    assert abs(z)<1 or (z.contains(1) and not I.any())
    return arb(A)/2**n,z

def flchannel(p):
    n=len(p)
    A=np.tril(np.greater.outer(p,p),-1).astype(float)
    k=(A@A).astype(int)
    C=A*np.ldexp((1.-2*k+k*(k-1)/2)*8/9,-k)
    D=np.eye(n)-C
    R=(D.T@D+np.eye(n))/2
    I=(C+C.T)/4
    e=eigvalsh(I,R,check_finite=False)
    return np.exp(-.5*np.log1p(1j*e).sum()-np.log(np.diag(np.linalg.cholesky(R))).sum())

def exact(n):
    names=['bare','inclusive','project','reject','bright','dark','z']
    out={b:{m:[acb(0) for _ in range(5)] for m in names} for b in (0,1)}
    gen,den=score(n)
    tally=[0]*5;zero=0;checked=0
    for idx,p in enumerate(permutations(range(n))):
        c=gen(p);A,z=channel(p)
        if n<=6 or idx%127==0:
            assert abs(flchannel(p)-complex(z))<1e-11
            checked+=1
        if z.contains(1):zero+=1
        for j,x in enumerate(c):tally[j]+=x
        pr=z.real**2+z.imag**2
        br=(1+z.real)/2
        for b in out:
            mass=(-A*b/10).exp()
            for name,val in zip(names,(1,pr+(1-pr),pr,1-pr,br,1-br,z)):
                u=val*mass
                dst=out[b][name]
                for j,x in enumerate(c):dst[j]+=u*x
    assert zero==1 and tally==[factorial(n)*den,0,0,0,0]
    print('permutations n count floatCrossChecks',n,factorial(n),checked)
    for b,records in out.items():
        for j,v in enumerate(records['bare']):
            for x,y in [('project','reject'),('bright','dark')]:
                assert (records[x][j]+records[y][j]).overlaps(v)
            assert records['inclusive'][j].overlaps(v)
        print('beta',b/10,'channel, baseline real imaginary, linear + and -, quadratic + and -, pass + and -')
        for name,row in records.items():
            base=records['bare']
            value=row[0]/(den*factorial(n) if name=='bare' else base[0])
            assert row[0].real>0
            a=[];q=[];gate=[]
            for sign,j in ((1,1),(-1,3)):
                x=row[j]/row[0]
                u=row[j+1]/row[0]-x*x/2
                if name!='bare':
                    y=base[j]/base[0]
                    x-=y;u-=base[j+1]/base[0]-y*y/2
                assert x.contains(0) and abs(x)<arb('1e-24')
                if name=='inclusive':assert u.contains(0) and abs(u)<arb('1e-24')
                if name=='project':assert not u.contains(0)
                target=sign*J if name=='z' else E
                a.append(x.imag if name=='z' else x.real)
                q.append(u.imag if name=='z' else u.real)
                tol=abs(target)/5
                gate.append(abs(q[-1]-target)<tol and abs(a[-1])<tol)
                assert gate[-1] or abs(q[-1]-target)>tol
                if n>=6 and name!='bare':
                    tests.setdefault(name,[]).append(gate[-1])
            print(name,*map(fmt,[value.real,value.imag,*a,*q]),*gate)
tests={}
for n in (4,6,8):exact(n)
for k,v in tests.items():
    print('joint',k,sum(v),len(v),all(v))

def volume():
    data={n:[channel(p) for p in permutations(range(n))] for n in [5,6]}
    for copies in (0,2):
        for tag in ('inclusive','project','reject','bright','dark'):
            if copies==0 and tag in ('reject','dark'):
                print('volume',copies,tag,'impossible')
                continue
            def get(A,z):
                z=z**copies if copies else acb(1)
                w=(-3*A/25).exp()
                a=z.real*z.real+z.imag*z.imag
                return w*dict(inclusive=1,project=a,reject=1-a,bright=(1+z.real)/2,dark=(1-z.real)/2)[tag]
            U,V=([get(*r) for r in data[n]] for n in [5,6])
            ref=sum(V)*120/(sum(U)*720)
            print('volume',copies,tag,'odds 0 and 1',fmt(ref),fmt(ref/arb(1).exp()))
            for lam in (0,1):
                a,b=(np.array(list(map(float,p)))*np.exp(-lam*n) for p,n in [(U,5),(V,6)])
                assert np.min(a)>-1e-15 and np.min(b)>-1e-15
                a=np.maximum(a,0);b=np.maximum(b,0)
                def acc(x,y):
                    valid=x>0
                    return x[valid]@np.minimum(1,y[None,:]/x[valid,None]).mean(1)/x.sum()
                fwd=acc(a,b);rev=acc(b,a)
                assert abs(fwd/rev/(b.mean()/a.mean())-1)<1e-11
                print('transition',lam,'5to6 %.9g 6to5 %.9g balanced'%(fwd,rev))
volume()

# Source coupling by paired inverse CDF as in LAW-0338.
rng=np.random.default_rng(339718)
def ci(v):
    return ' '.join('%.7g'%w for w in np.ravel(v))
def large(n,batches):
    tick=.4
    u=np.sort(rng.random((12,40,n)),axis=2)
    v=rng.random((12,40,n))
    F0=f.integ();G0=g.integ()
    x=f(u);y=g(u)
    def evals(q):
        z=np.array([flchannel(p) for p in q.reshape(-1,n)]).reshape(12,40)
        a=abs(z)**2
        return np.stack([a,z.real,z.imag],axis=-1)
    base=evals(v)
    for sign in [1,-1]:
        values=[]
        for t0 in [0,tick,-tick]:
            if t0:
                lo=np.zeros_like(v);hi=np.ones_like(v)
                for j in range(50):
                    q=(lo+hi)/2
                    H=q+t0*(x*G0(q)+sign*y*F0(q))
                    lo=np.where(H<v,q,lo);hi=np.where(H>=v,q,hi)
                assert np.max(abs(H-v))<1e-11
                assert np.min(np.diff(np.sort(q,axis=2),axis=2))>1e-12
                vv=evals(q)
            else:vv=base;q=v
            sample=np.concatenate([vv,(x*g(q)+sign*y*f(q)).mean(axis=-1)[:,:,None]],axis=-1)
            # Effective count for positive project weight and |z|, plus phase cancellation.
            a=sample[:,:,0];z=sample[:,:,1]+1j*sample[:,:,2]
            ess=lambda w:w.sum()**2/(w*w).sum()
            print('sample n sign t',n,sign,t0,'mean project Re Im marked',ci(sample.mean((0,1))),
                  'ESSproj %.6g ESSmod %.6g phasor %.6g'%(ess(a),ess(abs(z)),abs(z.sum())/abs(z).sum()))
            for j,r in enumerate(sample):
                batches.append([n,sign,t0,j,*r.mean(0),np.sum(r[:,0]**2),np.sum(abs(z[j]))])
            values.append(sample.mean(1))
        d1=(values[1]-values[2])/(2*tick)
        d2=((values[1]+values[2])/2-values[0])/tick**2
        for name,d in [('odd',d1),('even',d2)]:
            # retain complement changes by algebra to avoid losing small differences to rounding
            out=np.column_stack((d[:,0],-d[:,0],d[:,1]/2,-d[:,1]/2,d[:,2],d[:,3]))
            print(name,'project reject bright dark Im marked',ci(out.mean(0)),'95half',
                  ci(out.std(0,ddof=1)*t.ppf(.975,11)/np.sqrt(12)))
batches=[]
for n in (50,80,160):large(n,batches)
np.savetxt('conformal.dat',np.array(batches),fmt='%.10g')
# Post-score bound. k counts ascents along disjoint consecutive index pairs.
from flint import fmpz_mat
for n in (4,5,6,8):
    h=[0]*(1+n//2);scale=9*2**n
    for p in permutations(range(n)):
        k=sum(p[i]<p[i+1] for i in range(0,n-1,2))
        h[k]+=1
        D=fmpz_mat(n,n)
        for i in range(n):
            D[i,i]=scale
            for j in range(i):
                if p[j]<p[i]:
                    q=sum(p[j]<x<p[i] for x in p[j+1:i])
                    D[i,j]=-8*(1-2*q+comb(q,2))*2**(n-q)
        H=D.transpose()*D
        for j in range(n):H[j,j]+=scale**2
        assert H.det()*81**k>=(2*scale**2)**n*97**k
    assert all(c*2**(n//2)==factorial(n)*comb(n//2,k) for k,c in enumerate(h))
    print('bound checked n counts',n,h)
for n in (50,80,160,512,1024):
    upper=(arb(89)/97)**(n//2)
    proj2=(ball(control)*arb(comb(n,2)).sqrt())*upper.sqrt()
    print('uniform n meanProjectUpper absBrightLogQuadraticUpper',n,fmt(upper),fmt(proj2/(1-upper.sqrt())))
