"""Enclose the finite partition tilts independently of floating eigensolvers."""
from certify import bits,logz,arb,arb_mat,ctx,product
from itertools import permutations
from collections import Counter
from math import factorial
ctx.prec=144
def weight(n):
    h=Counter()
    for p in permutations(range(n)):
        s=n
        for i,j in product(range(n),repeat=2):
            if i<j and p[i]<p[j]:
                k=sum(p[i]<x<p[j] for x in p[i+1:j])
                if k<3:s+=(-2,4,-2)[k]
        h[s]+=1
    return sum(c*(arb(-s)/20).exp() for s,c in h.items())*5**n/factorial(n)**2
def color(w,k,t):
    x=k*(sum(w)+t*w[1])
    y=w[0].sqrt()+w[2].sqrt()
    return 2*(-x-y).exp()*((x-y)**2+arb(1)/25).sqrt().cosh()
def moving(w,m,s):
    a=[x.sqrt() for x in w]
    r=[a[0],(a[0]+a[1])/2,(a[1]+a[2])/2,a[2]]
    v=[r[0]/2,r[1],r[2],r[3]/2]
    B=arb_mat(24,24)
    for j,(p,h) in enumerate(product([0,2],[1,3])):
        for i,b in enumerate(bits):
            t=j*6+i
            E=m*(r[p]+r[h])
            for l,u,d in [(0,2,2),(1,3,1)]:
                c=(r[l]+r[u])/(4*m*sum(a[l:u])**2)
                E+=c
                B[t,6*(j^d)+i]=2*c
            L=0
            for k,x in enumerate(b):
                E+=r[k]*(-1)**k*(x-k%2)
                L+=x-k%2+s*((p==k)-(h==k))
                if k==3:break
                E+=w[k]*(L-arb((-1)**k)/4)**2/2
                if x!=b[k+1]:
                    z=bits.index(b[:k]+(b[k+1],x)+b[k+2:])
                    B[t,6*j+z]=a[k]/(v[k]*v[k+1]).sqrt()
            assert L==0
            B[t,t]=-2*E
    C=B.exp()
    return sum(C[i,i] for i in range(24))
ns=range(3,8)
pri={n:weight(n) for n in ns}
g=list(product(ns,repeat=3))
old=[];new=[]
for a,b,c in g:
    w=[arb(v)/5 for v in (a,b,c)]
    u=logz((a,b,c),0,0).exp()
    j,k=arb(3)/8,arb(1)
    f=color(w,j,0);h=color(w,k,0)
    p=pri[a]*pri[b]*pri[c]*(u*f*h)**2
    old.append(p)
    new.append([p*color(w,j,1)/f,p*color(w,k,1)/h]+
        [p*moving(w,m,s)/(4*u) for m,s in product([1,2,4],[-1,1])])
def mean(p,I):
    return sum(g[i][1]*p[i] for i in I)/sum(p[i] for i in I)
for t,q in enumerate(zip(*new)):
    I=range(len(g))
    y=mean(q,I)-mean(old,I)
    sign=1 if t==1 else -1
    assert sign*y>0 and y.rad()<arb('1e-25')
    if t<2:
        assert all(a>b for a,b in zip(old,q))
        for a,c in product(ns,repeat=2):
            J=[i for i in I if (g[i][0],g[i][2])==(a,c)]
            assert sign*(mean(q,J)-mean(old,J))>0
    ratio=[sum(q[i] for i in I if g[i][1]==b)/sum(old[i] for i in I if g[i][1]==b) for b in ns]
    monotone=all(sign*(b-a)>0 for a,b in zip(ratio,ratio[1:]))
    if t>=2: assert monotone
    print('scenario',t,'shift',y.str(12),'monotone',monotone)
