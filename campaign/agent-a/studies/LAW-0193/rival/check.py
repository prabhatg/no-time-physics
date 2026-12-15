"""Directed integers only. Reconstruct the two-particle resolvent independently."""
from math import isqrt, factorial
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import product
import csv,sys
S=10**32
U=10**7
def pt(n):return n*S,n*S
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    assert a[0]>=0 and b[0]>=0
    return a[0]*b[0]//S,-(-a[1]*b[1]//S)
def div(a,b):
    assert a[0]>=0 and b[0]>0
    return a[0]*S//b[1],-(-a[1]*S//b[0])
def root(a):
    return isqrt(a[0]*S),isqrt(a[1]*S)+1
def atan_inv(n):
    # through 61 odd terms, alternating tail
    y=sum(Fraction((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(61))
    e=Fraction(1,123*n**123)
    return (y-e)*S//1,-(-y*S//1)
pi=sub(mul(pt(16),atan_inv(5)),mul(pt(4),atan_inv(239)))
def ch(x):
    # x < 1 so tail from n=40 to infinity at most 2/40!
    assert x[0]>=0 and x[1]<S and 2*S<factorial(40)
    t=y=pt(1)
    u=mul(x,x)
    for n in range(2,40,2):
        t=div(mul(t,u),pt(n*(n-1)))
        y=add(y,t)
    return y[0],y[1]+1
def cos_table(L):
    # half angles from pi/6. Then multiples in the first quadrant.
    r=div(root(pt(3)),pt(2))
    n=12
    while n<L:
        r=root(div(add(r,pt(1)),pt(2)));n*=2
    assert n==L
    c=[pt(1),r]
    while len(c)<=L//4:
        c.append(sub(mul(mul(pt(2),r),c[-1]),c[-2]))
    assert c[-1][0]<=0<=c[-1][1]
    return c+[sub(pt(0),x) for x in reversed(c[:-1])]
def verify(D,L,rows):
    mode=L//D
    M=div(mul(pi,root(pt(2))),pt(D))
    def energy(w):return ch(div(mul(pt(w),M),pt(U)))
    cm=ch(M)
    co=cos_table(L)
    aa=[div(add(pt(2),x),pt(3)) for x in co]
    @lru_cache(None)
    def line(x,y,z):
        b=mul(mul(aa[x],aa[y]),aa[z])
        c=sub(div(add(cm,pt(2)),b),pt(2))
        s=root(sub(mul(c,c),pt(1)))
        return b,c,s,div(c,s)
    c=line(mode,mode,0)[1]
    u=sub(pt(1),cos_table(2*D)[1])
    light=add(pt(1),mul(pt(8),mul(u,add(pt(1),u))))
    # cosh(4 asinh(sqrt(u))) at the prescribed momentum.
    pl,ph=0,2*U
    while ph-pl>1:
        q=(ph+pl)//2
        x=energy(2*q)
        if x[1]<light[0]:pl=q
        else:
            assert x[0]>light[1]
            ph=q
    def bracket(c,lo,hi):
        assert energy(lo)[1]<c[0] and c[1]<energy(hi)[0]
    bracket(light,2*pl,2*ph)
    def idx(x):
        return min(x%L,-x%L)
    def reduce(x,y):
        a=tuple(sorted((idx(x),idx(y))))
        b=tuple(sorted((idx(dx-x),idx(dx-y))))
        return tuple(sorted((a,b)))
    def sums(wlist):
        pairs=Counter(reduce(i,j) for i,j in product(range(L),repeat=2))
        # For z, opposite indices always have the same cosine.
        zlist=Counter(idx(k) for k in range(L))
        assert sum(pairs.values())*sum(zlist.values())==L**3
        el=eh=None
        lo=[0]*len(wlist);hi=lo.copy()
        for (u,v),d in pairs.items():
            for z,f in zlist.items():
                b,c,s,r=line(*u,z)
                a,g,t,p=line(*v,z)
                e=add(mul(c,g),mul(s,t))
                if el is None:el,eh=e
                else:el=min(el,e[0]);eh=min(eh,e[1])
                h=div(mul(pt(4),add(p,r)),mul(b,a))
                for j,w in enumerate(wlist):
                    l,m=div(h,sub(e,w))
                    lo[j]+=l*d*f;hi[j]+=m*d*f
        return (el,eh),[div(r,pt(L**3)) for r in zip(lo,hi)]
    assert [r[0] for r in rows]==[-1,0,1,8]+([64,512] if D==48 else [])
    assert all(0<a<b and b-a==2 for _,a,b,*rest in rows)
    for dx in (0,mode):
        tests=[r for r in rows if (r[0]>=0)==bool(dx)]
        zlist=[energy(w) for _,l,h,*_ in tests for w in (l,h)]
        edge,val=sums(zlist+([] if dx else [pt(1)]))
        if not dx:
            inv=add(val.pop(),div(pt(2),mul(pt(4),mul(pi,pi))))
        q=sub(pt(2),mul(pt(2),co[dx]))
        for i,(k,a,b,el,eh,cl,cu) in enumerate(tests):
            bracket(edge,el,eh);bracket(c,cl,cu)
            assert 0<a<b<el and eh-el==cu-cl==2
            def resid(j):
                force=mul(pt(2*max(0,k)),mul(mul(q,q),sub(zlist[j],pt(1))))
                return sub(sub(inv,val[j]),force)
            l,h=resid(2*i),resid(2*i+1)
            assert l[0]>0 and h[1]<0
            if not dx:
                rest=(a,b)
                print(D,L,'rest',a,b)
                continue
            # v^2=(w^2-w0^2)/4 in units of M. Include the factor two in v.
            vl=isqrt(a*a-rest[1]**2)//2
            vh=isqrt(b*b-rest[0]**2)//2+1
            inside=100*vl>99*U and 100*vh<101*U
            assert inside or 100*vh<99*U or 100*vl>101*U
            gl,gh=el-b,eh-a
            if not k:
                base=(gl,gh)
                cvl=isqrt(cl*cl-U*U)//2
                cvh=isqrt(cu*cu-U*U)//2+1
                assert 99*U<cvl*100<=cvh*100<101*U
                tl=isqrt(8*U*U)-isqrt(rest[1]**2+4*U**2)-1
                th=isqrt(8*U*U)+1-isqrt(rest[0]**2+4*U**2)
                assert 0<tl<th
                print(D,L,'charge',cvl,cvh,'target',tl,th,'bareLight',pl,ph)
            rl=(gl-th)*100000//th
            rh=-(-(gh-tl)*100000//tl)
            assert rh<-1000 or rl>1000 or -1000<rl<=rh<1000
            dl=(gl-base[1])*100000//base[1]
            dh=-(-(gh-base[0])*100000//base[0])
            assert dl>1000 or dh<1000
            sl=(max(pl,cvl,vl)-min(ph,cvh,vh))*100000//min(ph,cvh,vh)
            sh=-(-(max(ph,cvh,vh)-min(pl,cvl,vl))*100000//min(pl,cvl,vl))
            assert sh<1000 or sl>1000
            print(D,L,k,'v',vl,vh,'spread1e5',sl,sh,'1pct',inside,'gap',gl,gh,'delta1e5',dl,dh,'vsTarget1e5',rl,rh)
data=list(csv.reader(open(sys.argv[1] if len(sys.argv)>1 else 'boxes.csv')))
cases=[(24,24),(48,48),(24,48),(24,96),(48,96)]
values=[tuple(map(int,row)) for row in data[1:]]
assert set(row[:2] for row in values)==set(cases)
for d,l in cases:verify(d,l,[r[2:] for r in values if r[:2]==(d,l)])
