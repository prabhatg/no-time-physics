# Agent B: run A's own LAW-0250 plasma model (scale/flow.py, unchanged) at inflation scales between A's u=.035 and .05,
# to find where the exit leftover is far below the crossover piece while reheating still passes 170 GeV.
import sys, time
sys.path.insert(0,'.')
import flow
from flow import *
for u in map(float,sys.argv[1:]):
    t=time.time(); flow.H0=u*5e-12
    E,_,s=flow.run('scan',seed=1e-4,step=.4,mode=0)
    b,Y,V,h,ratio,S,C,F=E['end'][5:]
    amp=sqrt((Y-F)**2+V**2/(1+Y))*(1/(2*h))**.75
    down=max([e for t_,e in E.items() if t_.startswith('170.')] or [[]])
    peak=max(y[2] for t_,y in E.items() if t_.startswith('peak'))
    print('u %.4f peakGeV %.2f field/bath@170 %s cold/target %.4g amp %.3g  (%.0fs)'%(u,peak,('%.3f'%down[9]) if down else 'none',C,amp,time.time()-t),flush=True)
