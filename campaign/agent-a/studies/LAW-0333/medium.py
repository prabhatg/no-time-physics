"""Normalized retarded tip amplitude. Exact continuum polynomial and finite-order checks."""
from fractions import Fraction as F
from collections import defaultdict
import math
import numpy as np
from scipy.special import j0
from scipy.linalg import solve_triangular
from sample import pair
def mul(a,b):
    c=defaultdict(F)
    for (i,j),v in a.items():
        for (h,k),z in b.items():
            c[i+h,j+k]+=v*z
    return {k:v for k,v in c.items() if v}
def primitive(a):return {(i+1,j+1):v/((i+1)*(j+1)) for (i,j),v in a.items()}
def coefficients(case):
    # unit square vertices with t=U+V-1, x=U-V
    s={(1,0):F(1),(0,1):F(1),(0,0):F(-1)} if case=='t' else {(1,0):F(1),(0,1):F(-1)}
    o={(0,0):F(1)}
    om=defaultdict(F,o)
    if case!='flat':
        for k,v in mul(s,s).items():om[k]+=F(3,5)*v
    w=mul(om,om);E=sum(primitive(w).values())
    p={k:v/E for k,v in w.items()}
    a=o;c=[F(1)]
    for i in range(1,9):
        a=primitive(mul(a,p));c.append(sum(a.values()))
        assert 0<i*c[-1]<=c[-2]
    print(case,'mean',E,'coefficients',*c)
    return E,c
def bound(c,m):
    def part(k):return sum(v*(-m)**i for i,v in enumerate(c[:k+1]))
    return part(7),part(8)
def response(A,p,m):
    K=A.T*p
    y=solve_triangular(np.eye(len(p))+m*K,np.ones(len(p)),lower=True,unit_diagonal=True)
    assert np.linalg.norm(y+m*K@y-1,np.inf)<1.e-12
    return 1-m*p@y
def run():
    (E,t),(D,x),(_,flat)=map(coefficients,('t','x','flat'))
    assert E==D and t[2]>x[2] and t[2]+x[2]==F(1,2)
    assert t[3]>x[3] and t[2]-x[2]-2*(t[3]-x[3])-4*x[4]>F(1,40)
    assert all(v==F(1,math.factorial(i)**2) for i,v in enumerate(flat))
    print('C2 split',t[2]-x[2],float(t[2]-x[2]))
    for m in (F(1,4),F(1),F(2)):
        a,b=bound(t,m);c,d=bound(x,m)
        assert a>d
        print('exact split bracket',m,a-d,b-c,float(a-d),float(b-c))
        print('heat',float(m),*[math.exp(-float(m)*C/4) for C in (1,4/3,3)])
    rows=[]
    for n in (512,1024):
        for j in range(8):
            P=np.random.default_rng(333000+100*j+n).uniform(-1,1,(n,2))
            P=P[P[:,0].argsort()]
            A=pair(P)
            t,x=P.mean(1),(P[:,0]-P[:,1])/2
            wt,wx=(1+.6*t*t)**2,(1+.6*x*x)**2
            rho=n/2/np.array([wt,wx]); ref=n/2
            for w,density in zip([wt,wx],rho):
                tracked=(density/ref)/density
                assert np.max(abs(tracked*ref-1))<1e-12
                assert np.allclose((1/density)*ref,w,rtol=1e-13,atol=1e-14)
            for mode,w in enumerate([np.ones(n),wt,wx,(rho[0]/ref)/rho[0]*ref,(rho[1]/ref)/rho[1]*ref]):
                p=w/w.sum()
                rows.append([n,j,mode,w.mean(),p@(A@p),*[response(A,p,m) for m in (.25,1,2)]])
    np.savetxt('mass.dat',rows,fmt='%.14g')
    for n in (512,1024):
        f,a,b,c,d=[np.array([row[3:] for row in rows if row[0]==n and row[2]==i]) for i in range(5)]
        assert np.max(abs(c-d))+np.max(abs(f-c))<1.e-12
        print(n,'flat',f.mean(0),'J0',j0(2*np.sqrt([.25,1,2])))
        print(n,'temporal',a.mean(0),'spatial',b.mean(0))
        gap=a-b;mean=gap.mean(0);se=gap.std(0,ddof=1)/np.sqrt(8)
        print(n,'gap',mean,'SE',se,'primary',mean[3]>2*se[3] and abs(f.mean(0)[3]-j0(2))<.04)
if __name__=='__main__':run()
