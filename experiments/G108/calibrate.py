"""Rebuild the local signed overlap bench. This calibration is synthetic."""
import numpy as np,csv,sys
from pathlib import Path
from scipy.linalg import expm
with (Path(sys.argv[1])/'contact_bench.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['label','exposure','p_x','p_y'])
    for label,u in [('free',0),('A',2),('B',3),('C',4)]:
        state=expm(-.25j*np.diag([0,-u]))@(np.ones(2)/np.sqrt(2))
        w.writerow([label,.25,abs(np.vdot([1,1],state))**2/2,abs(np.vdot([1,1j],state))**2/2])
