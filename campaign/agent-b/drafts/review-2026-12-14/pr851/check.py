# Agent B pre-checks of the three lines frozen in LAW-0402 (#851).
import math
print("== A. one horizon cycle: locked g = 0.8626e-10 against the RAR summary 1.20e-10")
off=math.log(1.20/0.8626); print("log offset %.4f"%off)
for s in (0.08,0.12,0.20): print("  total log error %.2f -> %.2f sigma"%(s,off/s))
print("  factor the data want in place of 1/(2 pi): %.4f (1/(2pi) = %.4f, ratio %.3f)"%(1.20/0.8626/(2*math.pi),1/(2*math.pi),1.20/0.8626))
print("== B. TM1 from Daya Bay sin^2 theta13 = 0.021774")
x=0.021774; tm1=(1-3*x)/(3*(1-x)); print("  TM1 sin^2 theta12 = %.5f; post-JUNO global .3085 +- .0073 -> %.2f sigma"%(tm1,(tm1-0.3085)/0.0073))
for sig in (0.004,0.003): print("  if JUNO reaches +-%.3f at the same centre: %.2f sigma"%(sig,(tm1-0.3085)/sig))
print("== C. neutron charge: locked q_n = 0; scoring waits for a new direct measurement")
