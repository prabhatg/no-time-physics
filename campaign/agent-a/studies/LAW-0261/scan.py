from evolve import run
import numpy as np
for h in [0,1]:
    hit=[]
    for q in np.geomspace(30000,120000,17):
        d,w,u,s=run(q,0,copy=0,h=h)
        hit.append(d<.1 and abs(s+.08)<.05)
    print('grid',h,*map(int,hit),'log share',np.trapezoid(np.array(hit,dtype=float))/16)
