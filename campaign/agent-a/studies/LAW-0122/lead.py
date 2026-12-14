"""Finite hard-core motion, independent free-orbital counts and a source test."""
from itertools import combinations, product
import numpy as np
from scipy.linalg import eigh, expm
from math import pi,cos,sin,sqrt,log
import csv
def check(a,b=0.,tol=1e-9):
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    if not e<tol: raise AssertionError((e,a,b))
    return e
def write(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)
def graph(n,pad=0):
    cut=n+pad
    configs=list(combinations(range(n+cut),n));ix={x:i for i,x in enumerate(configs)}
    k=np.array([sum(i>=cut for i in x) for x in configs])
    H=np.zeros((len(k),len(k)))
    for i,x in enumerate(configs):
        for a in x:
            if a+1<cut+n and a+1 not in x:
                y=tuple(b+(b==a) for b in x)
                j=ix[y]
                H[i,j]=H[j,i]=-1.
    return H,k,configs
def orbital(n,t):
    h=-np.diag(np.ones(2*n-1),1);h+=h.T.copy()
    a=expm(-1j*t*h)[:,:n]
    r=a[n:]
    law=np.array([1.])
    for p in np.linalg.eigvalsh(r.conj().T@r):law=np.convolve(law,[1-p,p])
    C=a@a.conj().T
    return law,2*C[n,n-1].imag
def sweep():
    rows=[]
    for n in [2,3,4,5]:
        H,k,X=graph(n)
        e,V=eigh(H)
        check((e*e)@(V[0]**2),1)
        check(e@(V[0]**2))
        near=np.array([sum(n-2<=i<n+2 for i in x)>=2 for x in X])
        both=np.array([n in x and n-1 in x for x in X])
        J=1j*(H*k-k[:,None]*H)
        check(np.linalg.norm(J,ord=2),1)
        z=[]
        for t in [0,.5,1,2,3,4,6,8,12,16]:
            psi=V@(np.exp(-1j*t*e)*V[0])
            p=abs(psi)**2
            pk=np.bincount(k,weights=p,minlength=n+1)
            expected,current=orbital(n,t)
            flux=np.vdot(psi,J@psi).real
            err=max(check(pk,expected),check(flux,current),check(p.sum(),1),
                check(np.vdot(psi,H@psi)),check(p@k+p@(n-k),n))
            assert abs(flux)<1+1e-9 and pk[-1]<=t/n+1e-9
            z.append(flux)
            rows.append(dict(n=n,t=t,meanStored=p@k,carrierEnergy=p@(n-k),current=flux,
                twoNear=p@near,bothCentral=p@both,blank=pk[0],full=pk[-1],
                distribution=' '.join(map(str,pk)),error=err,bandwidth=e[-1]-e[0]))
        print('N currents',n,min(z),max(z))
    assert min(x['current'] for x in rows)<-.01
    print('max check error',max(x['error'] for x in rows))
    write('closed',rows)
def precise(n,t,digits):
    import mpmath as m
    with m.workdps(digits):
        H=m.matrix(2*n+1)
        for j in range(2*n): H[j,j+1]=H[j+1,j]= -1
        U=m.expm(-1j*t*H)
        def amp(first):
            cols=[first,*range(2,n+1)]
            return m.det(m.matrix([[U[r,c] for c in cols] for r in range(n+1,2*n+1)]))
        A,B=amp(0),amp(1)
        f,g=(abs(A+s*1j*B)**2/2 for s in (1,-1))
        return [float(x) for x in (f,g,(f-g)/(f+g))]
def source():
    rows=[]
    for n,times in [(3,[3,4]),(4,[1,2,3,4,5,6,8])]:
        H,k,X=graph(n,1)
        x=X.index((0,*range(2,n+1)));y=X.index(tuple(range(1,n+1)))
        q=np.eye(len(k))
        a=(q[:,x]+1j*q[:,y])/sqrt(2);b=a.conj()
        e,V=eigh(H)
        check(abs(V.T@a)**2,abs(V.T@b)**2)
        check((np.outer(a,b)+np.outer(b,a))/2,
              (np.outer(q[:,x],q[:,x])+np.outer(q[:,y],q[:,y]))/2)
        for t in times:
            def hit(v):return abs((V[-1]*np.exp(-1j*t*e))@(V.T@v))**2
            f,g=hit(a),hit(b)
            f0,g0=f,g
            f,g,w=precise(n,t,60)
            check([f,g,w],precise(n,t,40),1e-15)
            err=check([f,g],[f0,g0])
            relativeShift=abs(w-(f0-g0)/(f0+g0))
            rows.append(dict(n=n,t=t,Pplus=f,Pminus=g,combined=(f+g)/2,posterior=w,absoluteHitError=err,doublePosteriorShift=relativeShift,
                accuracy=(1+cos(pi/5)*w)/2,opposite=(1-cos(pi/5)*w)/2))
    assert max(abs(x['posterior']) for x in rows if x['n']==4)>.01
    write('source',rows)
if __name__=='__main__':sweep();source()
