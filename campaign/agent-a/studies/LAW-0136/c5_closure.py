# Exploratory combined prediction (rigidity.md table): hyper on G through F^8, first order in loop
import sympy as sp, mpmath as mp
mp.mp.dps=60
S,P,X,eps=sp.symbols('S P X epsilon')
al=sp.Rational(1,100); e=sp.sqrt(4*sp.pi*al); m=1; kap=sp.Rational(1,100)*e**2; T=1/kap
U2=al**2/m**4; U3=al**2*e**2/m**8; U4=al**2*e**4/m**12
ell=lambda s,p: U2*(s**2+p**2)/3 + U3*sp.Rational(2,5)*(s**3+s*p**2) + U4*(sp.Rational(34,21)*s**4+sp.Rational(124,63)*s**2*p**2+sp.Rational(22,63)*p**4)
D=1-2*kap*S-kap**2*P**2
LG=D*ell((S+2*kap*P**2-kap**2*S*P**2)/D**2,P/D)
U=-T*sp.sqrt(D)+eps*LG
US=sp.diff(U,S); USS=sp.diff(U,S,2); UPP=sp.diff(U,P,2)
sub={P:0}
ny=sp.sqrt(US/(US-X*USS)); nz=sp.sqrt(1+X*UPP/US); nn=sp.sqrt(U/(U+X*US))
N=2**20
for r in ['0.025','0.05','0.10']:
    Xv=(sp.Rational(r)/e)**2
    vals={}
    for name,n in (('y',ny),('z',nz)):
        ratio=nn/n   # v_i/v_normal = n_normal/n_i
        d=sp.diff(ratio,eps).subs(eps,0).subs(P,0).subs(S,-X/2).subs(X,Xv)
        vals[name]=N*sp.N(d,30)
    print(r,'y-normal',float(vals['y']),' z-normal',float(vals['z']),' y-z',float(vals['y']-vals['z']))
