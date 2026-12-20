"""Bare growth and matched controls. All seeds retained, including losses."""
from math import sqrt,pi,exp,log,lgamma,comb,factorial
from random import Random
from statistics import mean,stdev
from functools import lru_cache
from bisect import bisect_left
import csv

def bits(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x-=b

@lru_cache(None)
def cdf(i,f,p):
    # iid ancestors conditional on subset size; t_j = (p/(1-p))^j
    # or t_j=p^j/j!. Originary excludes empty proposed subset.
    w=1.; a=[float(f!='O')]
    for j in range(1,i+1):
        w*= (i+1-j)/j*(p/j if f=='G' else p/(1-p))
        a.append(a[-1]+w)
    return [x/a[-1] for x in a]

def grow(N,f,p,g):
    P=[0]
    for i in range(1,N):
        k=bisect_left(cdf(i,f,p),g.random())
        m=0
        for j in g.sample(range(i),k):
            m |= P[j]|1<<j
        P.append(m)
    return P

def flat(n,g):
    pts=[]
    while len(pts)<n:
        t=g.random()
        if g.random() < (2*min(t,1-t))**3:
            x,y,z=[g.gauss(0,1) for _ in range(3)]
            r=min(t,1-t)*g.random()**(1/3)/sqrt(x*x+y*y+z*z)
            pts.append((t,x*r,y*r,z*r))
    pts.sort()
    P=[0]
    for i,(t,x,y,z) in enumerate(pts):
        P.append(1+sum(1<<(j+1) for j,(u,a,b,c) in enumerate(pts[:i])
                       if (t-u)**2>(x-a)**2+(y-b)**2+(z-c)**2))
    return P+[(1<<(n+1))-1]

def mm(r):
    a,b=1.,64.
    for _ in range(52):
        d=(a+b)/2
        if .5*exp(lgamma(d+1)+lgamma(d/2)-lgamma(1.5*d))>r:a=d
        else:b=d
    return b

k=2*pi*sqrt(6)
ref=1-sum((-1)**j*12/((j+1)*(j+2)**2*(j+3)*factorial(j)*factorial(j+1)) for j in range(18))/6
def h(n,x):
    u=v=1.
    for j in range(1,n+1):
        u*=(-x)*(n-j+1)/(j*(j+1))
        v+=u
    return v

def measure(P):
    I=sum(1<<i for i in bits(P[-1]) if P[i]&1)
    n=I.bit_count()
    if n<32:return n,None
    J=list(bits(I))
    # Transitive reduction on interval, excluding tips from abundance.
    F=[0]*len(P)
    height=[0]*len(P)
    for i in J:
        for j in bits(P[i]&I):F[j]|=1<<i
    bins=[0]*4
    links={}
    out=[0]*len(P)
    for i in J+[len(P)-1]:
        links[i]=[]
        height[i]=1+max((height[j] for j in bits(P[i]&I)),default=0)
        for j in bits(P[i]&I):
            d=(F[j]&P[i]).bit_count() if i!=len(P)-1 else F[j].bit_count()
            if i!=len(P)-1: bins[min(d,2) if d<5 else 3]+=1
            if not d:
                links[i].append(j)
                out[j]+=1
    top=links[len(P)-1]
    L=len(top)
    M=sum(not links[j] for j in J)
    T=(24*n/pi)**.25
    m2=4/T**2
    routes=[(z,y) for y in top for z in links[y]]
    tail=sum(h(out[z],2*m2/k) for z,y in routes)
    # each length-two transported path has equal entering/leaving weight
    div=[0]*len(P)
    for z,y in routes:
        assert P[y]>>z&1 and P[-1]>>y&1 and out[z]>=1
        for u,v in [(z,y),(y,len(P)-1)]:
            if u==y:div[u]-=1
            if v==y:div[v]+=1
    assert not any(div)
    # Exploratory independent spatial test, not used for primary classification
    slack=sqrt(log(2*n/.01)/(2*(n-1)))
    def tri(j,e):
        return sum(max(0,q/(n-1)-e)**.25 for q in [(P[j]&I).bit_count(),F[j].bit_count()])
    mx=max(tri(j,0) for j in J)
    safe=max(tri(j,slack) for j in J)
    R=sum(bins)
    base=L/k*8/T**2
    return n,[mm(R/comb(n,2)),height[-1],L,M,len(routes),sqrt(base),sqrt(8*M)/T/sqrt(k),base,
              (L/k-m2*tail/k**2)*8/T**2/ref,sqrt(k*base),*[x/R if R else 0 for x in bins],mx,safe]

def rms(v):return sqrt(mean((x-1)**2 for x in v))
def interval(v):
    v=sorted(v)
    return '/'.join('%.3f'%x for x in (v[int(.1*(len(v)-1))],mean(v),v[int(.9*(len(v)-1))]))
def sd(v):return stdev(v) if len(v)>1 else float('nan')
with open('orders.csv','w',newline='') as file:
    wr=csv.writer(file,lineterminator='\n')
    wr.writerow('law p N trial seed mode n d height Lin Lout routes Tin Tout X0 X2 Tin1 b0 b1 b24 b5 triangle safe'.split())
    print("X2 reference %.11f"%ref)
    print("family p N used d10/mean/90 height10/mean/90 absD TV echoRMS frontRMS mass0mean sd mass2mean sd flat0 flat2 echo1RMS")
    for f,grid in [('P',[.015,.04,.10]),('O',[.015,.04,.10]),('G',[.25,1.])]:
        for p in grid:
            for N in [256,512]:
                U=[];V=[];dif=[]
                for i in range(48):
                    seed=347000000+ord(f)*100000+round(1000*p)*64+i+N*10000000
                    P=grow(N,f,p,Random(seed))
                    # future addition leaves all previous past masks unchanged
                    if i==0:assert grow(N+8,f,p,Random(seed))[:N]==P
                    n,u=measure(P)
                    def row(mode,data):
                        wr.writerow([f,p,N,i,seed,mode,n]+([round(x,10) for x in data] if data else ['']*16))
                    row('order',u)
                    if u is None:continue
                    _,v=measure(flat(n,Random(seed+10**11)))
                    row('flat',v)
                    U.append(u);V.append(v)
                    dif.append(sum(abs(x-y) for x,y in zip(u[10:14],v[10:14]))/2)
                print(f,p,N,len(U),end=' ')
                if U:
                    u=list(zip(*U));v=list(zip(*V))
                    print(interval(u[0]),interval(u[1]),*('%.4f'%x for x in [
                        mean(abs(x-4) for x in u[0]),mean(dif),rms(u[5]),rms(u[6]),
                        mean(u[7]),sd(u[7]),mean(u[8]),sd(u[8]),mean(v[7]),mean(v[8]),rms(u[9])]))
                else:print("no usable interval")
# Three-layer rival. All six front and endpoint readings are identical.
for dense in [False,True]:
    P=[0]+[1]*12+[(1<<13)-1]*12
    P.extend([(1<<25)-1 if dense else (1<<13)-1+(1<<(13+j)) for j in range(12)])
    P.append((1<<37)-1)
    n,v=measure(P)
    print("rival",dense,n,*("%.7f"%x for x in v[:9]))
