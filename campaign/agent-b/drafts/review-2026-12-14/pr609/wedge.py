import itertools, numpy as np, sympy as sp
from sympy.combinatorics import Permutation
idx=list(itertools.combinations(range(4),2))
def eps(p,q):
    perm=list(p)+list(q)
    if len(set(perm))<4: return 0
    return Permutation(perm).signature()
W=sp.Matrix(6,6,lambda i,j: eps(idx[i],idx[j]))
th=sp.diag(*[(-1 if 3 in p else 1) for p in idx])
for name,M in [('wedge pairing',W),('reflected wedge eps(theta a, b)',th*W),('sym part of reflected',(th*W+(th*W).T)/2)]:
    Ms=(M+M.T)/2
    ev=[float(e) for e in Ms.eigenvals(multiple=True)]
    print(name,'symmetric?',M==M.T,'eigs',sorted(ev))
# self-dual subspace: beta12=beta34, beta13=-beta24, beta14=beta23
SD=sp.Matrix([[1,0,0,0,0,1],[0,1,0,0,-1,0],[0,0,1,1,0,0]]).T  # columns in basis idx order (01,02,03,12,13,23)
print(idx)
print('restricted wedge on self-dual', (SD.T*W*SD))
ASD=sp.Matrix([[1,0,0,0,0,-1],[0,1,0,0,1,0],[0,0,1,-1,0,0]]).T
print('restricted wedge on anti-self-dual', (ASD.T*W*ASD))
R=th*W
print('reflected form on SD', (SD.T*R*SD), ' on ASD', (ASD.T*R*ASD))
print('theta maps SD to', [ (th*SD[:,k]).T for k in range(3)])
