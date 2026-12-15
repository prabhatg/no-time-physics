"""Agent B: size of the LAW-0195 large-box binding excess versus the O(1/l) finite-volume
self-energy of an isolated charge in a periodic box with uniform background (QED_TL).
Inputs are A's certified intervals from pole/growth.md (L=384,512; W=8; e^2=1/8; l = 2*pi*L/W)."""
from math import sqrt, pi
KAPPA=2.837297  # Hayakawa-Uno / Davoudi-Savage cubic-box coefficient
rows={384:dict(T0=(1.99643399,1.99644401),E0=(1.99439799,1.99446001),T2=(2.82205399,2.82217001),E2hi=2.82055001,lb=1.03982),
      512:dict(T0=(1.99643399,1.99644401),E0=(1.99437499,1.99446001),T2=(2.82203999,2.82217001),E2hi=2.82053001,lb=1.03236)}
print(" L    l       moving gap >=   target(central)  excess abs (lb-1)*target   e^2*kappa/(8 pi l) per charge")
xs=[]
for L,r in rows.items():
    l=2*pi*L/8
    T0=sum(r['T0'])/2; E0=sum(r['E0'])/2
    tgt=sqrt(T0*T0+4)-sqrt(E0*E0+4)
    gmin=r['T2'][0]-r['E2hi']
    exc=(r['lb']-1)*tgt
    fv=(1/8)*KAPPA/(8*pi*l)
    xs.append((1/l,r['lb']-1))
    print(f"{L:4d} {l:7.2f}   {gmin:.6f}        {tgt:.6f}          {exc:.2e}               {fv:.2e}")
(x1,y1),(x2,y2)=xs
b=(y1-y2)/(x1-x2); a=y1-b*x1
print(f"two-point fit of the lower-bound excess as a+b/l: a={a*100:.2f}%  (b={b:.3f}); a power law l^-alpha gives alpha={__import__('math').log(y1/y2)/__import__('math').log(512/384):.3f}")
print("\nScaling test with A's kappa*l intervals (pole/growth.md):")
for L,kl,lb in ((384,(13.396,13.639),1.03982),(512,(17.861,18.287),1.03236)):
    km=sum(kl)/2
    print(f"L={L}: kappa*l={km:.2f}  excess lower bound {100*(lb-1):.2f}%  excess*kappa*l >= {(lb-1)*km:.3f}")
print("pure 1/l scaling from L=384 predicts at L=512: %.2f%% (observed lower bound 3.24%%)"%(3.982*384/512))
print("pure exp(-kappa*l) scaling predicts at L=512: %.3f%%"%(3.982*__import__('math').exp(-(18.07-13.52))))
