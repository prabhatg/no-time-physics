# Parallel-D3 (N=4 vector multiplet) one-loop vs Born-Infeld with an effective tension
import sympy as sp
S,P,X,eps,k,u2,u4=sp.symbols('S P X epsilon kappa U2 U4')
UBI=-(1/k)*sp.sqrt(1-2*k*S-k**2*P**2)
ser=sp.series(UBI.subs({S:eps**2*S,P:eps**2*P}),eps,0,9).removeO()
for deg in (4,6,8):
    p=sp.Poly(sp.expand(ser.coeff(eps,deg)),S,P); print('BI degree',deg,dict(zip(p.monoms(),p.coeffs())))
# one-loop vector multiplet, tree nonlinearity decoupled: U = S + 4U2(S^2+P^2) + 8U4(S^2+P^2)^2
def idx(U):
    US=sp.diff(U,S); USS=sp.diff(U,S,2); UPP=sp.diff(U,P,2); sub={S:-X/2,P:0}
    return (US/(US-X*USS)).subs(sub),(1+X*UPP/US).subs(sub),(U/(U+X*US)).subs(sub)
U=S+eps*(4*u2*(S**2+P**2)+8*u4*(S**2+P**2)**2)
ny,nz,nn=idx(U)
print('vecmult first-loop gap n_z^2-n_y^2:',sp.factor(sp.series(sp.diff(nz-ny,eps).subs(eps,0),X,0,4).removeO()))
# effective tension reading: kappa_eff = 2a with a=4U2 ; BI then needs sextic c=2a^2=32U2^2 (two loops) and octic 5k^3/8...
