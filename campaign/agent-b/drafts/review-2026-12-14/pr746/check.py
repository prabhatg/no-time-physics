# Agent B independent checks for LAW-0352 (#746)
import sympy as sp, mpmath as mp
print("1. Elimination of the spacing: rho*G^2")
V,C,l=sp.symbols('V C ell',positive=True)
rho=-(-V)/(32*sp.pi**2*l**4); G=12*sp.pi*l**2/C   # V here is |V*|, V* negative
print(" rho G^2 =",sp.simplify(rho*G**2),"(= 9|V*|/(2 C*^2))")
print("2. Field weights (V = signed multiplicity, C = 6 x R coefficient)")
xi=sp.symbols('xi')
W={'scalar':(1,1-6*xi),'weyl':(-2,1),'vector':(2,-4)}
def tot(ns,nw,nv): return (ns*W['scalar'][0]+nw*W['weyl'][0]+nv*W['vector'][0], sp.expand(ns*W['scalar'][1]+nw*W['weyl'][1]+nv*W['vector'][1]))
print(" SM:",tot(4,45,12),"  SM+3 nu_R:",tot(4,48,12))
print(" massless floor, 3 nu_R, C=4:",sp.Rational(9,4)*68/16,"; +1 Weyl, C=5:",sp.Rational(9,4)*70/25)
b=31-90*sp.Rational(1,10**6)
print("3. General floor (9/2)/(2401/b+w):",[(w,float(sp.Rational(9,2)/(2401/b+w))) for w in (0,3,4,10)])
print(" Cauchy step: (49+j)^2 <= (2401/b+w)(b+q) holds by Cauchy-Schwarz on (49/sqrt b,1..1),(sqrt b,J1..Jw)")
mp.mp.dps=20
H0=67.4e3/3.0856775814913673e22; tP=5.391247e-44
ref=3*0.685*(H0*tP)**2/(8*mp.pi)
print(" reference rho_L G^2 =",mp.nstr(ref,5),"; floor/ref =",mp.nstr(0.055247/ref,4))
s,v,f=sp.symbols('s v f',integer=True,nonnegative=True)
best=min((s_+f_+v_,s_,f_,v_) for v_ in range(0,40) for f_ in range(0,40) for s_ in [68+2*f_-2*v_] if s_>=0 and s_+f_>4*v_)
print("4. Minimum hidden content (s,f,v) with s+2v=68+2f and s+f>4v:",best)
print("5. Exact supersymmetry: chiral multiplet (2 real scalars + 1 Weyl), vector multiplet (vector + Weyl)")
ch=tot(2,1,0); ve=tot(0,1,1); print(" chiral:",ch," vector:",ve)
for name,nch,nve in (("MSSM",49,12),("MSSM + 3 nu_R",52,12)):
    Vt=nch*ch[0]+nve*ve[0]; Ct=sp.expand(nch*ch[1]+nve*ve[1])
    print(" ",name,": V =",Vt," C =",Ct," C(0) =",Ct.subs(xi,0)," C(1/6) =",Ct.subs(xi,sp.Rational(1,6)),
          " l/l_P bound sqrt(C/12pi) at xi=1/6:",round(float(sp.sqrt(Ct.subs(xi,sp.Rational(1,6))/(12*sp.pi))),3))
print("6. Higgs-inflation sign (A's correction): BS conformal value is -1/6, so xi_here = -xi_BS")
print(" xi_BS = 1e4 -> C(SM+3nu_R) =",tot(4,48,12)[1].subs(xi,-10**4))
print("7. Order-of-magnitude residual after exact cancellation is broken at m_soft = 1 TeV, ~100 states")
MP=1.220890e19; m=1e3
r2=100*(m/MP)**2; r4=100*(m/MP)**4
print(" quadratic residual (STr m^2 != 0)  rho G^2 ~ (3/8pi)STr(m^2 G)/C ~",mp.nstr(3/(8*mp.pi)*r2/13,3))
print(" quartic-log residual (STr m^2 = 0) rho G^2 ~ STr(m^4 G^2)/(32 pi^2) ~",mp.nstr(r4/(32*mp.pi**2),3))
print("8. Everpresent Lambda: rho_L G^2 ~ alpha/sqrt(N) with N = V4/l^4 ~ (H t_P)^-4 /(C/12pi)^2")
N=(1/(H0*tP))**4
print(" 1/sqrt(N) ~ (H t_P)^2 =",mp.nstr(1/mp.sqrt(N),4)," ; alpha needed for reference:",mp.nstr(ref*mp.sqrt(N),4))
print("9. 1 keV thermal Majorana relic: Omega h^2 = (m/94 eV)(10.75/106.75) =",round(1000/94*10.75/106.75,3))
print("10. Pulsar test power: largest predicted |Gdot/G| 1.66e-15/yr vs sigma 0.9e-12/yr ->",round(1.66e-15/0.9e-12,5),"sigma")
