import numpy as np, sympy as sp
x=1.0; e=lambda n: np.sqrt(n*n+x*x)
g2,g3=e(2)-e(1),e(3)-e(1); print("1. gaps x R: %.6f %.6f ; clock ratio %.6f"%(g2,g3,g2/g3))
M2=2/50*(1-(2-x*x)/(e(1)*e(2))); M3=3/50*(1+(3+x*x)/(e(1)*e(3)))
W2=(e(1)+e(2))**2/4*M2; W3=(e(1)+e(3))**2/4*M3
print("2. scalar overlaps %.6f %.6f ; weighted %.6f %.6f ; ratios weighted %.6f scalar %.6f"%(M2,M3,W2,W3,W2/W3,M2/M3))
print("   second-order shift -(14+5x^2)/60 = %.6f"%(-(14+5*x*x)/60))
z,u,v,a,b=sp.symbols('z u v a b',positive=True)
K=z*(u*a/(z+a)+v*b/(z+b)); C=u+v; A=u*a+v*b; D=a*b*C/A; beta=u*v*(b-a)**2/A**2
print("3. partial fractions identity:",sp.simplify(1/K-(1/A+1/(C*z)+beta/(C*(z+D)))))
for name,(uu,vv) in {"direct":(2*W2/g2**3,2*W3/g3**3)}.items():
    aa,bb=g2**2,g3**2; CC=uu+vv; AA=uu*aa+vv*bb; DD=aa*bb*CC/AA; be=uu*vv*(bb-aa)**2/AA**2
    print("   %s: C=%.6f sqrtD R=%.6f beta=%.6f range/R=%.5f strength 4/3 beta=%.6f"%(name,CC,np.sqrt(DD),be,1/np.sqrt(DD),4/3*be))
# finite common inertia 1%: modes of L = 1/2[sum yi'^2 ci^2 ... ] use network: coords y2,y3,h ; inertia ci^2 for yi, m_h=0.01*C ; potential sum ci^2 di (yi-h)^2/2
uu,vv=2*W2/g2**3,2*W3/g3**3; aa,bb=g2**2,g3**2; CC=uu+vv
Mm=np.diag([uu,vv,0.01*CC]); Kk=np.array([[uu*aa,0,-uu*aa],[0,vv*bb,-vv*bb],[-uu*aa,-vv*bb,uu*aa+vv*bb]])
w2=np.sort(np.linalg.eigvals(np.linalg.solve(Mm,Kk)).real); print("   1%% common inertia modes (x R): %s -> relative resonance %.2f Hz at 1 kHz unit"%(np.round(np.sqrt(np.abs(w2)),5),1000*np.sqrt(w2[1])))
print("4. Planck consistency: N_v R^3=(R/lP)^2/(32 pi C0) <= 3/(4 pi) -> R/lP <= sqrt(24 C0)")
for name,C0 in [("direct",0.551093),("stress",0.092938)]: print("   %s: R <= %.3f Planck lengths"%(name,np.sqrt(24*C0)))
