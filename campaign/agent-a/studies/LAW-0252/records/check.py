from flint import arb as A,ctx
from z3 import Reals, Solver, sat, unsat
def check(name,*hyp,expected=unsat):
    s=Solver()
    s.add(*hyp)
    ans=s.check()
    print(name,ans)
    assert ans==expected
x,y,z,p,q,r,u,v,w=Reals('x y z p q r u v w')
check("pairwise cap", x+y<=r,y+z<=r,z+x<=r,2*(x+y+z)>3*r)
check("wire cost",x>8,y<=6,w<=2,x<=w+y)
check("single-speed alias",x>0,y==2*x,p>0,q>0,x+p==y+q,expected=sat)
check("two-speed inversion",x+p==y+q,3*x+p==3*y+q,x!=y)
check("route-dependent device alias",x>0,p>0,y>0,y<x,p+x==q+y,p+2*x==r+2*y,p+3*x==u+3*y,q>0,r>0,u>0,expected=sat)
check("reciprocal lengths",p>0,v>0,w>0,x==p*v,y==p*w,x*w!=y*v)
check("different speeds",p>0,q>0,v>0,w>0,x==p*v,y==q*w,x*w==2*y*v,expected=sat)
check("measure and prepare",p<=1,x>.6,3*x<=p)
records={}
for line in list(open("counts.log"))[1:]:
    s,i,a,b,k,m,l,t=map(int,line.split())
    c,p,n=records.get((s,i),(0,0,0))
    records[s,i]=(c+b*(1 if k in (0,a+1) else -1)*(t-m),p+m+t,n+m+l+t)
for bits in (128,192):
    ctx.prec=bits
    ec=A('.002');ep=ec/2
    risk=96*(-A(9000000)*ec**2/2).exp()
    assert risk<A('.001')
    print('precision',bits,'risk',risk.str(10))
    def log2(t):return A(t).log()/A(2).log()
    def h(t):return -t*log2(t)-(1-t)*log2(1-t)
    def cap(t):return (1+t)*log2(1+t)-t*log2(t)+2 if t else A(2)
    print('cap16',cap(16).str(10))
    vs={}
    for s in (1,2,3):
        lower=A(0)
        assert sum(records[s,i][2] for i in range(8))==80_000_000
        for i in range(8):
            c,p,n=records[s,i]
            assert n>=9_000_000
            C=A(c)/n;P=A(p)/n
            assert C-ec>A('.60') and 3*(C-ec)>P+ep
            err=(1-(C-ec)/(P+ep))/2
            assert 0<err and err<A('.5')
            info=2*(P-ep)*(1-h(err))
            lower+=info
            vs[s,i]=(C+A(0,ec))/(P+A(0,ep))
            print('row',s,i,c,p,n,C.str(9),P.str(9),info.str(9),vs[s,i].str(8))
        assert lower>cap(16)
        t=16
        while lower>cap(t+1):t+=1
        assert lower<cap(t+1)
        print('speed',s,'info lower',lower.str(10),'largest excluded integer mean delay',t,'two-bit timing indices >',((lower-2)*A(2).log()).exp().str(10))
    r=[]
    for i in range(8):
        v,w,z=[vs[s,i] for s in (1,2,3)]
        assert (w**2-v*z).contains(0)
        ell=(v/z).log()/2
        r.append(ell)
        print('slope',i,ell.lower().str(8),ell.upper().str(8))
    ratio=r[3]/r[7]
    print('ratio interval',ratio.lower().str(10),ratio.upper().str(10))
    assert ratio>A('.42') and ratio<A('.70')
    print('input pJ',(A('6.62607015e-34')*299792458/A('1550e-9')*240_000_000*A(10)**12).str(10))
    print('.60 design minimum survival at weakest visibility',((A('.60')+2*ec)/(A('.99')*(-A('.30')).exp())).str(10))
    for s,dr in enumerate(('.02','.005','.001'),1):
        # Here λ ≤ dr can be enlarged to dr by giving additional flags.
        leak=A(dr)
        private=A(0)
        for i in range(8):
            c,p,n=records[s,i]
            num=A(c)/n-ec-leak
            den=A(p)/n+ep
            assert 0<num and num<den
            err=(1-num/den)/2
            private+=2*(A(p)/n-ep-leak)/(1-leak)*(1-h(err))
        ceiling=cap(16/(1-leak))
        print('leak',s,dr,'private',private.str(10),'ceiling',ceiling.str(10))
        assert private>ceiling
    jitter=A(0,A('.002'))
    alt=(r[3]+jitter)/(r[7]+jitter)
    print('slope drift ratio',alt.lower().str(10),alt.upper().str(10))
