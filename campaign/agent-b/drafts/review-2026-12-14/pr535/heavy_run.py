import sys; sys.argv=sys.argv
from heavy_b import run
mu=float(sys.argv[1]); gam=float(sys.argv[2])
mp,a,res=run(mu,gam,xend=float(sys.argv[3]))
print(" %.2f    %6.2f    %.2f      %.2e        %.1e"%(mu,mp,gam,a,res),flush=True)
