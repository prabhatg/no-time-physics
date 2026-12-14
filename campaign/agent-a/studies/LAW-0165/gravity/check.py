"""Exact identities, explicit counterexamples and an independent clock-history test."""
from fractions import Fraction as F
import sympy as sy
import z3 as z

count=0
def theorem(name,claim,*conditions):
    global count
    proof=z.SolverFor("QF_NRA")
    proof.add(*conditions,z.Not(claim))
    result=proof.check()
    assert result==z.unsat,(name,result)
    print(name,result)
    count+=1

c,l,w,t,x,y,u,a,b,d,f,h,k,p,q,r=z.Reals('c l w t x y u a b d f h k p q r')
# HT Hamiltonian density offset held at same T, fixed and translated sectors.
theorem('HT_shift',(l-c)+(x+c)==l+x)
theorem('HT_fixed_changes',l+x+c!=l+x,c!=0)
z0=sy.Symbol('z0')
C,A,B,D=sy.symbols('C A B D')
assert sy.diff(C+A*z0+B*z0**2+D*z0**3,z0)==A+2*B*z0+3*D*z0**2
theorem('HT_same_value_distinct_force',a+2*b*x+3*d*x*x!=p+2*b*x+3*d*x*x,x==0,a!=p)
# KP stress projection. Use positive spacetime weights w,t. x,y are diagonal potential stresses.
def proj(x,y):return (w+t)*x-(w*x+t*y)
theorem('KP_constant',proj(x+c,y+c)==proj(x,y),w>0,t>0)
theorem('KP_uniform_zero',proj(c,c)==0,w>0,t>0)
# First attempt swapped values but left weights fixed. Reproduce its failure.
assert 2*1*(1-0)!=(2+1)*(1-0)
print('REFUTED prior trial with swapped weights, x=1 y=0 w=2 t=1',2,3)
theorem('KP_contrast',proj(x,y)-((w+t)*y-(w*x+t*y))==(w+t)*(x-y),w>0,t>0)
theorem('KP_step_residual',proj(x,y)!=0,w>0,t>0,x!=y)
theorem('KP_exterior_sector',proj(x,y)+(w+t)*c!=proj(x,y),w>0,t>0,c!=0)
# σ(z)=z+z³. z=0 -> z=1 gives derivative 1 -> 4 for same finite Ω,r,μ.
assert 1+3*0**2!=1+3*1**2
print('KP nonlinear global control sigma-prime',1,4)
# Classically, k = 3/2. Use h=(dx/dV)^−1/V, h² = 3/2, p_x=h V p_V.
theorem('HT_momentum',2*(h*w*p)*(h*w*p)==3*w*w*p*p,2*h*h==3,w>0)
# p_T=l, f=Hvol, N>0. Positive V lets one divide by V.
theorem('HT_constraint',l+f==0,(l+f)*w==0,w>0)
theorem('HT_monotone',p*w>0,p>0,w>0)
# Schrödinger phase exp(-iCT/hbar); i hbar psi_dot=(H+C)psi.
theorem('HT_phase',-l+c==f+c,l+f==0)
theorem('HT_wrong_sign',-l-c!=f+c,l+f==0,c!=0)
# Boundary form evaluated on real and imaginary parts separately, Robin multiplier r real.
theorem('Robin',x*q-p*y==0,p==r*x,q==r*y)
theorem('domain_mismatch',x*q-p*y!=0,p==0,q==y,x!=0,y!=0)
# Probability that a two-frequency packet with amplitudes A,B has constructive interference
# differs from the mixture. State norm unchanged for orthogonal components.
theorem('coherence',(a+b)**2-(a*a+b*b)==2*a*b)
# Exact counterexample with matched initial/final V and H.
v=sy.Symbol('v')
Fs=[sy.Integer(1),1+(v-1)*(2-v)*(v-sy.Rational(23,15))/4]
hist=[]
for i,g in enumerate(Fs):
    assert g.subs(v,1)==g.subs(v,2)==1
    dt=sy.integrate(g,(v,1,2))
    volume=sy.integrate(v*g,(v,1,2))
    print('history',i,'proper',dt,'four-volume',volume,'H endpoints',sy.Rational(1,3)/g.subs(v,1),sy.Rational(1,6)/g.subs(v,2))
    hist.append((dt,volume))
def rat(r):return z.RealVal(str(r))
def evaluate(poly):
    return sum(rat(coef)*w**i[0] for i,coef in sy.Poly(poly,v).terms())
for i,g in enumerate(Fs):
    f0=evaluate(g)
    f1=evaluate(g.diff(v))
    theorem('FLRW_regular_'+str(i),z.And(f0>0,f0+w*f1>0,w*f1<2*f0),w>=1,w<=2)
assert hist[0][1]==hist[1][1]==F(3,2)
assert hist[0][0]-hist[1][0]==F(1,720)
print('verified difference at fixed frequency 720 cycles per time unit',720*(hist[0][0]-hist[1][0]),'cycle')
print('Z3 checks',count)
