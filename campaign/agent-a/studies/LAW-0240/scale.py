"""Exact local identifiability for linearized log responses, distinguish nuisance parameters."""
import sympy as s
# Data: count, heat density in reference units, heat per mass, gravitational response,
# flux reading, time, spatial arm. Columns: log L, common offset, log nu, log eff,
# log coupling, log total incident power, log absorption, log arm.
A=s.Matrix([[4,0,1,1,0,0,0,0], [0,0,1,0,0,0,0,0],
            [0,0,1,0,0,0,1,0], [0,0,0,0,1,1,0,0],
            [0,0,0,0,0,1,0,0], [1,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,1]])
for ix,expect in [([0,3],2),([0,1,2,3],4),([0,1,2,3,4],5),(list(range(7)),7)]:
    J=A[ix,:]
    assert (J.T*J).rank()==expect
    print('rows',ix,'rank',expect)
assert A[:4,:]*s.Matrix([1,0,0,-4,0,0,0,0])==s.zeros(4,1)
assert A[:4,:]*s.Matrix([0,0,0,0,1,-1,0,0])==s.zeros(4,1)
assert A*s.eye(8)[:,1]==s.zeros(7,1)
# Conservative global regraduation of all standards, not a stretching relative to them
scale,length,mass,rho,count,H,Q,G,gap,T,R,M=s.symbols('a L m R N H Q G E t D M',positive=True)
obs=[rho*length**4, H*length, mass*length, G*mass**2, gap*T, gap/mass, R/(M**2*H**2),
     mass**2*Q**3/(M**2*H**3), H**4/rho]
tr={length:scale*length,T:scale*T,G:scale**2*G,rho:rho/scale**4,R:R/scale**4,
    mass:mass/scale,H:H/scale,M:M/scale,gap:gap/scale,Q:Q/scale}
for y in obs:assert s.simplify(y.xreplace(tr)-y)==0
print('nine scale scores vanish by substitution')
# The hidden-field substitution is a different invariance at unchanged units
K,V,F,b=s.symbols('K V F b',positive=True)
assert s.simplify(K/b*(V+F+(b-1)*(V+F))-K*(V+F))==0
print('dimensionless flux copy family exact for b>=1')
