"""Post-hoc control: regenerate data at the magnetization point estimate."""
from real import window
from ions import target, simulate, pipeline, calibration, whiten
import numpy as np
T,S=target()
a=calibration(window(-1,1)[0])
print('plug-in p1 p2 %.6f %.6f'%tuple(a))
_,samples=simulate(T,channels=[a],seed=39903,repeats=6)
out=pipeline(samples,whiten())
delta=[]
for i,(g,s,b,loss,_,grad) in enumerate(out):
    print(i,'%.6f %.6f %.6f %.6f %.6f'%(*g,s,S-s,loss))
    delta.append(S-s)
print('median max misses 95pct upper if zero %.6f %.6f %d %.6f'%(
    np.median(delta),max(delta),sum(x>=.493 for x in delta),1-.05**(1/len(delta))))
