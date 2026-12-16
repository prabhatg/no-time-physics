from flint import arb as A,ctx
from fractions import Fraction as F
import z3 as z
ctx.prec=160
def out(*a):
    print(*[v.str(10) if isinstance(v,A) else v for v in a])
def measure(v,extra=0,err='0',loss=False):
    bound=A(0)
    data=[]
    f=A(1,err)
    v=A(v)
    for i,(t,u) in enumerate(((650,40),(450,25),(550,50))):
        t,u=A(t)/1000,A(u)/1000
        x=A('.35')+v*(t-A('.55'))+(A(extra) if i==2 else 0)
        hs=[]
        for j,(y,w) in enumerate(((A(1)/2,A(0)),(t,x),(t,-x))):
            assert y-u>abs(w-u)
            s=A.pi()*(y*y-w*w)**2/384
            p=A.pi()*((y-u)**2-(w-u)**2)**2/384
            for a in s,p:
                bound+=2*(-10**15*a*A('.00025')**2/3).exp()
            if loss and i==0 and j==1:
                s-=p/50
                p*=A(49)/50
            hs.append(1-(p*f/(s*f)).sqrt())
        c,d,e=hs
        left,right=c/d,c/e
        data.append(((left+right)/2,(left-right)/2))
    (a,y),(b,z),(k,t)=data
    L=(y+z)/(a+b)
    V=(y-z)/(a-b)
    test=t/k-L
    out('motion',v,'extra',extra,'rad',err,'loss',loss,'L/k',L,'velocity',V,'midpoint residual',test)
    if err!='0':
        out('relative ruler, absolute speed, family risk',abs(L*11/7-1),abs(V-v),bound)
        assert abs(L*11/7-1)<A('.05') and abs(V-v)<A('.05') and bound<A('.01')
        if extra: assert test>A('.024')
        else:
            out('residual cap .01',abs(test)<A('.01'))
            assert abs(test)<A('.012')
for velocity in ('0','.8','-.2'):
    measure(velocity)
    measure(velocity,err='.00025')
measure('.8','.02','.00025')
measure('0','.02','.00025')
measure('.8',loss=True)
# Bernoulli audit, independent 10% validation. Whole-trial shutter.
n=10**10
p=F(1,640)
c=F(1,5120)
audit=F(1,10)
s=z.Solver()
r=z.Real('keep')
s.add(r>=0,r<=1,r*z.Q(1,640)==z.Q(1,5120))
assert s.check()==z.sat and s.model()[r].as_fraction()==F(1,8)
s.add(r>=z.Q(99,100))
assert s.check()==z.unsat
out('equalization veto sat 1/8, with positive-conditional retention >=.99 unsat')
fail=A(0)
for q in (p,c):
    fail+=2*(-n*A(q.numerator)*A('.05')**2/(30*q.denominator)).exp()
T=(A(1,'.05')/(8*A(1,'.05'))).root(6)
out('audit offer risk, clock relative error',fail,abs(T*A(2).sqrt()-1))
assert fail<A('.01') and abs(T*A(2).sqrt()-1)<A('.05')
out('selective erasure expected fraction of all A before shutter',p*F(7,8))
out('naive trigger ratio vs corrected', (A(1)/4).root(6), (A(1)/8).root(6))
