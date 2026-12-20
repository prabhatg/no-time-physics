"""Whole orders, stable log determinants and a finite local area."""
import numpy as np
from scipy.linalg import eigvalsh
from scipy.integrate import dblquad
from math import ceil,log,exp,log1p
def f(k,e):
    a=e/(1-e)
    return (1-e)**k*(1-2*k*a+k*(k-1)*a*a/2)
def links(p,e):
    E=np.tril(p[:,None]>p[None,:],-1).astype(float)
    return E*f(E@E,e)*e
def logz(C):
    B=C.T@C
    T=np.trace(B)
    A=(C+C.T)
    R=np.eye(len(C))+(B-A)/2
    J=A/4
    l=np.linalg.slogdet(R)[1]
    assert 2*l>=log1p(T/4)-1.e-8 and l<=T/2+1.e-8
    return -.5*(l+np.log(1+1j*eigvalsh(J,R,check_finite=False)).sum()),T,l
def formatrow(row):
    return ' '.join('%.9g'%x for x in row)
def score(out,name,data):
    z=np.exp([x[0] for x in data]);v=np.abs(z)
    rows=np.array([(x.real,x.imag,t,l,a.real,a.imag,b,(1-a.real)/2) for (x,t,l),a,b in zip(data,z,v)])
    for j,row in enumerate(rows):print(name,j,formatrow(row),file=out)
    print(name,'T re im vis dark SE_real SE_imag',formatrow([rows[:,2].mean(),z.real.mean(),z.imag.mean(),v.mean(),(1-z.real.mean())/2,z.real.std(ddof=1)/np.sqrt(len(z)),z.imag.std(ddof=1)/np.sqrt(len(z))]))
    return z.mean()
def full(out):
    rng=np.random.default_rng(33909)
    for n in [32,64,128,256,512]:
        P=[rng.permutation(n) for i in range(20)]
        for key,e in [('run',n**(-.75)),('critical',1/n),('fixed',.5)]:
            if key=='fixed' and n>128:continue
            mu=1/16 if key=='fixed' else 1/(2*n*e)
            score(out,key+' '+str(n),[logz(links(p,e)/(.5+mu)) for p in P])
    for k in [8,16,24,32,40]:
        n=2**(4*k);r=2**k;e=2**(-3*k)
        # lower bound on probability that a strip is good
        prob=1-2*exp(-1/(512*e))-exp(-1/(48*e))
        c=-np.expm1(-log1p(1/262144)/4)
        print('2^',4*k,'upper log mean visibility %.9g'%(-16*r*prob*c),'upper fan V %.9g'%(2*n*e*e))
def patch(out):
    rng=np.random.default_rng(33918)
    for a in [.25,1.,4.]:
        trace=dblquad(lambda t,s:(1-t)*(1-s)*(2*a*(1-2*a*t*s+.5*(a*t*s)**2)*exp(-a*t*s))**2,0,1,lambda s:0,lambda s:1,epsabs=1e-11)[0]
        old=0
        for m in [6,10,14,18,22,26]:
            i,j=np.indices((m,m)).reshape(2,-1)
            u=(i[:,None]-i[None,:])/m;v=(j[:,None]-j[None,:])/m
            x=a*u*v
            C=np.where((u>0)&(v>0),2*a*(1-2*x+x*x/2)*np.exp(-x)/m**2,0)
            l,t,h=logz(C);z=np.exp(l);change=abs(z-old);old=z
            print('mesh',a,m,formatrow([trace,t,z.real,z.imag,abs(z),change]))
        assert change<.04
        for n in [32,128,512]:
            P=[rng.permutation(n) for i in range(20)]
            e=a/n;U=[links(p,e) for p in P]
            for key,mu in [('zero',0),('mass',.5*e**(1/3))]:
                y=score(out,key+' '+str(a)+' '+str(n),[logz(x/(.5+mu)) for x in U])
                gap=abs(y-z)
                if key=='mass' and n==32:start=gap
                if n==512:print(key,a,'gap',formatrow([gap]),'passes',gap<.06 if key=='zero' else gap<start)
        # Same counts and ranks in null rectangles related by a unit-Jacobian rescaling
        u,v=rng.random((2,128));rank=lambda x,y: y[np.argsort(x)].argsort().argsort()
        assert np.array_equal(rank(u,v),rank(u*8,v/8))
if __name__=='__main__':
    with open('scaling.dat','w') as out:full(out);patch(out)
