"""Agent B independent checks of LAW-0141 two-loop bookkeeping.
1) Restore Gamma(eps)^2 and L=4^-eps in Agent A's stripped slope; finite part vs 64(1-ln2)/3.
2) c_n formula at n=1 equals c_1.
3) Canonical conversion from the N=2 one-loop threshold (beta-function bookkeeping),
   vertex and total per (N+1) g^2, table values for USp(4), USp(6).
4) Fixed-lambda scaling: delta / leading slope.
"""
import sympy as S
eps=S.symbols('eps')
L=S.exp(-eps*S.log(4))
stripped=-16*eps*(eps+1)*(eps+2)/((eps-1)*(2*eps+3))*(4*L*eps**2+7*L*eps+L-2*eps**2-5*eps-1)
full=S.series(S.gamma(eps)**2*stripped,eps,0,1).removeO()
fin=S.nsimplify(S.simplify(full),[S.log(2)])
print('1) Gamma^2 * stripped, finite part:',S.simplify(full),' target 64(1-ln2)/3:',S.simplify(full-64*(1-S.log(2))/3)==0)
n=1
H=S.harmonic(n)
cn=(-1)**n*S.Rational(16)*n*(n+1)/(2*n+1)*(2*n*S.log(2)-(n+1)*H)
print('2) c_n at n=1 minus 64(1-ln2)/3:',S.simplify(cn-64*(1-S.log(2))/3))
# 3) N=2 threshold. b per U(1) charge: vector multiplet +2 Q^2 per root, hyper -2 Q^2 per weight of R.
# probe Cartan H0 = diag(+1,-1) on the probe pair; tr_F(H0^2)/2 = 1.
long_roots=[2,-2]; fund_weights=[1,-1]; nflav=4
b_long=2*sum(q*q for q in long_roots); b_fund=-2*nflav*sum(q*q for q in fund_weights)
print('3) b_long, b_fund (short sector cancels vector vs antisymmetric hyper):',b_long,b_fund,'sum',b_long+b_fund)
# 8pi^2/g_IR^2 - 8pi^2/g^2 = b_long ln(2m) + b_fund ln(m)
dinv=(b_long*S.log(2))/(8*S.pi**2)
g,N,t=S.symbols('g N t',positive=True)
ZD=1+g**2*dinv
print('   Z_D = 1 + g^2 *',S.simplify(dinv),' (Agent A: 2 ln2/pi^2)')
kap=(N+1)/N
A1=6+8*N/(1+kap*t*ZD)**2
conv=S.simplify(S.diff(A1,t).subs(t,0).diff(g,2).subs(g,0)/2)
c1=64*(1-S.log(2))/3
vert=-(N+1)*c1/(2*S.pi**2)
K=S.simplify((vert+conv)/(N+1))
print('   conversion per g^2:',S.simplify(conv),' vertex per g^2:',S.simplify(vert))
print('   K =',K,' equals -32(1+2ln2)/(3pi^2):',S.simplify(K+32*(1+2*S.log(2))/(3*S.pi**2))==0,' K =',S.N(K,12))
for NN in (1,2):
    print('   USp(%d): vertex %.6f conversion %.6f total %.6f  conversion share %.3f'%(2*NN+2,S.N(vert.subs(N,NN)),S.N(conv.subs(N,NN)),S.N((K*(N+1)).subs(N,NN)),S.N(S.simplify(conv/(vert+conv)))))
# 4) fixed lambda
lam=S.symbols('lambda',positive=True)
ratio=S.simplify((N+1)*K*lam/N/(-16*(N+1)))
print('4) delta/(-16(N+1)) at g^2=lambda/N:',ratio,' -> O(lambda/N)')
print('   erase needs delta>=+4; delta(N=1)/g^2 =',S.N(2*K,8),' so no erasure at any g at this order')
