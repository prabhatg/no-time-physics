from flint import arb,ctx
from z3 import Solver, Reals, Ints, Or, sat, unsat
from itertools import product
def check(name,*form,expected=unsat):
    s=Solver()
    s.set(timeout=5000)
    s.add(*form)
    status=s.check()
    assert status==expected
    print(name,status)
    if status==sat: print(s.model())
a,b,c,d,e,f=Ints('a b c d e f')
def absint(z):
    from z3 import If
    return If(z>=0,z,-z)
v=(a-d,b-e,c-f)
x,y,z=v
# Signed sum over optimal assignment after observation of the key.
check("one classical bit",*[Or(t==-1,t==1) for t in (a,b,c,d,e,f)],absint(x+y+z)+absint(x-y-z)+absint(-x+y-z)+absint(-x-y+z)>12)
s,t,u,v,w,x,y,z=Reals('s t u v w x y z')
check("one entangled bit",s*s+t*t+u*u+v*v<=12,s+t+u+v>12*.60)
check("transmission",s>.60,3*s<=t,t<=1)
check("axis disclosed one-bit perfect key sign", x==1,y==-1,z==-1,s==x,t==y,u==z,s*x+t*y+u*z==3,expected=sat)
check("common relaxation",u>0,v>0,x>0,y>0,z>0,w>0,u*x==v*z,u*y==v*w,x*w!=y*z)
check("two relaxation rates",u>0,v>0,x>0,y>0,z>0,w>0,u*x==z,v*y==w,x*w==2*y*z,expected=sat)
check("unequal speeds",x>0,y>0,z>0,w>0,u>0,v>0,z==u*x,w==v*y,z*y==2*x*w,expected=sat)
counts={}
for row in list(open('counts.log'))[1:]:
    r,o,a,b,k,m,blank,p=map(int,row.split())
    score,click,n=counts.get((r,o),(0,0,0))
    counts[r,o]=(score+b*(1 if k in (0,a+1) else -1)*(p-m),click+p+m,n+p+m+blank)
for bits in (128,192):
    ctx.prec=bits
    ec=arb('.0019')
    ep=ec/2
    risk=24*(-arb(5_000_000)*ec**2/2).exp()
    print("bits",bits,"tail",risk.str(10))
    assert risk<arb('.01')
    rec=[]
    for r in range(3):
        c,p,n=counts[r,1]
        cb,pb,nb=counts[r,0]
        assert n==nb==5_000_000
        C=arb(c)/n
        P=arb(p)/n
        D=arb(pb)/nb
        print("counts open",r,c,p,"closed",cb,pb)
        assert C-ec>arb('.60') and 3*(C-ec)>P+ep
        assert abs(arb(cb)/nb)<ec and D<ep
        # directed interval with exact shared dark cancellation for loop ratios
        # g_r = P_r - D_r = eta_r (1-D_r)
        # include unequal drifts in d between arms assuming d_open_noise=d_closed per arm
        vis=(C+arb(0,ec))*(1-D+arb(0,ep))/(P-D+arb(0,2*ep))
        print("visibility",r,vis.str(12))
        rec.append(vis)
    # Dependency-aware bounds using monotonic corners of log(B/A)/log(B/C).
    # For B>A>C>0 this increases with B and C, decreases with A.
    B,A,C=rec
    assert B>A and A>C and C>0
    def inv(b,a,c):return (b/a).log()/(b/c).log()
    rlo=inv(B.lower(),A.upper(),C.lower())
    rhi=inv(B.upper(),A.lower(),C.upper())
    ratio=inv(B.mid(),A.mid(),C.mid())
    print('loop ratio lower center upper',*[q.str(12) for q in (rlo,ratio,rhi)])
    assert rlo>arb('.38') and rhi<arb('.62')
    # Direct model forecasts for prospective simultaneous event.
    for r in range(3):
        v=arb('.96')*(-arb('.08')*r).exp()
        p=arb(['.90','.84','.81'][r])
        assert p*v-2*ec>arb('.60')
        print('required eta',r,((arb('.60')+2*ec)/v).str(10))
    print('minimum completely leaked fraction at score .60',((arb('.60')-1/arb(3).sqrt())/(1-1/arb(3).sqrt())).str(10))
    print('signal energy pJ',(arb('6.62607015e-34')*arb(299792458)/arb('1550e-9')*30000000*arb('1e12')).str(10))
