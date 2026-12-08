"""Generate only isolated-junction calibration trials; no ring or downstream probe."""
import csv,json
import numpy as np
from pathlib import Path
def main():
    src=json.loads(Path('calibrator.json').read_text())
    theta=src['angle']; m=src['launches_per_setting']
    rng=np.random.Generator(np.random.PCG64(src['seed']))
    inc=[np.array(z) for z in ([0,0,1],[0,1j,1],[0,-1j,1])]
    with open('calibration.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(('setting','accepted_port1','launches'))
        for label,v in zip(('single','plus','minus'),inc):
            v=v/np.linalg.norm(v)
            out=v+np.expm1(1j*theta)*v.sum()/3
            w.writerow([label,rng.binomial(m,abs(out[1])**2),m])
if __name__=='__main__':main()
