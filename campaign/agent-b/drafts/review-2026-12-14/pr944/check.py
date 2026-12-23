"""Agent B replay of LAW-0445 (#944). Own code, own nuclear inputs."""
mu=931.494  # MeV, atomic mass unit
# binding energy per nucleon, MeV (AME-style rounded values, entered by B)
BA={"He4":7.0739,"Be9":6.4628,"O16":7.9762,"Al27":8.3315,"Si28":8.4477,"Ti48":8.7230,"Fe56":8.7903,"Pt195":7.9266}
b={k:v/mu for k,v in BA.items()}
A_={"He":0.007589221444,"Be":0.006928581429,"O":0.008565532859,"Al":0.00895040561,"Si":0.009076505995,"Ti":0.009374678621,"Fe":0.009447798182,"Pt":0.008511054629}
print("== 1. binding fraction = mass defect per nucleon / (m_u c^2), B's inputs vs A's table")
for k,v in b.items():
    print("   %-6s B %.6f  A %.6f  diff %+.1e"%(k,v,A_[k.rstrip('0123456789')],v-A_[k.rstrip('0123456789')]))
print("== 2. eta = (b_A - b_B) x b_source (A's unit coupling), checked on A's own fractions")
E,Mo,S=0.009010006571,0.008816863213,0.001897305361
for name,x,y,s,a in (("Ti-alloy/Pt-alloy, Earth",0.009350049131,0.008582342625,E,6.91648191e-06),("Be/Ti, Earth",A_["Be"],A_["Ti"],E,-2.203773319e-05),("Earth/Moon, Sun",E,Mo,S,3.664457313e-07)):
    print("   %-26s eta %.4e (A %.4e)"%(name,(x-y)*s,a))
print("   with B's pure-isotope inputs: Be9/Ti48 %.3e, Ti48/Pt195 %.3e"%((b["Be9"]-b["Ti48"])*E,(b["Ti48"]-b["Pt195"])*E))
sig=((2.3e-15)**2+(1.5e-15)**2)**0.5
print("   MICROSCOPE (-1.5 +- 2.3 +- 1.5)e-15: prediction is %.1e standard deviations away"%(6.91648191e-06/sig))
print("== 3. power-law grain bound from Adelberger et al. 2007 (Kapner data), |beta_2| < 0.00045 at 68%")
print("   L < %.4f um (A: 1.14); Hoyle 2004 gave 9.1252 um"%(0.00045/0.000394510531))
