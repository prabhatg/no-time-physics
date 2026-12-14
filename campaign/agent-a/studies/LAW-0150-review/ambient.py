"""Exact Cech transfer on P3 x P3, with rational column reduction."""
from itertools import product,combinations_with_replacement
from functools import cache
from collections import Counter,defaultdict
from fractions import Fraction as Q
I=range(4)
Z=(0,)*8
def add(v,w,c=1):
    for k,x in w.items():
        a=v.get(k,0)+c*x
        if a:v[k]=a
        elif k in v:del v[k]
def sign(i):return 1-2*(i%2)
def join(x,y):return tuple(a+b for a,b in zip(x,y))
def mon(*t):return tuple(t.count(i) for i in range(8))
# -1 is a dummy source for V, not an Euler column.
G={-1:(0,0,0,Z),0:(-1,0,0,Z),1:(-1,0,0,Z),
   10:(1,3,0,Z),11:(1,0,3,Z),12:(1,1,1,Z)}
for i in range(8):G[2+i]=(0,int(i<4),int(i>=4),mon(i))
def degree(u):
    i,j,k,x=u
    return G[j][0]-G[i][0]-k.bit_count()+sum(3 for t in (x[:4],x[4:]) if max(t)<0)
def phase(u):
    i,j,k,x=u
    v=tuple(a+b-c for a,b,c in zip(x,G[i][3],G[j][3]))
    return tuple((v[t]-v[t+4])%3 for t in I)
def char(u):
    p=phase(u)
    return (p[2]-p[3])%3
@cache
def hline(d):
    if -4<d<0:return []
    return [tuple(c.count(i) if d>=0 else -1-c.count(i) for i in I)
            for c in combinations_with_replacement(I,d if d>=0 else -4-d)]
def basis(end):
    H=defaultdict(list)
    for i,j,k in product(range(13) if end else [-1],range(13),range(8)):
        a=G[j][1]-G[i][1]-3*(k&1)-(k>>2)
        b=G[j][2]-G[i][2]-3*((k>>1)&1)-(k>>2)
        for x,y in product(hline(a),hline(b)):
            u=(i,j,k,x+y)
            H[degree(u)].append(u)
    return dict(sorted(H.items()))
@cache
def masks(x):return (15,) if max(x)<0 else (1,2,4,8)
@cache
def hom(x,a):
    neg=sum(1<<j for j in I if x[j]<0)
    chosen=(15-neg)&-(15-neg)
    h=() if not a&chosen or a==chosen else ((a-chosen,sign((a&(chosen-1)).bit_count())),)
    ip=(15,) if neg==15 else ((1,2,4,8) if not neg and a==1 else ())
    return h,ip
def H(v):
    out=defaultdict(int)
    for (i,j,k,x,a,b),c in v.items():
        h,p=hom(x[:4],a)
        for t,s in h:out[i,j,k,x,t,b]+=s*c
        if p:
            for t,s in hom(x[4:],b)[0]:
                for r in p:out[i,j,k,x,r,t]+=sign(a.bit_count()-1)*s*c
    return {u:c for u,c in out.items() if c}
def project(v):
    return {(i,j,k,x):c for (i,j,k,x,a,b),c in v.items()
            if hom(x[:4],a)[1] and hom(x[4:],b)[1]}
def include(u):
    i,j,k,x=u
    return {(i,j,k,x,a,b):1 for a,b in product(masks(x[:4]),masks(x[4:]))}
class Model:
    def __init__(self,f):
        self.f=f
        self.D=[(0,10,1,Z,-1),(1,11,2,Z,-1),(0,12,4,Z,-1),(1,12,4,Z,-1)]
        self.eq={1:[],2:[],4:[]}
        for i in I:
            x,y=mon(i),mon(i+4)
            self.eq[1].append((mon(i,i,i),1))
            self.eq[2].append((mon(i+4,i+4,i+4),1))
            self.eq[4].append((mon(i,i+4),f[i]))
            self.D.extend([(0,2+i,0,x,1),(1,6+i,0,y,1),(2+i,10,0,mon(i,i),1),
                           (6+i,11,0,mon(i+4,i+4),1),(2+i,12,0,y,f[i]),(6+i,12,0,x,f[i])])
        self.tabs={}
    def arrows(self,i,j,k):
        if (i,j,k) in self.tabs:return self.tabs[i,j,k]
        deg=G[j][0]-G[i][0]-k.bit_count()
        out=[]
        for bit,terms in self.eq.items():
            if bit&k:
                for m,c in terms:
                    if c:out.append((i,j,k-bit,m,c*sign((k&(bit-1)).bit_count())))
        for r,s,t,m,c in self.D:
            if k&t or not c:continue
            if j==r:
                a=sign(k.bit_count()+((k//(2*t)).bit_count() if t else 0))
                out.append((i,s,k|t,m,a*c))
            if i==s:
                a=-sign(deg*(1+t.bit_count())+((k&(t-1)).bit_count() if t else 0))
                out.append((r,j,k|t,m,a*c))
        self.tabs[i,j,k]=out
        return out
    def delta(self,v):
        out=defaultdict(int)
        for (i,j,k,x,a,b),c in v.items():
            c*=sign(a.bit_count()+b.bit_count())
            for r,s,l,m,z in self.arrows(i,j,k):
                out[r,s,l,join(x,m),a,b]+=c*z
        return {u:c for u,c in out.items() if c}
    def transfer(self,u,keep=False):
        v=include(u)
        out={};lift={}
        for n in range(7):
            if keep:add(lift,v,sign(n))
            d=self.delta(v)
            if n==0:assert not self.delta(d)
            add(out,project(d),sign(n))
            v=H(d)
            if not v:break
        assert not v
        return lift if keep else out
    def retract(self,v):
        z={}
        for n in range(7):
            add(z,project(v),sign(n))
            v=self.delta(H(v))
            if not v:break
        assert not v
        return z
def linear(D,v):
    out={}
    for u,c in v.items():add(out,D[u],c)
    return out
class Span:
    def __init__(self):self.piv={}
    def reduce(self,v,r):
        v=v.copy();r=r.copy()
        while v:
            t=min(v)
            if t not in self.piv:break
            w,s=self.piv[t];c=-v[t]
            add(v,w,c);add(r,s,c)
        return v,r
    def push(self,v,r):
        w,s=self.reduce(v,r)
        if w:
            t=min(w);c=Q(1,w[t])
            self.piv[t]=({i:x*c for i,x in w.items()},{i:x*c for i,x in s.items()})
        return s if not w else None
def triples(L):
    c=Counter(map(char,L))
    return tuple(c[t] for t in range(3))
def compute(M,end):
    B=basis(end)
    D={u:M.transfer(u) for d in B for u in B[d]}
    for u,v in D.items():
        assert all(phase(u)==phase(t) and degree(t)==degree(u)+1 for t in v)
        assert not linear(D,v)
    # Separate quotient reduction from kernel extraction
    bounds=defaultdict(Span);reps={};dec=defaultdict(Span)
    for d,U in B.items():
        reps[d]={}
        for u in sorted(U,key=lambda u:(u[2]!=0,u)):
            r=bounds[d+1].push(D[u],{u:1})
            if r is None:dec[d+1].push(D[u],{})
            elif dec[d].push(r,{u:-1}) is None:reps[d][u]=r
        print('End' if end else 'TX',d,'basis',triples(U),'rank',triples(bounds[d+1].piv),'H',triples(reps[d]))
    return reps,dec
if __name__=='__main__':
    m=Model((1,1,1,1))
    for b in [False,True]:compute(m,b)
