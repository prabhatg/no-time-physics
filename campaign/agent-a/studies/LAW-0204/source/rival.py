from pair import *
import z3
from fractions import Fraction
ctx.prec=156
def window():
    exact=[]
    bands=[]
    for line in open('pair.log'):
        items=line.split()
        if items[0]=='band':
            a,b,c,d=map(int,items[-4:])
            bands.append((a,b,c,d))
        if items[:4]==['score','10','4','3']:
            exact.extend([tuple(map(int,items[i:][:2])) for i in (-4,-2)])
    assert len(exact)==len(bands)==12
    k=z3.Real('k')
    s=z3.Solver()
    for a,b in exact:s.add(k>=a,k<=b)
    assert s.check()==z3.unsat
    print("exact all gap and residue",s.check())
    low=max(a for a,b,c,d in bands)
    high=min(d for a,b,c,d in bands)
    i=max(b for a,b,c,d in bands)
    j=min(c for a,b,c,d in bands)
    assert low<=i<-100000<j<=high
    print("ticks outer inner",low,high,i,j)
    return (A(low)/10**9,A(high)/10**9)
def run():
    low,high=window()
    refs={}
    for P in [0, Fraction(1,100),Fraction(1,200),1,2,3]:
        p=A(P.numerator)/P.denominator
        # Cache key P is rational, not arb.
        D,C,T,f=construct(10,26,p,A(0),A(2))
        z=lines(10,26,p,4)
        V=C+T
        for i,row in enumerate(z): V[i,i]+=sum(row,A(0))
        H=D+V
        U=(4+p*p).sqrt()
        W=sum(edge(p,4))
        for tag in [150,199]:
            m=A(tag)/100
            E=(m*m+p*p).sqrt()
            b,d,j,l,u=linear(D,V,f,E)
            if not P:
                c,r=solution(H,f,m)
                refs[tag]=(l,c,r)
                continue
            lr,c,r=refs[tag]
            # Independent direct numerator for required gap match, and for equal integrated stress.
            k=(lr-l-2*E*W*d)/(2*p*p*b)
            w=(lr-l-2*U*W*d)/(2*p*p*b)
            print("require",P,tag,*ticks(k,w),int(k<low or k>high),flush=True)
            if P<1:continue
            g=f*(1-p*p/10000)
            q=pole_energy(H,g,c,True)
            bq,rq=solution(H,g,q)
            assert bq.contains(c) and q<U+W
            fs=(U+W-q)/(U-E)-1
            fr=r/rq-1
            fw=(q*q-E*E)/p**2
            print("witness",P,tag,*ticks(fs,fr,fw),int(max(map(abs,[fs,fr,fw]))<A('.01')),flush=True)
run()
