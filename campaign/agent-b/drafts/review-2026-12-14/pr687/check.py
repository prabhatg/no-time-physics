from fractions import Fraction as Fr
import numpy as np
print("1. Obstruction from local.md four-block determinant d_ij = 1 + rs/4 + ir/4 + j[s+r(1-ts)^2]/4 + ijrs/16")
def d(i,j,r,s,t): return 1+Fr(r*s,4)+Fr(i*r,4)+j*(s+r*(1-t*s)**2)/4+Fr(i*j*r*s,16)
for t in [Fr(1,12),Fr(0)]:
    r,s=2,6
    pa=d(0,0,r,s,t)/d(1,0,r,s,t);pb=d(0,0,r,s,t)/d(0,1,r,s,t);pab=d(0,0,r,s,t)/d(1,1,r,s,t)
    print(f" t={t}: P(A ok)={pa}, P(B ok)={pb}, P(both ok)={pab}, P(both fail)={1-pa-pb+pab}")
print()
print("2. Direct check of d_ij against det(I+Delta) on an explicit order (r=2,s=6,i=j=1)")
def build(r,s,i,j):
    # groups: X (r), Y (s) above X, A (i) above X only, B (j) above X and Y; antichains within groups
    lab=['X']*r+['Y']*s+['A']*i+['B']*j;n=len(lab);C=np.zeros((n,n))
    above={'Y':'X','A':'X'}
    for a in range(n):
        for b in range(n):
            la,lb=lab[a],lab[b]
            if (la=='X' and lb in 'YAB') or (la=='Y' and lb=='B'): C[a,b]=1
    return C
for (i,j) in [(0,0),(1,0),(0,1),(1,1)]:
    C=build(2,6,i,j);t=1/12;n=len(C)
    K=0.5*C@np.linalg.inv(np.eye(n)+t*C);D=K-K.T
    print(f" i={i} j={j}: det={np.linalg.det(np.eye(n)+D):.10f}  formula={float(d(i,j,2,6,Fr(1,12))):.10f}")
print()
print("3. Entanglement in a conformally flat 2D metric: for a CFT, S = (c/3) log(L/eps) + (c/6)(sigma(x1)+sigma(x2))")
print("   so the same c fixes both the log slope and the shift with the endpoint conformal factor (Weyl rule).")
