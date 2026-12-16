"""Agent B, LAW-0215 review. Checks of the link algebra in links.md, and the scales that the ultraviolet test probes."""
import mpmath as mp, sympy as sp
mp.mp.dps=30
c0,c1,c2,j=sp.symbols('c0 c1 c2 j')
R=c0+c1*(j+1)/2+c2*(j+1)*(j+3)/8
sol=sp.solve([R.subs(j,0)-1,R.subs(j,1),sp.diff(R,j).subs(j,1)],[c0,c1,c2])
print("unique layer weights:",sol,"  R(j) =",sp.factor(R.subs(sol)))
print("variance factor sum c_j^2 Gamma(j+1/2)/(sqrt(pi) j!) =", sum(v**2*sp.gamma(k+sp.Rational(1,2))/(sp.sqrt(sp.pi)*sp.factorial(k)) for k,v in enumerate([4,-12,8])))
F=lambda z: z*mp.besselk(1,z)+z**2*mp.besselk(0,z)/2+z**3*mp.besselk(1,z)/4
for z in [0.3,1,3]:
    d=mp.diff(F,z)*z/2   # d/dlog q with z = sqrt(qU)
    print(f"z={z}: dF/dlog q = {mp.nstr(d,12)}  vs -z^4 K0/8 = {mp.nstr(-z**4*mp.besselk(0,z)/8,12)};  F={mp.nstr(F(z),8)}")
B=8*mp.log(2)/3
print("photon half second moment 1/(9B)/2 =", mp.nstr(1/(9*B)/2,10), " 1/(48 ln 2) =", mp.nstr(1/(48*mp.log(2)),10))
for n in ['4.67328653325','.2720096302']:
    n=mp.mpf(n); a=mp.sqrt(n*mp.pi/24)
    print(f"n={mp.nstr(n,6)}: order scale a=sqrt(n pi/24)={mp.nstr(a,5)} (tower units of Q), heaviest row threshold 32 -> q=32/a={mp.nstr(32/a,4)}; M_P^2={mp.nstr(B/(2*mp.pi),4)}")
