from flint import arb as R, ctx
from z3 import Solver,Reals,sat,unsat
import csv
def query(name,answer,*qs):
    s=Solver()
    s.set(timeout=5000)
    s.add(*qs)
    out=s.check()
    print(name,out)
    assert out==answer
    if out==sat: print(s.model())
u,v,x,y,b,d,k,r,t,s,z=Reals('u v x y b d k r t s z')
query('B+L optimum',unsat,3*(u+v)==1,79*((20*2)*u*u+24*u*v+63*v*v)<66*4)
query('L-only',unsat,3*(u+v)==1,v==0,3*u!=1)
query('opposite',unsat,3*(u+v)==1,3*(u+v)==-1)
query('cycle',sat,x+y==0,x-y>0,x==1)
query('storage',unsat,r>=1,k>=0,x>=0,y>=0,b>=0,d>=0,
      x*x==b+2*k,y*y<=r*r*b+2*r*x*d+d*d+2*k,y>r*x+d)
query('pump',sat,b==1,k==2,d==1,x==b*d,y==k*d,z==(y-x)**2*(k+b),z>0)
query('single pulse',unsat,b>=0,x>=-b,x<=b,(x-b)**2>4*b*b)
query('external metric work',sat,d==0,b==1,k==2,y==1,z==y*y*(k-b),z>0)
rows=[row for row in csv.reader(open('passage.csv')) if row[0][0]!='#' and float(row[2])>=170]
assert [rows[0][0],rows[-1][0]]==['418','568'] and len(rows)==76
def out(*xs):print(' '.join(str(x.str(11)) if isinstance(x,R) else str(x) for x in xs))
for prec in (128,192):
    ctx.prec=prec
    print('bits',prec)
    end=R(rows[-1][13])
    goal=1-(R(rows[0][13])-end).exp()
    out('hot entropy fraction',goal)
    for thin in (1,2,4):
        data=[(3*(R(p[1])+R(p[2]).log())-end,R(p[14])) for p in rows[:-1:thin]+rows[-1:]]
        for cost in [R(4)/79,R(20)/297]:
            init=cost.sqrt()*(data[0][0]/2).exp()*abs(data[0][1])
            length=R(0);shrink=R(0);maxd=R(0);maxc=R(0)
            for (a,x),(b,y) in zip(data,data[1:]):
                m=abs(x).max(abs(y))
                c=cost.sqrt()*(a.max(b)/2).exp()
                maxd=maxd.max(m);maxc=maxc.max(c)
                length+=c*(abs(x-y)+m*abs(a-b))
                shrink+=(a-b).max(R(0))/2
            h=(init+length)**2*(2*shrink).exp()/2
            w=R('0.01')
            stress=(init+length+maxd*maxc*w)**2*(4*shrink+2*w).exp()/2
            out('thin cost initial length shrink maxd cap stress',thin,cost,init,length,shrink,maxd,h,stress)
            assert h<stress and stress<goal/100
    # Units of kappa*d_max^2. Zero initial bias, sweeps at extrema, total variation 64.
    a=R('0.001')
    cap=R(4)/(79*40)
    L=1024
    gain=(R.pi()/L).cos()**L
    x=R(1)
    H=R(0)
    for i in range(1,33):
        H+=x*x*(1-gain*gain)/2
        x=2+gain*x if i<32 else 1+gain*x
    H+=x*x/2
    out('projection gain, normalized heat, ratio to single ceiling, actual heat, chemical cap',gain,H,H/64,H*cap*a*a,65*a)
    assert H>1800 and H<2048 and H>28*64 and 65*a<R('.1')
    for cycles in (16,100,1000):
        # up to 4 times a per full period, linear scalar bound and quadratic general
        out('cycles single many',cycles,4*cycles*cap*a*a,(4*cycles)**2*cap*a*a/2)
    # Strong, finite rate and exact small gates. Each projection leaves at most exp(-12) residual.
    # Sharper: per sweep omitted norm <= sin(pi/L)*exp(-12)*L*max(error).
    err=32*R.pi()*(-R(12)).exp()*64
    out('finite-gate error, final release alone',err,((x-err)**2/2)*(1-(-R(24)).exp()))
    assert ((x-err)**2/2)*(1-(-R(24)).exp())>1600
    # Changing capacity 1 to 2 and back at constant drive. Closed-cycle entropy.
    out("pump in units of drive squared",R(1)/4+R(1)/2)
    assert R(1)/4+R(1)/2==R(".75")
    assert ((R(0)+R(0))**2/2).is_zero()
    assert stress<R("1.82e-9")
