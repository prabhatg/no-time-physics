import numpy as np, sympy as sp, itertools
def order(p):
    n=len(p);C=np.zeros((n,n),int)
    for i in range(n):
        for j in range(i+1,n):
            if p[i]<p[j]: C[i,j]=1
    return C
A=order((1,3,5,0,2,4));B=order((1,3,4,0,5,2))
def hist(C):
    I=C@C;return sorted(I[C>0].tolist())
def chains(C):
    n=len(C);P=[n];M=C.copy();
    while M.sum()>0: P.append(int(M.sum()));M=M@C
    return P
print("1. Six-event pair")
print(" comparable pairs",A.sum(),B.sum()," interval interiors A",hist(A)," B",hist(B))
print(" degree lists A",sorted(zip(A.sum(0),A.sum(1)))," B",sorted(zip(B.sum(0),B.sum(1))))
print(" chain counts by length A",chains(A)," B",chains(B))
t=sp.symbols('t')
def gam(C):
    Cs=sp.Matrix(C);K=Cs*(sp.eye(6)+t*Cs).inv()/2;D=K-K.T
    return sp.factor(sp.det(sp.eye(6)+D))
dA,dB=gam(A),gam(B)
print(" det(I+Delta) A:",sp.expand(dA*64)," /64;  B:",sp.expand(dB*16),"/16")
for tv in [sp.Rational(1,12),1]:
    a=float(dA.subs(t,tv));b=float(dB.subs(t,tv))
    print(f" t={tv}: P(B) under exp(-Gamma) = {a/(a+b):.10f}, shift {a/(a+b)-.5:+.10f}, |log dA-log dB|/12 = {abs(np.log(a)-np.log(b))/12:.8f}")
print()
print("2. Antichain refinement: transmission difference 1/2 (h t)^4, ratio for doubled mass =",(2**2)**4)
print()
print("3. In 2D the Einstein-Hilbert term is topological (Gauss-Bonnet), so the local BD action on flat 2D diamonds")
print("   is boundary-dominated; random 2D permutation orders are all flat, so an interval-only fit has little to explain.")
print("   The 2D induced action of a c=1 field is Polyakov's nonlocal term, (c/96 pi) int R box^-1 R, i.e. Liouville (c/24 pi) int (d sigma)^2 for g=e^{2 sigma} eta.")
