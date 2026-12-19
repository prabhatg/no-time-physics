from flint import fmpq as F
from itertools import product
from flint import arb as A,ctx
from functools import lru_cache
ctx.prec=180
def m(h):return F(2,(h+1)*(h+2))
def show(*args):print(*(v.str(12) if isinstance(v,A) else v for v in args))
def arb(x):return A(x)
def theta(n,k):
    a=k/6;b=k*k/24;c=k*k/32
    rho=(k*k/12)**2/3
    u=F(1);Z=X=Y=L=H=K=0
    for h in range((n+2)//2+1):
        t=m(h);s=m(h+1)
        if 2*h<=n:
            p=F((n+2-2*h)*(n+1-2*h),(n+2)*(n+1))
            Z+=u*p*t*t
            Y+=u*p*(t-s)**2
            L+=u*p*((t+s)/2)**2
            H+=u*p*(2*(t-s/3)**2+F(8*h,9*(h+1))*s*s)
        if 2*h>0 and 2*h<=n+1:
            X+=u*F((n+2-2*h)*2*h,(n+2)*(n+1))*t*t/rho
        K+=u*t*t
        u*=F((n+2-2*h)*(n+1-2*h),(h+1)**2)*rho**2
    return ((a**4*(2*Z+X)+b**4*F(4,9)*Y)/(3*K),b**4*F(4,9)*L/(6*K),c**4*F(64,81)*H/(8*K))
def antichain():
    for k in [F(1),F(1,2)]:
        old=3
        for n in [*range(13),32,64,128,256,512,1024,2048,4096,8192]:
            x,y,z=theta(n,k);q=8*z/(6*y)
            assert q==2 if n<2 else 1<q<old
            old=q
            show('arms k n W3 W6 W8 ratio',k,n,*map(arb,[x,y,z,q]))
            if n<=2:print('exact',k,n,x,y,z,q)

# Integrate interior chords first. A power on a boundary vertex has z and conjugate exponents i,j.
def grid(w,h,k):
    box=list(product(range(w+1),range(h+1)))
    C=[(x,0) for x in range(w)]+[(w,y) for y in range(h)]+[(x,h) for x in range(w,0,-1)]+[(0,y) for y in range(h,0,-1)]
    vertices=C+[x for x in box if x not in C]
    P=len(C)
    E=[(i,j) for i,(x,y) in enumerate(vertices) for j,(u,v) in enumerate(vertices)
       if i<j and abs(x-u)+abs(y-v)==1 and not(j<P and (j-i in [1,P-1]))]
    a=k/6;b=k*k/24;c=k*k/32;lam=k*k/12
    @lru_cache(None)
    def edge(tag,i,j,r,s):
        def val(p=0,q=0):return m(i+p) if i+p==j+q else F(0)
        v=val();t=val(1,1)
        if tag=='Z':
            return lam**abs(s)*val(max(s,0)+max(-r,0),max(-s,0)+max(r,0))
        if tag=='N':return v-t
        if tag=='S':return (v+t)/2
        if tag=='G':return val(int(s>r),int(s<r))
        return v-t/3 if s==r else F(2,3)*val(2*int(s>r),2*int(s<r))
    def contract(tag,ij):
        states={'Z':[-1,0,1],'N':[0],'S':[0],'G':[0,1],'H':[0,1]}[tag]
        tot=0
        for init in states:
            dp={init:F(1)}
            for i,j in ij:
                d={}
                for r,val in dp.items():
                    for s in states:
                        e=edge(tag,i,j,r,s)
                        if e:d[s]=d.get(s,0)+val*e
                dp=d
                if not dp:break
            tot+=dp.get(init,0)
        return tot
    dec={}
    for f in product([-1,0,1],repeat=len(E)):
        p=[0]*len(box);q=p.copy()
        for (i,j),z in zip(E,f):
            if z:
                if z<0:i,j=j,i
                p[i]+=1;q[j]+=1
        if p[P:]!=q[P:]:continue
        key=tuple(zip(p[:P],q[:P]))
        v=lam**(len(E)-f.count(0))
        for d in p[P:]:v*=m(d)
        dec[key]=dec.get(key,0)+v
    Z,G,N,S,H=[sum(v*contract(tag,ij) for ij,v in dec.items()) for tag in 'ZGNSH']
    return (a**P*G+b**P*N)/(3*Z), b**P*S/(6*Z), c**P*H/(8*Z)
if __name__=='__main__':
    antichain()
    for k in [F(1),F(1,2)]:
        for w,h in [(1,1),(1,3),(2,2),(1,5),(2,4),(3,3)]:
            row=grid(w,h,k)
            if w==h==1:
                base=row
                assert base==theta(0,k)
            if w==h==2:assert row[0]>base[0]**4
            print('exact grid',k,w,h,*row)
            show('grid W3 W6 W8 vs area',k,w,h,*map(arb,row),arb(row[0]/base[0]**(w*h)))
