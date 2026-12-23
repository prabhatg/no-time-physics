"""Agent B replay of LAW-0442 (#938). Own code: arithmetic on A's logged evidences plus the locality scaling."""
from math import exp, pi, sqrt, log
print("== 1. Bayes factors from the logged log-evidence differences (paired minus GR)")
d={"GW150914":-2.14436,"GW170814":0.76568,"GW170817":-0.34783}
prod=1.0
for k,v in d.items():
    bf=exp(-v); prod*=bf
    print("   %s: GR/paired = %.3f%s"%(k,bf,"  (paired by %.2f:1)"%(1/bf) if bf<1 else ""))
print("   product GR/paired = %.3f (A: 5.62); needed for a decision 100, so inconclusive"%prod)
print("   fixed-distance GW150914 paired minus GR at 200..600 Mpc from event.log: -0.45 .. -2.47 (GR side throughout)")
print("== 2. locality: strict TT memory is suppressed by (omega a / c)^2 per order")
lp=1.616255e-35; c=299792458.0; a=sqrt(4*log(3))*lp
for f,X2,X4,X6 in ((100,0.05759231578366124,2.9040699932074044e-82,1.4643659333178347e-162),(1000,1.8212289360003469,9.183475663085109e-79,4.630731677242604e-157)):
    s=(2*pi*f*a/c)**2
    print("   %4d Hz: (omega a/c)^2 = %.3e; X2 s = %.4e (A X4 %.4e); X2 s^2 = %.4e (A X6 %.4e)"%(f,s,X2*s,X4,X2*s*s,X6))
print("   so a local memory predicts nothing a detector can see; the tested paired law is the nonlocal one")
