"""Independent Arb check by transverse spectral decomposition and interval integration."""
from math import isqrt
from pathlib import Path
from functools import cache
from bulk import A,ctx,infinite
ctx.prec=192
pi=A.pi()
a=pi/4
c=1/(8*a)
infinite=cache(infinite)

def check(x,n,scale):
    assert abs(x*scale-n)<1,(x,n,scale)

def circle(L,M):
    # Upper bound on every omitted mode contribution, summed with multiplicity.
    N=L//2
    s=[4*(A(i)/M).sin_pi()**2 for i in range(M//2+1)]
    times=[1]+[2]*(M//2-1)+[1]
    tol=A('1e-15')
    H=[A(L*L-1-6*r*(L-r))/12/L for r in range(N+1)]
    free=A(35)/2
    budget=A(0)
    for i,u in enumerate(s):
        for j in range(i+1):
            if i==0: continue
            w=u+s[j]
            D=(w*(4+w)).sqrt()
            q=2/(2+w+D)
            assert q>0 and q<1
            t=A(times[i]*times[j]*(1 if i==j else 2))/D
            free+=t*(1-q**35)
            back=q**N
            b=t/(1-back*back)
            budget+=b
            # Each omitted positive power is at most tol.
            if back<tol:
                x=A(1)
                for r in range(N+1):
                    if x<tol: break
                    H[r]+=b*x
                    x*=q
            else:
                x=A(1)
                for r in range(N+1):
                    H[r]+=b*(x+back*back/x)
                    x*=q
    error=A(0,2*tol*budget)
    return [(x+error)*c/(M*M) for x in H],free*c/(M*M)

def lines(name):
    for row in Path(name).read_text().splitlines():
        yield tuple(map(int,row.split()))
boxes=lines('boxes.txt')
shifts=lines('shifts.txt')
for L in [384,512,768]:
    for M in [8,16,32,64,128,L]:
        H,v=circle(L,M)
        r0=1+isqrt(L//2)
        values=[H[0],H[0]-H[1],H[0]-H[35],v]+[(H[r]-H[r+1])/a for r in (r0,35)]
        l,m,*ns=next(boxes)
        assert (L,M)==(l,m)
        for x,n in zip(values,ns,strict=True):
            check(x,n,10**12)
        sigma=1/(16*(a*M)**2)
        x=35*a
        loss=sigma*x*x/(L*a)
        assert v-values[2]>loss or abs(v-values[2]-loss)<A('1e-12')
        tube=values[-1]/(sigma*(1-A(71)/L))
        ratio=values[-1]*32*pi*a*a*35*36
        for val,band in [(tube,A('.01')),(ratio,A('.1'))]:
            assert abs(val-1)<band or abs(val-1)>band
        print(L,M,'1D' if abs(tube-1)<A('.01') else '3D' if abs(ratio-1)<A('.1') else 'neither',
              tube.str(7),ratio.str(7),loss.str(6),(loss/2).str(6),flush=True)
        if M==L:
            ds=[]
            for r,y in enumerate(H):
                l,j,d=next(shifts)
                assert (l,j)==(L,r)
                check(c*infinite(r)-y,d,10**9)
                ds.append(d)
                if r:
                    dw=c*(infinite(0)-infinite(r))-H[0]+y
                    axial=c*r*r/(2*L**3)
                    assert dw>axial/4 and dw<axial/2, (L,r,dw/axial)
            assert min(ds)>1
            print('Cubic shift interval in 1e-9',min(ds)-1,max(ds)+1,'origin',ds[0],flush=True)
assert not list(boxes) and not list(shifts)
