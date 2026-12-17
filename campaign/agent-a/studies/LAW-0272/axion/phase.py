"""Signed anomaly checks and cold inputs. GeV units unless marked."""
from itertools import product
from z3 import Ints, Or, Solver, sat, unsat
from flint import arb as A, ctx

U,V,Q,R = Ints("U V Q R")
u, q = U+V,Q+R
C, W, Y = 1+u+2*q,1+3*q,5+8*u+q
s = Solver()
s.add(*(Or(x==1,x==-1) for x in (U,V,Q,R)))
# QCD and weak unit instantons respect pi rotation of integer phases.
s.push()
s.add(Or((-2*C)%2 != 0,(-2*W)%2 != 0))
assert s.check()==unsat
s.pop()
s.add(3*W+Y==8*C,C!=0)
ans=[]
while s.check()==sat:
    model=s.model()
    row=tuple(model.eval(x).as_long() for x in (U,V,Q,R,C,W,Y))
    ans.append(row)
    s.add(Or(*(x!=k for x,k in zip((U,V,Q,R),row))))
assert s.check()==unsat
assert set(ans)=={(a,b,c,-c,1+a+b,1,5+8*(a+b)) for a,b,c in product((-1,1),repeat=3)}
target=[r for r in ans if r[-3:]==(1,1,5)]
assert len(target)==4 and all(a==-b and c==-d for a,b,c,d,*_ in target)
print('E/N only signed C',sorted(set(r[-3] for r in ans)),'labelings',len(ans))
print('common C W Y',target[0][-3:],'labelings',len(target),'QCD and weak parity pass')

ctx.prec=180
def show(label,*values):
    print(label,*(x.str(11) for x in values))
pi=A.pi()
M=A('2.435e18')
f=(A('.938272')*M).sqrt()
chi=A('.0755')**4
for walls in (1,3):
    fa=f/walls
    m=chi.sqrt()/fa
    g=(A(8)/3-A('1.92'))/(2*pi*A('137.036')*fa)
    show('walls=%d fa m_meV g_gamma'%(walls),fa,m*10**12,g)
    if walls==1:
        show('g_gamma subtraction endpoints',*((A(8)/3-A(x))/(2*pi*A('137.036')*fa) for x in ('1.96','1.88')))
        show('BabyIAXO and IAXO reference/target, |g_ap|, m/15meV',A('1.5e-11')/g,A('5e-12')/g,A('.47')*A('.938272')/fa,m*10**12/15)
H=A('1555848.307')**2/(A(3).sqrt()*M)
a=A('.002030978105')
show('H drift_to_noise a_over_H from_rest_ratio',H,2*pi*a/H,a/H,2*pi*a/H*(1-(1-(-A(3)).exp())/3))
# Leading log global string with core cutoff m_r and illustrative IR/core log of 60.
rad=A('9059.320649')
show('global string Gmu/log, Gmu(log=60), wall tension GeV^3',f*f/(8*M*M),60*f*f/(8*M*M),8*chi.sqrt()*f)
m=chi.sqrt()/f
B=4/(A(6).sqrt()*M)
E=A('2992.8911105')
# Matched pairs cancel the nonpolynomial invariant at one loop.
ratio=2*B*(2*E+A(0,'19817.319'))/(rad*chi.sqrt())
assert abs(ratio)<A('7e-16')
d=m*m*rad*rad*(1-ratio**2)
t=m*m+rad*rad
light=(2*d/(t+(t*t-4*d).sqrt())).sqrt()
show('mix light_meV range_um',ratio,light*10**12,A('197.32698e-12')/light)
assert abs(A('197.32698e-12')/light-A('52.32466143'))<A('1e-8')
J=chi*(1-ratio**2)*A('1e-10')/(B*f)
show('J_theta GeV^4 d_n at theta=1e-10 e cm, J_neutron GeV^4',J,A('.00152')*A('1e-10')*A('1e-13'),J*A('1.8')/A('1.52'))
show('GW f^4 prefactor ratio only',(f/A('1e14'))**4)
