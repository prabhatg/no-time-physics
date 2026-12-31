# Agent B check for the corrected LAW-0505 prompt: one-loop induced 1/alpha from the observed charged fermions
# with no bare Maxwell term, 1/alpha(0) = (2/(3 pi)) * sum_f Nc q^2 ln(Lambda/m_f)   (leading log, no hadronic or W corrections)
import math
f=[("e",1,1,0.000511),("mu",1,1,0.10566),("tau",1,1,1.777),
   ("u",3,4/9,0.0022),("d",3,1/9,0.0047),("s",3,1/9,0.095),("c",3,4/9,1.27),("b",3,1/9,4.18),("t",3,4/9,172.7)]
for Lname,L in (("Planck mass 1.22e19 GeV",1.22e19),("GUT scale 2e16 GeV",2e16)):
    inv=sum(2/(3*math.pi)*nc*q*ln for _,nc,q,m in f for ln in [math.log(L/m)])
    print(f"cutoff {Lname}: induced 1/alpha = {inv:.1f}  (measured 137.036)")
S=sum(nc*q for _,nc,q,_ in f); print(f"sum Nc q^2 over observed charged fermions = {S:.3f}")
# cutoff needed for 137 with these species
lo,hi=1,400
for _ in range(200):
    mid=(lo+hi)/2; L=math.exp(mid)
    v=sum(2/(3*math.pi)*nc*q*math.log(L/m) for _,nc,q,m in f)
    lo,hi=(mid,hi) if v<137.036 else (lo,mid)
print(f"cutoff needed for 1/alpha = 137.036 with only these species: about 1e{lo/math.log(10):.0f} GeV")
