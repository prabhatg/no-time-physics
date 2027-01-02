# Agent B check of LAW-0514 (#1097) and LAW-0515 (#1098)
import math
h=6.62607015e-34; c=299792458.0
print(f"1. 0514 Pantheon+ tilt .0457 +- .0471 against 1: {(1-.0457)/.0471:.2f} SE (A: delta chi2 410.29, sqrt {math.sqrt(410.29):.2f})")
H=100*math.sqrt(.1430/.2975); sH=H*0.5*math.hypot(.0011/.1430,.0086/.2975)
print(f"2. H* = 100 sqrt(.1430/.2975) = {H:.2f} +- {sH:.2f}; maser pull (73.9-H*)/sqrt(3^2+sH^2) = {(73.9-H)/math.hypot(3.0,sH):.2f} SE; 0514's band shift 2.70% vs 3.999% needed")
lam=608e-9; nuI=11.16e-9
f=nuI*lam**4/(2*h*c**2)
print(f"3. optical background 11.16 nW/m2/sr at 608 nm -> occupation f = {f:.3e} per mode (A: 1.28e-17); a linear gain of G-1 = .06 gives {0.06/f:.2e} times (A: 4.69e15)")
print("   A's frozen rule evades this only because its jump rate is n, not n+1; an ordinary emitter in equilibrium obeys Einstein's A/B relation (rate n+1), so the rule needs a donor that breaks that relation")
print("4. donor kinematics: (M-E)^2 = M^2 + E^2 means -2ME = 0, impossible for M, E > 0 (A's statement confirmed)")
half=(8.83+10.48)/2; s=half/2.5758
print(f"5. 0515 DESI held-out change -1.29% against +17.29% predicted: 99% half-width {half:.3f}% -> SE {s:.3f}%, miss {(17.29+1.29)/s:.2f} SE")
