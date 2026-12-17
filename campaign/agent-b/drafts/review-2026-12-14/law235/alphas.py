# Agent B: rewrite the LAW-0230 link potential tr S - 3 - det S in the dRGT basis e_n(K), K = I - S.
import sympy as sp
def e(n,M):
    lam=sp.symbols('lam')
    cp=sp.expand((sp.eye(4)+lam*M).det())
    return cp.coeff(lam,n)
k=sp.symbols('k0:16'); K=sp.Matrix(4,4,k)
S=sp.eye(4)-K
U=S.trace()-3-S.det()
diff=sp.expand(U-(-e(2,K)+e(3,K)-e(4,K)))
print("tr S - 3 - det S + e2(K) - e3(K) + e4(K) =",diff)
a3,a4=-1,1
print("so -(tr S - 3 - det S) = e2 + a3 e3 + a4 e4 with a3=%d, a4=%d"%(a3,a4))
print("decoupling-limit combinations 1+3a3 = %d, a3+4a4 = %d"%(1+3*a3,a3+4*a4))
