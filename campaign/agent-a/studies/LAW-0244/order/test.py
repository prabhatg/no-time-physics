from fractions import Fraction as F
from math import exp, log, pi, floor
from itertools import combinations,product
from scipy.integrate import quad
import z3 as z

def check(label,expect,*conds):
    s=z.Solver()
    s.add(*conds)
    result=s.check()
    print(label,result)
    assert result==expect
    return s.model() if result==z.sat else None

# The pulse gate uses prior bracket values. Exact echo geometry in rational units.
L=[F(12)-7*F(i,20)+2*F(j,4) for i,j in product([-1,1],repeat=2)]
bonds=[F(3)-28*F(i,14)+3*F(i,4) for i in [-1,1]]
u=z.Real('count')
for rate in [10000,13000]:
    times=[F(n,10**11)*rate for n in [62092127384,62092127385]]
    print('turn',rate,*[float(t) for t in times])
    for tag,ls in [('outer',L),('inner',bonds)]:
        lens=sorted(ls)
        diffs=[a*2*rate/1000 for a in lens]
        print(tag,rate,*[str(d) for d in diffs])
        check(tag+' overlap',z.unsat,
              z.Or(*[z.And(u<=a+2,u>=b-2) for a,b in combinations(diffs,2)]))
        for diff in diffs:
            # Direct enumeration of selected offsets and phases checks the bound.
            for d,p,q in product([F(0),F(1,300),F(13,600)],range(19),range(19)):
                err=floor(rate*d+diff+F(p,19))-floor(rate*d+F(q,19))-diff
                assert abs(err)<2
d=z.Real('port')
m=check('long short same',z.sat,d>=0,2*min(L)/1000+d==z.RealVal(str(2*max(L)/1000)))
print('missing short path delay',m[d])
# Universal nonnegative first-gap responses with a free stiffness or residue scale.
t=F(1,2)
r,s=F(1,4),F(3,4)
b,c,A,B=z.Reals('b c A B')
one=[t**j for j in range(5)]
two=[b+j*c+A*r**j+B*s**j for j in range(5)]
cond=[A>0,B>0]+[two[j]==one[j] for j in range(4)]
m=check('four match',z.sat,*cond)
check('fifth match',z.unsat,*cond,two[4]==one[4])
bf,cf,af,ag=[m[x].as_fraction() for x in [b,c,A,B]]
print('rival affine and amplitudes',bf,cf,af,ag)
alt=[bf+j*cf+af*r**j+ag*s**j for j in range(5)]
def Q(raw,y):
    M=[raw[j+2]-2*raw[j+1]+raw[j] for j in range(3)]
    return M[2]-2*y*M[1]+y*y*M[0]
for j in range(5):
    print('gap',j,one[j],alt[j])
assert one[:4]==alt[:4] and Q(alt,t)==F(1,64) and Q(one,t)==0
assert Q([F(2)+F(j,3) for j in range(5)],t)==0
# Errors per reading independent bounded intervals. Same candidate z for both.
e=F(1,2000)
errors=z.Reals('n0 n1 n2 n3 n4')
check('noise extreme',z.unsat,*[z.Abs(a)<=e for a in errors],z.Abs(Q(errors,t))>9*e)
check('noisy tie',z.unsat,*[z.Abs(a)<=2*e for a in errors],Q(errors,t)==F(1,64))
# At five points an unconstrained quadratic background might still be exposed.
# Force third differences are then a positive mixture with two known moments.
p=z.Real('q')
new=[two[j]+p*j*j for j in range(5)]
w=check('quadratic rescue',z.sat,A>0,B>0,*[new[j]==one[j] for j in range(5)])
e0,e1,e2,a0,a1=[w[x].as_fraction() for x in [b,c,p,A,B]]
print('quadratic coefficients and amplitudes',e0,e1,e2,a0,a1)
assert all(e0+e1*j+e2*j*j+a0*r**j+a1*s**j==one[j] for j in range(5))
assert e0+5*e1+25*e2+a0*r**5+a1*s**5!=t**5

C=299792458
lam=36.3296113e-6
step=lam*log(2)
nu=C/(2*pi*lam)
print('step um, two way fs, line THz',*(f'{x:.9g}' for x in [step*1e6,2*step/C*1e15,nu/1e12]))
for rate in [100e12,120e12]:
    for K in [1,1000]:
        N=2*step/C*rate*K
        eps=pi*(nu/rate)*((N+2)*1e-4+2)/K
        dz=.5*(exp(eps)-1)
        print('THz,round trips,marks,dx,dz',rate*1e-12,K,*(f'{x:.8g}' for x in [N,eps,dz]))
        if K==1000: assert dz<.0001
# Arbitrary finite slabs. Inverse response convexity at three decay factors.
for R,T,U in [(1,1,1),(.1,.25,2),(2,1,10)]:
    def response(x):
        q=-log(float(x))
        def integ(T):
            val=quad(lambda v:exp(-q*v),0,T)[0]/T
            assert abs(val-(1-exp(-q*T))/(q*T))<1e-13
            return val
        return float(x)**R*integ(T)*integ(U)
    increase=response(t)*(float(af)/response(r)+float(ag)/response(s))
    print('slab R T U total relative',R,T,U,f'{increase:.9g}')
    assert increase>1
# Observation graph independent of the units assigned to each node.
edges=list(combinations(range(4),2))
scales=[1,3,7,13]
y=z.Reals('y0 y1 y2 y3')
trees=connected=0
for mask in range(64):
    E=[e for i,e in enumerate(edges) if mask>>i & 1]
    comp={0}
    for _ in range(3):
        for a,b in E:
            if a in comp or b in comp:comp.update([a,b])
    full=len(comp)==4
    connected+=full
    trees+=full and len(E)==3
    S=z.Solver()
    S.add(y[0]==1,*[q>0 for q in y],z.Or(*[q!=p for q,p in zip(y,scales)]))
    S.add(*[scales[a]*y[b]==scales[b]*y[a] for a,b in E])
    ok=S.check()
    assert ok==(z.unsat if full else z.sat)
    print('mask',mask,ok)
    if not full:
        g=[1 if i in comp else 2 for i in range(4)]
        assert all(g[a]==g[b] for a,b in E) and max(g)>g[0]
print('connected/minimal',connected,trees)
assert trees==16 and connected==38
