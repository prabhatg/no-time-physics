from z3 import Reals, SolverFor, sat, unsat

def query(name,conditions,expect):
    s=SolverFor('QF_NRA')
    s.add(*conditions)
    q=s.check()
    print(name,q)
    assert q==expect

a,b,c,d,E,D,rho,Q,T=Reals('Ai Af si sf E D rho Q T')
flow=[a>0,b>0,c>0,d>0,E>0,D>0,E*b==a,E*d==D*c]
query('transport',flow+[D*b*c!=a*d],unsat)
query('adiabatic',flow+[D==1,b*c<a*d],unsat)
# Instantaneous transfer of a homogeneous radiation reservoir to a thermal radiation bath.
# Same local scale factor before and after. Equilibrium s proportional to T^3.
query('entropy_release',flow+[E==1,rho==1,Q==15,T>0,T**4==rho+Q,c==1,d==T**3,D==8,
                              8*b*c==a*d],sat)
query('energy_mismatch',flow+[E==1,rho==1,Q==14,T>0,T**4==rho+Q,c==1,d==T**3,D==8],unsat)
# On an area-preserving shear-free strip a single coordinate can narrow by 100.
query('projected_width',[a==1,d==1,b==0,c==0,E>0,D>0,E*D==a*d-b*c,
                          100*E==1,D==100],sat)
