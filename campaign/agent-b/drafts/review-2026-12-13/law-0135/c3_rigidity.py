# Common-cone rigidity: K^{-1} = -(1/A^2)[[H,PA],[PA,H-2SA]] holds for BI(+theta P), fails for BI+loop
import sympy as sp
S,P,T,th,a,b=sp.symbols('S P T theta a b')
def test(U):
    US=sp.diff(U,S); UP=sp.diff(U,P); A=US; H=U-P*UP
    K=sp.Matrix([[sp.diff(U,S,2),sp.diff(U,S,P)],[sp.diff(U,S,P),sp.diff(U,P,2)]])
    R=-(1/A**2)*sp.Matrix([[H,P*A],[P*A,H-2*S*A]])
    return sp.simplify(K*R-sp.eye(2))
UBI=-T*sp.sqrt(1-2*S/T-P**2/T**2)+th*P
print('BI residual:',test(UBI))
r=test(UBI+a*S**2+b*P**2)
print('BI+loop residual at S=s,P=0 small: (1,1) ~',sp.factor(sp.series(r[0,0].subs({P:0,th:0}),S,0,2).removeO()))
# normal speed vs photon block with explicit E,B (parallel), check for BI numerically at random point
import random
E,B,w=sp.symbols('E B w')
def block(U,Ev,Bv,Tv):
    sub={S:(Ev**2-Bv**2)/2,P:Ev*Bv,T:Tv,th:0}
    US=sp.diff(U,S); UP=sp.diff(U,P); A=US.subs(sub); H=(U-P*UP).subs(sub)
    K=sp.Matrix([[sp.diff(U,S,2),sp.diff(U,S,P)],[sp.diff(U,S,P),sp.diff(U,P,2)]]).subs(sub)
    wn=(H+Bv**2*A)/(H-Ev**2*A); om=sp.sqrt(wn)
    u=sp.Matrix([-Bv,Ev]); v=sp.Matrix([Ev,Bv]); M=u.row_join(om*v)
    return sp.N((A*(wn-1)*sp.eye(2)+M.T*K*M),20), sp.N(wn,12)
blk,wn=block(UBI,sp.Rational(3,10),sp.Rational(7,10),2)
print('BI photon block at normal speed (should be 0):',[float(q) for q in blk],' w_normal=',wn)
blk,wn=block(UBI+sp.Rational(1,50)*S**2+sp.Rational(1,50)*P**2,sp.Rational(3,10),sp.Rational(7,10),2)
print('BI+equal-quartic loop block (nonzero -> cones differ):',[float(q) for q in blk])
