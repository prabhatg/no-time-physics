"""Independent HUST shape test (conditional) and scalar coupling scales."""
import math
import z3
L=52.324661432
for label,x in [('loglog',math.log(L/50)/math.log(2)),('log vs inverse range',(1/50-1/L)/(1/50-1/100))]:
    B=.7*(.026/.7)**x
    print('HUST W-W upper envelope',label,f'{B:.6f}')
    assert 1/3<B<.7
print('HUST W-W linear envelope',f'{.7+(.026-.7)*(L-50)/50:.6f}')
# A point estimate at 100 um and a shape diagnostic, not the unknown kernel.
print('Tan 100 um approximate standardized best fit',f'{-.004*1.96/.023:.6f}')
print('least negative with rounding',f'{-.0035*1.96/.024:.6f}')
def ray(l):
    v=[math.exp(-x/l) for x in (210,230,295,1095)]
    return [x/math.hypot(*v) for x in v]
dist=math.dist(ray(L),ray(100))
print('equal-error pure exponential unit-vector displacement',f'{dist:.6f}')
assert dist<.4
# z <= -.28 + 2*.4 by Cauchy-Schwarz under the stated conditions.
z,B,u=z3.Reals('z B u')
s=z3.SolverFor('QF_NRA')
s.add(z<=-.28+z3.RealVal(2)*.4,0<B,B<=.70,3*B*u==1.96+z3.If(z>=0,z,-z))
s.push()
s.add(u*z-u*u/2>=0)
print('under assumed shape and endpoint, nonnegative HUST log LR?',s.check())
assert s.check()==z3.unsat
s.pop()
for k in [-1,1]:
    t=z3.SolverFor('QF_NRA')
    t.add(B==.56,3*B*u==1.96+z3.If(z>=0,z,-z),z==k,k*(u*z-u*u/2)>0)
    print('endpoint alone with signed z',k,'same log LR sign possible?',t.check())
    assert t.check()==z3.sat
M=2.435e18
m=.938272
f=math.sqrt(m*M)
g=m/(math.sqrt(6)*M)
q=g*f*1e3  # MeV
for label,x in [('g_S',g),('g_S*f_a MeV',q),('ratio to CKM estimate',q/1e-18),
                ('theta required at 8.32 MeV',q/8.32),
                ('two-flavor LO minimal theta, sigma_piN=59.1 MeV',q/(.25*59.1)),
                ('theta-only alpha at 1e-10, 8.32 MeV',(8.32e-10/q)**2/3)]:
    print(label,f'{x:.7g}')
assert q/(.25*59.1)>1e-8
