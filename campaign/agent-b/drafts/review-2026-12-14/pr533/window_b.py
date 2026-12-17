# Agent B: two-sided window on the reheating rate. Free amplitude left (comoving, target ~1.2e-6) versus Gamma/m,
# alongside the dust left at the crossover (from heat_b.py). H_inf = 0.1 m, exit width 2/h_inf.
import numpy as np, sys
sys.path.insert(0,'/home/claude/scratch/b533')
from smooth_mod import run
print("Gamma/m   comoving free amplitude")
for gr in (0.3,1,2,4,8):
    a=run(0.1,1.0,gr*0.1,'desitter'); print("  %.2f     %.2e"%(gr*0.1,a[0]))
