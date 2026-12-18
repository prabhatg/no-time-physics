# Beltrami (double-curl) operator on symmetric 3x3 tensors in Fourier space, q = |q| e_z.
# sigma_ij = eps_ikl eps_jmn q_k q_m A_ln is identically divergence free and gauge invariant under
# A -> A + q xi + xi q. The energy A.sigma is the linearized Einstein potential. Find its spectrum
# on the gauge-fixed (transverse) sector and which modes are positive.
import sympy as sp, itertools
q=sp.symbols('q',positive=True)
Q=[0,0,q]
eps=sp.LeviCivita
basis=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def mat(a,b):
    M=sp.zeros(3); M[a,b]=1; M[b,a]=1; return M if a!=b else M/2*2/ (2 if False else 1)
def unit(a,b):
    M=sp.zeros(3); M[a,b]+=1
    if a!=b: M[b,a]+=1
    return M
def CC(A):
    S=sp.zeros(3)
    for i,j,k,l,m,n in itertools.product(range(3),repeat=6):
        S[i,j]+=eps(i,k,l)*eps(j,m,n)*Q[k]*Q[m]*A[l,n]
    return S
xi=sp.symbols('x0:3')
G=sp.Matrix(3,3,lambda i,j: Q[i]*xi[j]+xi[i]*Q[j])
print('gauge invariance: CC(q xi + xi q) =',sp.simplify(CC(G)))
A=sp.Matrix(3,3,lambda i,j: sp.Symbol('a%d%d'%(min(i,j),max(i,j))))
S=CC(A); print('divergence q_i S_ij =',sp.simplify(sp.Matrix([sum(Q[i]*S[i,j] for i in range(3)) for j in range(3)]).T))
# quadratic form E = sum_ij A_ij S_ij on the transverse components a00,a11,a01 (gauge removes a02,a12,a22)
E=sp.expand(sum(A[i,j]*S[i,j] for i in range(3) for j in range(3)))
print('A.CC(A) =',sp.factor(E))
modes={'TT plus (a00=-a11)':{sp.Symbol('a00'):1,sp.Symbol('a11'):-1},
       'TT cross (a01)':{sp.Symbol('a01'):1},
       'transverse trace (a00=a11)':{sp.Symbol('a00'):1,sp.Symbol('a11'):1}}
for name,sub in modes.items():
    s={sym:sub.get(sym,0) for sym in E.free_symbols if sym!=q}
    nrm=sum(v*v*(1 if str(k) in('a00','a11') else 2) for k,v in sub.items())
    print(name,': energy per unit norm =',sp.simplify(E.subs(s)/nrm))
