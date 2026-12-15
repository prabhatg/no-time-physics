"""Exact second enclosure. Recover each time column by the spatial stencil,
rather than running the first verifier's ratio update separately at each t.
Uses longer sums. Only imports standard library. Generates Lean claims.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
scale=10**90
limit=150000
tail=F(33,28)**2/limit
def columnsign(e):
    # independent central returns via telescoping product of interval ratios
    def div(a,b):return ((a+e*(b-1))//b)
    c=[scale,div(2*scale,3)]
    q=c[1]
    for j in range(2,limit+42):
        q=div((4*j-2)*scale*q-(j-1)*scale**2,3*j*q)
        c.append(div(q*c[-1],scale))
    return c
a,b=columnsign(0),columnsign(1)
def columns():
    x,y=a,b
    z,w=[0]*len(a),[0]*len(a)
    for j in range(41):
        if j in {0,3,5,10,20,40}:yield j,y[:limit+1]
        if j==40:break
        c=[6*p-4*q-r for p,q,r in zip(x[1:],y,w)]
        d=[6*p-4*q-r for p,q,r in zip(y[1:],x,z)]
        if not j:
            c=[p//2 for p in c]
            d=[(p+1)//2 for p in d]
        z,w,x,y=x,y,c,d
        assert min(y)>=0
hi=dict(columns())
den=scale**5
def bounds(d):
    m=F(1,d)
    s=2*d*d
    g=3*d*d+2
    low=s*scale//g
    high=low+1
    B=0
    delta=0
    t=d//2
    D=H=A=0
    for j in range(limit+1):
        r=b[j]**3
        B+=(j+1)*a[j]**4*low
        delta+=(2*scale-3*low)*r*b[j]
        D+=r*hi[t][j]
        H+=r*hi[(t+1)//2][j]
        A+=high*r*hi[t][j]
        low=low*(g-2)//g
        high=(high*(g-2)+g-1)//g
    u=F(B*s,g*den)
    v=F(delta,3*den)+tail*F(2,3)
    zero=F(2,3)*(F(sum(x**4 for x in b[:limit+1]),scale**4)+tail)
    day=F(2,3)*(F(D,scale**4)+tail)
    half=F(2,3)*(F(H,scale**4)+tail)
    line=F(A,den)+tail*F(2,3)
    return u,v,zero,day,half,line
def check():
    raw=Path('rational.txt').read_text().splitlines()
    assert len(raw)==16
    taylor=sum(F(19,10)**i/factorial(i) for i in range(12))
    assert taylor+F(19,10)**12/factorial(12)*F(130,111)<F(1000,149)
    out=['import Std','namespace Certified']
    for d in (10,20,40,80):
        B,v,C,T,H,U=bounds(d)
        assert C<F(903,1000) and 16*(F(151,100)*F(903,1000)-1)<6
        assert sum(F(5**j,factorial(j)) for j in range(13))>128
        assert 256*F(1,32)>7+F(1,16)
        z=(B-F(633670164612,10**12))/24
        assert z>0 and F(8,3)//z=={10:140,20:105,40:85,80:71}[d]
        f=v*d*d
        cut=(2*F(1,d)-F(1,3*d**3))**4*15*B**2*F(149,1000)*F(5,19)/6/F(22,7)**2
        assert f>B>0 and cut>0
        for n in (1,2,4,8):
            p,q,h,k=raw.pop(0).split()
            assert (int(p),int(q))==(d,n)
            h,k=F(h),F(k)
            alt=U**2+(3*C+2*n*v)*T**2/d**2+n*(C*(f-B)*v+f*((n+1)*v*v+4*H*H))/d**4
            assert 0<alt<cut*h and h*8==k*7 and k<F(557,1000)
            assert k < (1-F(19,10*d))**2
            for label,r in [('ball',h),('shell',k)]:
                bound=285 if d==80 else 557
                out.append(f'theorem {label}_{d}_{n} : 1000*{r.numerator} < {bound}*{r.denominator} := by decide')
            print("verified",d,n,"second enclosure tighter + shell conversion exact")
        n={10:18,20:86,40:351,80:1269}[d]
        limit_test=U**2+(3*C+2*n*v)*T**2/d**2+n*(C*(f-B)*v+f*((n+1)*v*v+4*H*H))/d**4
        ratio=limit_test*8/(7*cut)
        assert ratio<1
        out.append(f"theorem extended_{d}_{n} : {ratio.numerator} < {ratio.denominator} := by decide")
        print("second enclosure verified through",n,"at",d)
    Path("Certified.lean").write_text("\n".join(out+["end Certified",""]))
check()
