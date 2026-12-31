# Agent B check for the corrected LAW-0506 prompt: what lifted-copy mass would close the induced-alpha gap?
import math
L=1.22e19
f=[("e",1,1,0.000511),("mu",1,1,0.10566),("tau",1,1,1.777),
   ("u",3,4/9,0.0022),("d",3,1/9,0.0047),("s",3,1/9,0.095),("c",3,4/9,1.27),("b",3,1/9,4.18),("t",3,4/9,172.7)]
k=2/(3*math.pi)
base=sum(k*nc*q*math.log(L/m) for _,nc,q,m in f)
gap=137.035999-base
print(f"known charged fermions, Planck cutoff: 1/alpha = {base:.2f}, gap to 137.036 = {gap:.2f}")
print(f"three extra electron copies at 1.14 TeV add {3*k*math.log(L/1140):.2f}")
for name,units in (("three extra copies of the three charged leptons",9),("three extra copies of every charged fermion",3*8)):
    lnr=gap/(k*units); M=L*math.exp(-lnr)
    print(f"{name} ({units} units of Nc q^2): common mass {M:.2e} GeV, ratio to cutoff {M/L:.2e}")
