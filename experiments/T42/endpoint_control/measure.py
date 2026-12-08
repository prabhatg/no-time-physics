"""Integrate the three complex amplitudes and the mediator occupation accumulator."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
HERE=Path(__file__).resolve().parent
def measured(out):
    with (HERE.parent/'calibration.csv').open() as f: cal={r['contact']:(float(r['upper'])-float(r['lower']))/2 for r in csv.DictReader(f)}
    with (HERE/'forecast.csv').open() as f: rows=list(csv.DictReader(f))
    observed={}; comparisons=[]
    for mode,g,h in [('original',cal['g'],cal['h']),('swapped',cal['h'],cal['g']),('equal',cal['g'],cal['g'])]:
        matrix=np.array([[0,g,0],[g,0,h],[0,h,0]],dtype=complex)
        def rhs(t,y):return np.r_[-1j*(matrix@y[:3]),abs(y[1])**2]
        cuts=[float(r['cut']) for r in rows if r['model']==mode]
        sol=solve_ivp(rhs,(0,cuts[-1]),[1+0j,0j,0j,0j],t_eval=cuts,method='DOP853',rtol=4e-14,atol=1e-15)
        if not sol.success: raise ValueError(sol.message)
        for i,t in enumerate(cuts):
            y=sol.y[:,i]
            observed[mode,i]=(abs(y[2])**2,abs(y[1])**2,float(y[3].real/t) if t else 0.)
    for r in rows:
        key=(r['model'],int(r['i']))
        for j,name in enumerate(('receiver','mediator','mean_mediator')):
            err=abs(observed[key][j]-float(r[name]))
            if err>2e-12:raise ValueError((key,name,err))
    mismatch=max(abs(observed['original',i][0]-observed['swapped',i][0]) for i in range(65))
    if mismatch>2e-12 or abs(observed['original',64][2]-observed['swapped',64][2]-.14)>2e-12: raise ValueError('Reciprocity or residence mismatch')
    for key in [('original',32),('swapped',32),('equal',32),('original',64),('swapped',64),('equal',64)]:
        comparisons.append([key[0],key[1],*[format(v,'.11g') for v in observed[key]]])
    with (Path(out)/'readout.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['model','cut_index','receiver','mediator','mean_mediator']);w.writerows(comparisons)
if __name__=='__main__':measured(sys.argv[1])
