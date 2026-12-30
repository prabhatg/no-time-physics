"""History-independent bound on the residual norm for arbitrary embedded history.
Computations use the standard library. The common Poisson kernel is projected before summation.
"""
from fringes import *
from math import factorial,log1p,ceil
F=2.207e-25*9.8
def subtract(v,q):
    c=dot(v,q)
    return [x-c*y for x,y in zip(v,q)]
def qr(v,qs):
    for _ in range(2):
        for q in qs: v=subtract(v,q)
    return [x/sqrt(dot(v,v)) for x in v]
def pm(n,l):
    # Stable log PMF via Stirling through the 1/(12n) term
    u=(l-n)/n
    return exp(n*(log1p(u)-u)-1/(12*n))/sqrt(2*pi*n)
def integrated(lams,w,qs,steps):
    sd=sqrt(min(lams))
    lo=int(min(lams)-12*sd)
    hi=ceil(max(lams)+12*sqrt(max(lams)))
    h=max(1,int(sd/steps))
    # extend interval to whole blocks. L1 error bound via second differences.
    N=ceil((hi-lo)/h)
    assert lo>100000000
    r=[0.]*len(qs)
    for j in range(N+1):
        n=lo+j*h
        f=h if 0<j<N else h/2+.5
        v=[pm(n,l)*scale for l,scale in zip(lams,w)]
        for i,q in enumerate(qs):
            v=subtract(v,q)
            r[i]+=f*sqrt(dot(v,v))
    margin=(sqrt(2)*h*h/(8*min(lams))+1e-9)*sum(w)
    return [s+margin for s in r]
def tests(data,nu,B,W,steps=32):
    t,y,s=zip(*data)
    w=[1/e if W else 1 for e in s]
    mid=(min(t)+max(t))/2; h=(max(t)-min(t))/2
    u=[(x-mid)/h for x in t]
    qs=[]
    for m in range(10):
        qs.append(qr([v**m*a for v,a in zip(u,w)],qs))
    assert max(abs(dot(p,q)) for i,p in enumerate(qs) for q in qs[:i])<1e-10
    caps=integrated([B*x for x in t],w,qs,steps)
    for m in range(2,11):
        Q=qs[:m]
        for f in cos,sin:
            Q.append(qr([a*f(2*pi*nu*h*x) for a,x in zip(w,u)],Q))
        v=[a*b for a,b in zip(y,w)]
        proj=hypot(dot(v,Q[-2]),dot(v,Q[-1]))
        for q in Q: v=subtract(v,q)
        resid=sqrt(dot(v,v))
        ch=2*(h*sqrt(B/min(t))/2)**m/sqrt(factorial(m))*sqrt(dot(w,w))
        for kind,c in [('C',ch),('I',caps[m-1])]:
            p=(1+(max(0,proj-c)/(resid+c))**2)**(-(len(y)-m-2)/2)
            yield kind,p,m,proj,resid,c
def best(results,kind):
    return min((a[1:] for a in results if a[0]==kind))
if __name__=='__main__':
    trials=14*9*2*2*2
    for name,S in scans().items():
        nu=F*(3.9e-6 if name=='Xu' else 1.9e-6)/6.62607015e-34
        for series in S:
            for B in [2.589e9,5.178e9]:
                for W in (0,1):
                    vals=list(tests(series,nu,B,W))
                    for kind in ('C','I'):
                        p,m,P,L,c=best(vals,kind)
                        print('%s %.4fs B %.3g W%d %s m%d P %.6g L %.6g eps %.6g p %.6g adjusted %.6g'%(name,min(x[0] for x in series),B,W,kind,m,P,L,c,p,min(1,trials*p)))
    for steps in [16,32,64,128]:
        for B in (2.589e9,5.178e9):
            for W in (0,1):
                seq=scans()['Xu'][2]
                p,m,P,L,c=best(tests(seq,F*3.9e-6/6.62607015e-34,B,W,steps),'I')
                print('5s steps %d B %.3g W%d m%d eps %.6g adj %.6g'%(steps,B,W,m,c,min(1,trials*p)))
