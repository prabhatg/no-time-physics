# Agent B check of LAW-0507 (#1080)
import math
beam,sb=888.1,2.0; bottle,sbo=877.8,0.3; jp,sjp=877.2,math.hypot(1.7,4.0)
print(f"1. missing fraction (beam-bottle)/beam = {(beam-bottle)/beam*100:.3f} %")
print(f"   beam vs bottle: {(beam-bottle)/math.hypot(sb,sbo):.2f} SE; J-PARC (upper syst) vs proton beam: {(beam-jp)/math.hypot(sb,sjp):.2f} SE; J-PARC vs bottle: {(jp-bottle)/math.hypot(sjp,sbo):.2f} SE")
print("2. A decay channel without a beta electron (dark decay) makes BOTH beam methods count only beta decays, so it predicts")
print(f"   J-PARC = {beam} s like the proton beam; J-PARC sits {(beam-jp)/math.hypot(sb,sjp):.2f} SE below that, a mild strike against any such channel")
cs,scs=137.035999046,0.000000027; rb,srb=137.035999206,0.000000011
d=(rb-cs)/rb; s=math.hypot(scs,srb)/rb
print(f"3. alpha^-1 Cs 2018 vs Rb 2020: {d*1e9:.3f} +- {s*1e9:.3f} ppb in alpha ({d/s:.2f} SE); doubled for h/m or alpha^2: {2*d*1e9:.3f} +- {2*s*1e9:.3f} ppb")
