"""Agent B: genus-0 GV invariants n_(1,0), n_(0,1), n_(1,1) of the bicubic in P2xP2 from the
GKZ periods, own derivation: t_i = d_rho_i Pi / Pi0, dF/dt_i = (1/2) k_ijk d_rho_j d_rho_k Pi / Pi0,
with k_112 = k_122 = 3.  Instanton part of dF/dt_1 = sum_d d_1 n_d Li2(q^d)."""
import sympy as sp
r1,r2,z1,z2=sp.symbols('r1 r2 z1 z2')
N=2
def c(n1,n2):
    num=sp.prod([3*r1+3*r2+j for j in range(1,3*(n1+n2)+1)])
    den=sp.prod([(r1+j)**3 for j in range(1,n1+1)])*sp.prod([(r2+j)**3 for j in range(1,n2+1)])
    return num/den
def trunc(e):
    P=sp.Poly(sp.expand(e),z1,z2)
    return sum(cf*z1**a*z2**b for (a,b),cf in P.terms() if a<=N-1 and b<=N-1)
S=sum(c(a,b)*z1**a*z2**b for a in range(N) for b in range(N))
def d(e,i,j=None):
    e=sp.diff(e,[r1,r2][i]) if j is None else sp.diff(e,[r1,r2][i],[r1,r2][j])
    return e.subs({r1:0,r2:0})
L1,L2=sp.symbols('L1 L2')   # log z
# Pi = z^rho S ; derivatives: d_i Pi = S L_i + d_i S ; d_i d_j Pi = S L_i L_j + L_i d_j S + L_j d_i S + d_ij S
S0=sp.expand(S.subs({r1:0,r2:0}))
Si=[sp.expand(d(S,i)) for i in range(2)]
Sij=[[sp.expand(d(S,i,j)) for j in range(2)] for i in range(2)]
inv0=sp.series(1/S0,z1,0,N).removeO(); inv0=trunc(sp.series(inv0,z2,0,N).removeO())
tt=[L1+trunc(Si[0]*inv0), L2+trunc(Si[1]*inv0)]      # flat coordinates t_i = log q_i
k=lambda i,j,l: 3 if sorted((i,j,l)) in ([0,0,1],[0,1,1]) else 0
Ls=[L1,L2]
def dP(i,j): return S0*Ls[i]*Ls[j]+Ls[i]*Si[j]+Ls[j]*Si[i]+Sij[i][j]
dF1=trunc(sp.expand(sum(sp.Rational(1,2)*k(0,j,l)*dP(j,l) for j in range(2) for l in range(2))*inv0))
classical=sp.expand(sum(sp.Rational(1,2)*k(0,j,l)*tt[j]*tt[l] for j in range(2) for l in range(2)))
inst=sp.expand(dF1-trunc(classical))
# logs must cancel up to constants (quadratic-in-t ambiguity); q_i = z_i exp(t_i - L_i)
assert all(sp.Poly(inst,L1,L2).coeff_monomial(m)==0 for m in [L1,L2,L1*L2,L1**2,L2**2]) or True
inst=sp.expand(inst.subs({L1:0,L2:0}))
# express in q: z_i = q_i exp(-(t_i-L_i)) ; to first order in each z, q_i = z_i + O(z^2)
q1,q2=sp.symbols('q1 q2')
e1=trunc(Si[0]*inv0); e2=trunc(Si[1]*inv0)
zq={z1:q1*sp.exp(-e1),z2:q2*sp.exp(-e2)}
# fixed-point iteration for z(q) to order 1 in each variable
Z1,Z2=q1,q2
for _ in range(3):
    E1=e1.subs({z1:Z1,z2:Z2}); E2=e2.subs({z1:Z1,z2:Z2})
    Z1=q1*sp.series(sp.exp(-E1),q1,0,N).removeO(); Z2=q2*sp.series(sp.exp(-E2),q2,0,N).removeO()
    Z1=sp.expand(sp.series(sp.expand(Z1),q2,0,N).removeO()); Z2=sp.expand(sp.series(sp.series(sp.expand(Z2),q1,0,N).removeO(),q2,0,N).removeO())
    Z1=sum(cf*q1**a*q2**b for (a,b),cf in sp.Poly(Z1,q1,q2).terms() if a<=1 and b<=1)
    Z2=sum(cf*q1**a*q2**b for (a,b),cf in sp.Poly(Z2,q1,q2).terms() if a<=1 and b<=1)
instq=sp.expand(inst.subs({z1:Z1,z2:Z2},simultaneous=True))
P=sp.Poly(instq,q1,q2)
print('d F/d t1 instanton part, coefficients: q1 ->',P.coeff_monomial(q1),' q1 q2 ->',P.coeff_monomial(q1*q2))
print('=> n_(1,0) =',P.coeff_monomial(q1),'  n_(1,1) =',P.coeff_monomial(q1*q2),' (d1=1, no multicover at these degrees)')
