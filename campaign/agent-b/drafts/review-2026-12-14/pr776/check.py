import mpmath as mp
mp.mp.dps=30
print("1. Moving-clock slopes from A's closed forms (gamma=1 GR, gamma=-1 conformal; affine in gamma)")
def I(R,v): return mp.log((R+v)/(R-v))/v
def S1(R,v): return -(1+v*v)/(1-v*v)*I(R,v)/2 if v else -1/mp.mpf(R)
def Sm1(R,v): return -mp.mpf(3)/4*((1-R*R/v**2)*I(R,v)+2*R/v**2) if v else -1/mp.mpf(R)
for R,v in [(3,0),(6,0),(3,0.5),(6,0.5)]:
    a,b=S1(mp.mpf(R),mp.mpf(v)),Sm1(mp.mpf(R),mp.mpf(v))
    print("   R=%d v=%.1f: GR %s  gamma=0 %s  conformal %s  split %s%%"%(R,v,mp.nstr(a,6),mp.nstr((a+b)/2,6),mp.nstr(b,6),mp.nstr(100*(1-b/a),4)))
print("   First order in v: GR/conformal -> (1+v^2)/(1-v^2) =",mp.nstr((1+0.25)/(1-0.25),5))
print("2. Radar round trip 3->6->3, slope (1+gamma) ln2 - 1: GR",mp.nstr(2*mp.log(2)-1,6)," conformal",-1)
print("3. What gamma = -1 means: light deflection is proportional to (1+gamma)/2, so a conformal (light-cone-preserving) model bends light by 0.")
print("   Cassini: gamma - 1 = (2.1 +- 2.3)e-5  ->  gamma = -1 is excluded by ~ %.0e standard deviations."%(2/2.3e-5))
print("4. Threshold crossing exponent in d dimensions: deficit ~ t^(-d/2), drop ~ t q^2 -> t^(1+d/2) ~ q^-2 -> t ~ lambda^(4/(d+2))")
for d in (1,2,3): print("   d=%d exponent %s"%(d,mp.nstr(mp.mpf(4)/(d+2),4)))
