"""Agent B replay of LAW-0450 (#954). Own code."""
from math import sqrt, log, sin
print("== 1. energy split 1 = u + u^2/2")
u=sqrt(3)-1; print("   u = sqrt3 - 1 = %.10f (wave), recoil u^2/2 = 2 - sqrt3 = %.10f, sum %.12f (A: 0.7320508076, 0.2679491924)"%(u,u*u/2,u+u*u/2))
print("== 2. binding share f = B/(M c^2 + B), own masses and binding energies (MeV)")
mu=931.49410242
iso={"Be9":(9.0121831,58.1650),"Ti48":(47.9479409,418.699),"Rb87":(86.9091805,757.853),"Cs133":(132.9054520,1118.53)}
f={}
for k,(m,B) in iso.items():
    f[k]=B/(m*mu+B); print("   %-6s f = %.6f"%(k,f[k]))
print("   A: Be .006881, Ti .009288, Rb87 .009275, Cs .008954")
print("== 3. kappa = -1 (binding left out of inertia)")
k=-1
off=1e9*log((1+k*f["Cs133"])/(1+k*f["Rb87"]))
print("   Cs/Rb recoil offset %.0f ppb (A: 323517) vs measured 2.332 +- 0.434 ppb: z = %.0f"%(off,(off-2.332412717)/0.434207561))
eta=k*(f["Be9"]-f["Ti48"])/(1+k*(f["Be9"]+f["Ti48"])/2)
print("   Be-Ti eta %.5f (A: 0.0024263) vs Eot-Wash ~1e-13"%eta)
print("   A's joint bound |kappa| < 9.3e-12: binding energy gravitates and inerts like any other energy, as Rainville et al. (Nature 438, 1096, 2005) found for E = mc^2 to 4e-7")
