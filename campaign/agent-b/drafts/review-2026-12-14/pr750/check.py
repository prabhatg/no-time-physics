# Agent B independent checks for LAW-0354 (#750)
import sympy as sp, mpmath as mp
print("1. Spectral kernels (scalar band minus Dirac band)")
B,z=sp.symbols('beta z',positive=True)
sa,sb,sj=2*B**5/5, B*(1-B**2)**2, B**3/3
da,db,dj=B**3-2*B**5/5, B**3*(1-B**2), B-B**3/3
f=sp.sqrt(1-z)*(1-7*z+21*z**2); h=(1-z)**sp.Rational(3,2)*(1+4*z)
# A's convention: total = sum_scalar g - sum_Dirac g, so each scalar eigenvalue gives +g and each Dirac eigenvalue -g
lhs1s,lhs1d=15*(sa+sb-sj),15*(da+db-dj)
sd=lambda e: sp.diff(e,B)*(1-B**2)/(2*B)     # s d/ds using 2 beta s beta' = 1-beta^2
lhs2s,lhs2d=15*(sa+2*sd(sa)/3-sj),15*(da+2*sd(da)/3-dj)
print(" scalar 15(a+b-j) - f :",sp.simplify(lhs1s.subs(B,sp.sqrt(1-z))-f),"; Dirac 15(a+b-j) + f :",sp.simplify(lhs1d.subs(B,sp.sqrt(1-z))+f))
print(" scalar 15(a+2sa'/3-j) - h :",sp.simplify(lhs2s.subs(B,sp.sqrt(1-z))-h),"; Dirac + h :",sp.simplify(lhs2d.subs(B,sp.sqrt(1-z))+h))
print(" z^2 coefficients of f, h:",sp.series(f,z,0,3).coeff(z,2),sp.series(h,z,0,3).coeff(z,2))
print(" equal pair a = scalar a + Dirac a:",sp.simplify(sa+da))
k=sp.symbols('k'); r=sp.Rational(3,13)*(2*k+1/(2*k-1))
print(" r_3 =",r.subs(k,3)," r_4 =",r.subs(k,4))
print("2. Noise scaling at doubled widths (RMS ratio = 2^-p)")
for name,p in (("conformal massless, p=4",4),("bound / null improvement, p=3",3),("gradient or white, p=2",2)): print("  ",name,":",sp.Rational(1,2**p))
print("3. Short-range gravity window")
hc=1.97326980e-7
print(" m0 > hbar c / 38.6 um =",round(hc/38.6e-6*1e3,3),"meV ; upper bound from LAW-0353: 7.961 meV")
print("4. Distance and clock scaling with N^-1/2")
print(" duration 2.97% at 1,024 x sqrt(1024/65536) =",round(2.97*(1024/65536)**0.5,3),"% (A: 0.342%)")
print("5. Uniform n=3 ring energy F_3/(6 sin(pi/6))^4:")
mp.mp.dps=20
F3=6/mp.pi**2*mp.nsum(lambda q:1/((2*q+1)*((2*q+1)**2-mp.mpf(4)/9)*((2*q+1)**2-mp.mpf(1)/9)),[0,mp.inf])
print("  ",mp.nstr(F3/81,10)," (A: .0152342009)")
