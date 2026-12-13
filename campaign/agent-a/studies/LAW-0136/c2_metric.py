# Open metric G, pullback of loop coefficients, and index variations (LAW-0135 matching.md / rigidity.md)
import sympy as sp, numpy as np
kap,E,B,S,P,X,eps=sp.symbols('kappa E B S P X epsilon')
# --- G factors and invariants, parallel E,B along z, signature (-,+,+,+)
g=sp.diag(-1,1,1,1)
F=sp.zeros(4); F[0,3]=-E; F[3,0]=E; F[1,2]=B; F[2,1]=-B   # F_{tz}=-E_z convention, F_{xy}=B_z
G=sp.simplify(g-kap*F*g.inv()*F)
print('G diag:',[sp.factor(G[i,i]) for i in range(4)],'offdiag zero:',all(G[i,j]==0 for i in range(4) for j in range(4) if i!=j))
def SP(M):
    Mi=M.inv(); Sx=-sp.Rational(1,4)*sum(F[a,b]*F[c,d]*Mi[a,c]*Mi[b,d] for a in range(4) for b in range(4) for c in range(4) for d in range(4))
    return sp.simplify(Sx)
Sg=SP(g); SG=SP(G)
D=1-2*kap*Sg-kap**2*(E*B)**2
print('S_g =',sp.factor(Sg))
print('sqrt(-G)/sqrt(-g)==D :',sp.simplify(sp.sqrt(-G.det())-D)==0 or sp.simplify(-G.det()-D**2)==0)
claimS=(Sg+2*kap*(E*B)**2-kap**2*Sg*(E*B)**2)/D**2
print('S_G formula:',sp.simplify(SG-claimS)==0)
# --- pullback of loop coefficients
a,b,c,d=sp.symbols('a b c d'); t=sp.symbols('t')
Dt=1-2*kap*S-kap**2*P**2
SGt=(S+2*kap*P**2-kap**2*S*P**2)/Dt**2; PGt=P/Dt
ell=lambda s,p: a*s**2+b*p**2+c*s**3+d*s*p**2
expr=sp.series((Dt*ell(SGt,PGt)).subs({S:t*S,P:t*P}),t,0,7).removeO()
e4=sp.expand(expr.coeff(t,4)); e6=sp.expand(expr.coeff(t,6))
print('aG,bG:',e4.coeff(S,2).coeff(P,0),e4.coeff(P,2).coeff(S,0))
print('cG,dG:',sp.expand(e6.coeff(S,3).coeff(P,0)),sp.expand(e6.coeff(S,1).coeff(P,2)),' (P^4 term:',e6.coeff(P,4),'; S^2 term at deg4 off?)')
# --- index variations at pure magnetic bias: S=-X/2, P=0
T=1/kap
U0=-T*sp.sqrt(1-2*kap*S-kap**2*P**2)
def indices(U):
    US=sp.diff(U,S); USS=sp.diff(U,S,2); UPP=sp.diff(U,P,2)
    sub={S:-X/2,P:0}
    ny2=(US/(US-X*USS)).subs(sub); nz2=(1+X*UPP/US).subs(sub); nn2=(U/(U+X*US)).subs(sub)
    return ny2,nz2,nn2
ny0,nz0,nn0=[sp.simplify(q) for q in indices(U0)]
print('tree BI indices equal:',sp.simplify(ny0-nz0)==0,sp.simplify(ny0-nn0)==0,' n^2=',sp.factor(ny0))
for name,L in [('g',ell(S,P)),('G',sp.expand(e4+e6))]:
    ny,nz,nn=indices(U0+eps*L)
    dgap=sp.diff(nz-ny,eps).subs(eps,0)
    ser=sp.series(dgap,X,0,3).removeO()
    print(name,'gap n_z^2-n_y^2 to first loop order: X coeff',sp.factor(ser.coeff(X,1)),' X^2 coeff',sp.factor(ser.coeff(X,2)))
    dn=sp.series(sp.diff(nn,eps).subs(eps,0),X,0,3).removeO()
    dy=sp.series(sp.diff(ny,eps).subs(eps,0),X,0,3).removeO()
    print('   normal shift',sp.factor(dn),' | y shift',sp.factor(dy))
# pressure product rho*p with loop
U=U0+eps*ell(S,P); US=sp.diff(U,S)
rp=(-U*(U+X*US)).subs({S:-X/2,P:0})
print('rho p tree:',sp.simplify(rp.subs(eps,0)),' loop:',sp.factor(sp.series(sp.diff(rp,eps).subs(eps,0),X,0,5).removeO()))
