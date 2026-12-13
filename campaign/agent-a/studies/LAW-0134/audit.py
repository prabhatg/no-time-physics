"""Independent counts and an instrumented diagnostic using B's finite-difference routines."""
from collections import Counter
import numpy as np
from contextlib import redirect_stdout
import runpy,io,math
edges=[(i,i+5-8*h,h) for i in range(16) for h in [0,1] if 0<=i+5-8*h<=15]
assert len(edges)==24 and all((j-i)%8==5 for i,j,h in edges)
u={(i,i,0) for i in range(16)}
for t in range(64):
    u={(i,y,k+h) for i,j,k in u for x,y,h in edges if x==j}
    if t==7:assert all((i,i,5) in u for i in range(16))
assert all(8*k-320==i-j for i,j,k in u)
print('legal edges',len(edges),'counts',sorted({k for i,j,k in u}))
for N in [8,64,256,1024]:
    # finite number variance, from gamma(0) and all lags below N
    p=5/8
    v=N*p*(1-p)-2*math.fsum((N-h)*(math.sin(math.pi*p*h)/(math.pi*h))**2 for h in range(1,N))
    print('determinantal counterexample N, variance, residual vs log',N,format(v,'.10f'),format(v-math.log(N)/math.pi**2,'.10f'))
with redirect_stdout(io.StringIO()):f=runpy.run_path('B_cones.py')
rng=np.random.default_rng(3)
for name in ['L_BI','L_EH']:
    counts=Counter()
    for _ in range(200):
        u=rng.normal(size=6)*.4
        if not f['ok'](u):
            counts['rejected']+=1
            continue
        k=rng.normal(size=3)
        k/=np.linalg.norm(k)
        counts['positive_'+str(len(f['speeds'](f[name],u,k)))]+=1
    print('B diagnostics',name,dict(counts))
