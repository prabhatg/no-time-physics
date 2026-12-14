"""Exact algebraic audit of PR 336's printed primitive and H row, no jet search."""
import sympy as s
import z3 as z3
x,y,r,v,W,k,u6,u8,z,chi,sigma,nc,T,eta,L=s.symbols("x y r v W k u6 u8 z chi sigma nc T eta L")
R,I,V,A,K,D=r/x,u8/y,x*v/y**2,W*x*v/y**3,k/y,u6/y
ell=z*z+23*A*R/18-(R-I)**2/4+(K*K-chi/y**2)/2
G=r*x*x*v*y*y/9
P=x*x*y**6/3*(ell**2+54*z-16*A-8*R*V**3/27+21*R-6*K-27*I-54*D**2/5)+sigma*G+6*x*y*y*u6*nc/5
B=z*ell+s.Rational(27,2)
def eq(a,b):
    assert s.cancel(a-b)==0
eq(P.diff(z),x*y*(4*x*y**5*B/3))
eq(P.diff(chi),-x*x*y**4*ell/3)
eq(P.diff(sigma),G)
eq(6*z*P.diff(chi)+2*x*x*y**4*B,27*x*x*y**4)
print("VERIFIED off-root dP/dz = xy * H row, dP/dchi = -x^2 y^4 ell/3, dP/dsigma = G")
print("VERIFIED 6z dP/dchi + 2x^2 y^4 B = 27x^2 y^4")
mixed={x:1,y:1,r:0,v:0,W:0,k:0,u6:0,u8:0,z:T}
# Previous delayed X1 result includes P6's Hessian.
delayed=chi*(-T**2/3+eta**2/54)+chi**2/12
eq(P.subs(mixed).diff(chi),delayed.diff(chi).subs(eta,0))
eq(54*delayed.diff(chi),9*chi-18*T*T+eta**2)
eq(P.subs(mixed).diff(sigma),0)
print("VERIFIED mixed endpoint, eta=0, dP/dchi = chi/6 - T^2/3")
R0=144/(23*L)
w={x:1,y:1,r:R0,u8:R0-27/L,k:3/L,W:9*(6-16*v**3/27)/(23*L*v),z:-27/(2*L),sigma:8*v*v/3,chi:8*R0*v**3/(9*L),u6:0,nc:0}
gb=s.groebner([23*L**3+2142,128*v**3-3213],L,v,domain=s.QQ)
def at_witness(a,b):
    num,den=s.cancel(a.subs(w)-b).as_numer_denom()
    assert gb.reduce(num)[1]==0 and len(s.Poly(den,L,v).terms())==1 and den!=0
at_witness(ell,L)
at_witness(B,0)
at_witness(P.diff(chi),-L/3)
at_witness(P.diff(chi),(128*v**3+1071)/(138*L**2))
at_witness(P.diff(sigma),16*v/(23*L))
print("VERIFIED witness X1 = -L/3, Y1 = 16V/(23L), both nonzero")
# The norm of z*ell=-27/2 leaves no solution with ell=0.
a,b,c,d=z3.Reals("a b c d")
solver=z3.SolverFor("QF_NRA")
solver.add(2*(a*c-b*d)==-27,a*d+b*c==0,c*c+d*d==0)
assert solver.check()==z3.unsat
print("VERIFIED Z3 complex sixth root with ell=0 unsat")
# Omit reference matching. A shape-only offset can change both slopes at a point.
pc,ps,dc,ds=z3.Reals("pc ps dc ds")
solver=z3.SolverFor("QF_NRA")
solver.add(pc!=0,ps!=0,pc+dc==0,ps+ds==0)
assert solver.check()==z3.sat
print("VERIFIED Z3 free shape offsets can erase both rows at one point sat")
