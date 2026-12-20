"""SMT checks over exact reals. Fluxes may include a common unknown gain."""
from z3 import *
import itertools
counts=[0,0]
def check(label,conds,expect,watch=()):
    s=Solver();s.set(timeout=10000);s.add(*conds)
    a=s.check()
    assert str(a)==expect,(label,a,s.reason_unknown())
    counts[a==sat]+=1
    print(label,a,end='')
    if a==sat:
        m=s.model()
        assert all(is_true(m.eval(c,model_completion=True)) for c in conds)
        print(' verified',*(str(z)+'='+str(m.eval(z)) for z in watch),end='')
    print()
p,l,m,x,y,z,g,u,v,w,t=Reals('p l m x y z g u v w t')
tri=[p==x+y,l==x+z,m==y+z,x>=0,y>=0,z>=0,p>0]
check('identity',tri+[p+m-l!=2*y],'unsat')
check('positive null',tri+[p==0],'unsat')
check('signed invisible contact',[t==4,t*(t+2)*(t+4)!=0],'sat',[t])
check('no affine escape',[x==0,x-4*y==0,x+4*y!=0],'unsat')
# Measured deficits, true visible fluxes in display units. Allow rounding.
for name,P,L,M in [('reference',.789540543,.629660636,.550697460),
                   ('weak',.000149715,.000081688,.000068127),
                   ('matched',.784873459,.622131996,.551038934)]:
    cal=[g>=.98,g<=1.02]
    for a,b,c in [(p,u,P),(l,v,L),(m,w,M)]:
        cal += [a>=0,b>=0,b<=.003*g,a+b>=c-.002000002,a+b<=c+.002000002,a+b<=g]
    general=[p>0,x>=0,y>=0,x+y==p,x<=l,y<=m]
    exp='sat' if name=='weak' else 'unsat'
    check(name+' reciprocal rival',cal+tri+[y==.76404*p],exp,[p,l,m,y])
    check(name+' row rival',cal+general+[y==.76404*p],exp,[p,l,m,y])
    check(name+' ignore reverse ports',cal+[x+y==p,p>0,y==.76404*p],'sat',[p,y])
    check(name+' reciprocal split',cal+tri+[y>=.44*p,y<=.46*p],'sat',[p,l,m,y])
    if name=='weak':
        for j in [0,1]:
            check(name+' extreme '+str(j),cal+tri+[y==p*j],'sat',[p,l,m])
        continue
    for code,cond in [('upper',y>.46*p),('lower',y<.444*p)]:
        check(name+' '+code,cal+tri+[cond],'unsat')
    check(name+' no T upper',cal+general+[y>.71*p],'unsat')
    check(name+' circulation',cal+general+[y==.65*p],'sat',[p,l,m,y])
# Sharp scalar single-mass-generator counterexample with exact rational moments
# y=(m^2-4)/(m^2+4); F=.9, B=1. Lower and upper for C(4).
a=RealVal(4)/5;b=RealVal(16)/17
for r in [RealVal(9)/8,RealVal(103)/90]:
    cons=[x>=0,y>=0,z>=0,x+y+z==1,a*x+.9*y+b*z==.9,
          4*x/3+9*y/8+16*z/15==r]
    check('three-pole projection '+str(r),cons,'sat',[x,y,z])
# feasibility of the two endpoint reservoirs after subtracting interior atom
for line in open('dual.dat'):
    s,*r=line.split();q=RealVal(r[0])
    # Rounded scalar defect only. certify.py checks the full data.
    d=RealVal('0.000096995599509')
    # rho = 2ab*(1/16+(7/24)^2)*12*(m²-4)/(m²+12m+32)
    coeff=2*(RealVal(3)/5)*(RealVal(15)/17)*(RealVal(1)/16+RealVal(49)/576)*12
    check('interior mass '+s,[t>5,t<5.5,q*q*coeff*(t*t-4)==d*(t*t+12*t+32)],'sat',[t])
    check('endpoint only '+s,[x>=0,y>=0,x+y==1,0*x+0*y==d],'unsat')
print('totals',counts[0],'UNSAT',counts[1],'SAT')
