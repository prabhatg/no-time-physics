from flint import arb as A, ctx
import z3
import json
from pathlib import Path
ctx.prec=260
inputs=json.loads(Path("inputs.json").read_text())
def say(*args):
    print(*[a.str(12) if isinstance(a,A) else a for a in args])
def powr(x,r): return (x.log()*r).exp()
def N(w,n=A(3)):return n*powr(11/(4+7*w), A(4)/3)
def inv(x,n=A(3)):return (11*powr(n/x,A(3)/4)-4)/7
W=list(map(A,inputs['weights']))
Nsm=A(inputs['SM'][0])
for w in W:
    say('w, N, anchored sensitivity',w,N(w),N(w,Nsm))
    assert inv(N(w)).overlaps(w)
assert N(W[-1])>A('5.35')
for name,x,s,_ in inputs['CMB']:
    x,s=A(x),A(s)
    say(name,'linear w halfwidth',s*11/28)
    for n in (A(3),Nsm):
        for k in (1,2):
            lo,hi=inv(x+k*s,n),inv(x-k*s,n)
            say('anchor, k, w low center high',n,k,lo,inv(x,n),hi)
            assert lo>W[-1] and lo<hi
            if k==2: assert lo<1<hi
# A heavy fermion of spin multiplicity four decoupled before the photon reheat.
m=A(30)
a=A(3)/5
bound=2/A.pi()**2*((1+m)*2/a**3+6/a**4)*(-4*m/5).exp()
say('heavy group m/T >= 30, s/T^3 cap, relative to standard e pair',bound,bound/(7*A.pi()**2/45))
assert bound < A('3e-9')
q,d,ytoy=map(A,inputs['toy'])
y0,err0=map(A,inputs['BBN'][1:3])
dr=A(inputs['dark_radiation_slope'][0])
# Density in g-star post-annihilation is 2+c N. All Hubble and weak-rate
# normalizations, neutron lifetime and nuclear thresholds are external.
c=A(7)/4*powr(A(4)/11,A(4)/3)
def G(w):return (29+14*w)/43
def H(w):return ((2+c*N(w))/(2+3*c)).sqrt()
def odds(y):return y/(2-y)
def helium(w,g=A(1),base=y0):
    r=odds(base)*(-q*(powr(g,A(1)/3)*powr(G(w),-A(1)/6)-1)-d*(1/H(w)-1)).exp()
    return 2*r/(1+r)
def adjust(w,Y):
    r=1-((odds(Y)/odds(y0)).log()+d*(1/H(w)-1))/q
    assert r>0
    return G(w).sqrt()*r**3
slope=y0*(1-y0/2)*(q*14/43/6-d*28/11*c/(2*(2+3*c)))
say('Yp slope fixed weak, naive radiation shortcut',slope,-28*dr/11)
assert slope>0 and dr>0
for w in W:
    say('w, Yp toy .247, Yp toy .24709, Yp g=w, g preserving Yp',w,helium(w,base=ytoy),
        helium(w),helium(w,w),adjust(w,y0))
    assert helium(w,adjust(w,y0)).overlaps(y0)
assert helium(W[-1])<y0<helium(W[-1],W[-1])
for name,y,lo,hi,_ in inputs['helium']:
    y,lo,hi=A(y),A(lo),A(hi)
    say(name,'Y obs minus standard, one quoted-error endpoints with theory +/-',y-y0,y-lo-y0-err0,y+hi-y0+err0)
    say('nominal additive dark-radiation equivalent center only',(y-y0)/dr)
    for k in (1,2):
        # Screen central altered Y values allowing k times the quoted
        # observational width plus k times the baseline width.
        yl,yh=y-k*(lo+err0),y+k*(hi+err0)
        for w in W:
            gl,gh=adjust(w,yh),adjust(w,yl)
            assert gl<gh and helium(w,gl).overlaps(yh) and helium(w,gh).overlaps(yl)
            say('k w, g range, g=1 fits?',k,w,gl,gh,bool(gl<1<gh))
# Exact checks
def reject(tag,*assumptions):
    s=z3.Solver()
    s.add(*assumptions)
    t=s.check()
    print(tag,t)
    assert t==z3.unsat
w,g,j,x,u=z3.Reals('w g j x u')
reject('two-sided compensation',w>0,w*g*g==1,w*g*x*g!=x)
reject('entropy replacement',w>0,w<=1,j==7*(1-w)/2,4+7*w+2*j!=11)
reject('no distinction with added heat',w>0,w<=1,j==7*(1-w)/2,
       x>0, x*(4+7*w+2*j)==4,11*x!=4)
reject('heavy energy bound',w>0,x>=0,(4*w+3*x)**2>25*(w*w+x*x))
reject('ambient slope',x==1,3*x*x*u*11**4+4*7*11**3==0,3*u!=-z3.Q(28,11))
