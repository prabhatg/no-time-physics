"""Agent B, LAW-0211 review. Load A's fitted LAW-0210 main-case rows (k=5, 62 neutralizations) as plain numbers.
Only the row table (thresholds, filter tops and density coefficients) comes from A's code; every integral, root and
bound below is computed independently with mpmath."""
import sys, os
here=os.getcwd()
L210=os.path.join(sys.argv[1] if len(sys.argv)>1 else '.', 'LAW-0210')
sys.path.insert(0,L210); os.chdir(L210)
import model
M,g,R,C0,W,A0,A1=model.inputs(5,62,0)
S=model.stressrows(5,M,g)
os.chdir(here)
import mpmath as mp
mp.mp.dps=30
f=lambda x: mp.mpf(x.mid().str(40,radius=False)) if hasattr(x,"mid") else mp.mpf(x)
cur=[tuple(f(v) for v in r) for r in R]   # (a,u,c,d): J=c b + d b^3 on [a,u]
st=[tuple(f(v) for v in r) for r in S]    # (a,u,h,j): T=h b^3 + j b^5 on [a,u]
consts=dict(M=f(M),g=f(g),C=f(C0),W=f(W),M0=f(A0),M1=f(A1),B=f(model.B),P=f(model.P),Z=f(model.Z),MP=f(model.MP))
