"""Exact instrument and word counts. No Monte Carlo trajectories."""
import sympy as s
import numpy as np
from fractions import Fraction as F
from collections import defaultdict
from csv import writer
from itertools import product
D=16
S=s.diag(*range(D));I=s.eye(D)
K=[s.zeros(D),s.zeros(D)]
for j in range(D):
    if j<=10:K[0][j+5,j]=1 if j<3 else s.Rational(3,5)
    if j>=3:K[1][j-3,j]=1 if j>10 else s.Rational(4,5)
dual=lambda X:sum((k.T*X*k for k in K),s.zeros(D))
H=K[1].T*K[1]
assert dual(I)==I and dual(S)==S+5*I-8*H
for h,k in enumerate(K):assert S*k-k*S==(5-8*h)*k
# Exact branch probabilities with denominator 25^n, using dynamic programming
with open('quantum.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['start','N','count','end','paths','probability','decimal','complete_if_trapped'])
    for start in range(D):
        X={(start,0):(1,1)}
        for n in range(1,129):
            Y=defaultdict(lambda:[0,0])
            for (i,c),(num,paths) in X.items():
                for h in [0,1]:
                    j=i+5-8*h
                    if 0<=j<16:
                        rate=(9,16)[h] if 3<=i<=10 else 25
                        v=Y[j,c+h]
                        v[0]+=num*rate;v[1]+=paths
            X=Y
            assert sum(t[0] for t in X.values())==25**n
            assert all(i-start==5*n-8*c for i,c in X)
            if n in [1,8,24,64,128]:
                for (j,c),(num,paths) in sorted(X.items()):
                    prob=F(num,25**n)
                    wr.writerow([start,n,c,j,paths,prob,float(prob),float(prob/2**c)])
                if n==64:
                    assert {c for j,c in X}==({39,40} if start<8 else {40,41})
                    prob={c:F(num,25**n) for (j,c),(num,paths) in X.items()}
                    if start in [0,15]:print('start',start,'counts',{x:float(y) for x,y in prob.items()},'survive',float(sum(v/2**c for c,v in prob.items())))
# Separate propagation of the Heisenberg effects for arbitrary coherent inputs
A=s.zeros(D);U=I;V=S
for n in range(1,65):
    A=dual(A)+H;V=dual(V)
    assert 8*A==5*n*I+S-V
for i in range(D):
    assert abs(A[i,i]-40)<=1
L=s.diag(*[i//8 for i in range(D)])
assert A==40*I+L-(V-s.diag(*[i%8 for i in range(D)]))/8
# Same click distributions for opposite branch phase; raw output interference
# requires coherent recombination of the corresponding stock + work states.
print('interference +,-',s.Rational(7,5)**2/2,s.Rational(1,5)**2/2)
# 16 x 16 stochastic kernel and eigenmode
T=s.zeros(D)
for k in K:
    for i,j in product(range(D),repeat=2):T[i,j]+=k[i,j]**2
stat,=(T-I).nullspace()
stat=stat/sum(stat)
assert all(v>0 for v in stat)
assert sum(stat[i]*H[i,i] for i in range(D))==s.Rational(5,8)
assert T**8!=T**16
omega=np.exp(2j*np.pi*np.arange(D)/8)
err=max(abs(np.array(T.T,dtype=float)@omega-omega*np.exp(2j*np.pi*5/8)))
assert err<1e-9
print('eigenmode error',float(err))
print('stationary law',stat.T)
# Relaxation with only conditional expectation balance: S fixed, coin H=1 with 5/8.
assert F(5,8)*8==5
from math import comb
mass=sum(F(comb(64,j)*5**j*3**(64-j),8**64) for j in [39,40,41])
print('weak balance interval coverage',float(mass),'all-high probability',F(5,8)**64)
# Uniform degeneracy closed reversible dynamics forces no layer switching.
# At each residue the graph is triangular, only one perfect matching exists.
with open('unitary.csv','w') as out:
    w=writer(out,lineterminator='\n');w.writerow(['residue','output_residue','permutations','H_both'])
    for r in range(8):
        pairs=[p for p in [(0,1),(1,0)] if all((r+5)%8+8*p[z]-r-8*z in (5,-3) for z in [0,1])]
        assert pairs==[(0,1)]
        w.writerow([r,(r+5)%8,len(pairs),int(r>=3)])
