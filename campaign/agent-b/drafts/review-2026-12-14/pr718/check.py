from fractions import Fraction as F
import numpy as np, sympy as sp
print("== 1. Junction ratio, L=0, s=1, flat phases: R = a(a+2b)^3/[b(2a+b)^3], a=1/(2L+3), b=1/(2L+1)")
for L in (0,1,2,8):
    a=F(1,2*L+3); b=F(1,2*L+1); R=a*(a+2*b)**3/(b*(2*a+b)**3); print(f" L={L}: R={R} = {float(R):.6f}")
print(" A: 343/375 at L=0")
print("== 2. First quantum correction: A's table against 12(2d+1) at trace power 6d+3")
for d,pw,c in ((0,3,12),(1,9,36),(2,15,60),(4,27,108),(8,51,204)):
    print(f" d={d}: power {pw} vs 6d+3={6*d+3}; coefficient {c} vs 12(2d+1)={12*(2*d+1)}")
print("== 3. Zero mode of the 9-3-9 layered order under A's smeared symmetric operator (mu = 1/16)")
def witness(a,b,n):
    w=[]
    for t in (a,b,a): w.extend(range(len(w)+t-1,len(w)-1,-1))
    return [j+n-len(w) for j in w]+list(reversed(range(n-len(w))))
def M(p,mu):
    n=len(p); A=sp.zeros(n,n)
    for j in range(n):
        A[j,j]=-sp.Rational(1,2)-mu
        for i in range(j):
            if p[i]<p[j]:
                k=sum(p[i]<p[h]<p[j] for h in range(i+1,j))
                A[i,j]=A[j,i]=sp.Rational(1,2**(k+2))*(1-2*k+k*(k-1)//2)
    return A
p=witness(9,3,21); A=M(p,sp.Rational(1,16)); v=sp.Matrix([1]*9+[0]*3+[-1]*9)
print(" A v == 0:",(A*v).is_zero_matrix," det:",A.det()," retarded part (lower triangle + diagonal) det:",sp.prod([A[i,i] for i in range(21)]))
print("== 4. Species scaling, owned correction: 1/(4G) = N a1 / l^2, so at fixed G, l grows as sqrt(N)")
base={'A halo':17.9,'B halo':21.2,'A escape':24.6,'B escape':29.2}
for N in (1,100,120):
    f=N**(-4/11); print(f" N={N}: l_P/l = {3.398/np.sqrt(N):.3f} to {4.292/np.sqrt(N):.3f}; mass limits "+", ".join(f"{k} {v*f:.2f} GeV" for k,v in base.items()))
