"""Independent stationary orbital on a periodic 96-site chain."""
import csv,sys
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
def orbital(u):
    base=-2*np.eye(96,k=1)
    h=base+base.T; h[0,-1]=h[-1,0]=-2; h[0,0]=-u
    energies,vectors=np.linalg.eigh(h)
    return energies[0],abs(vectors[0,0])**2
def run(out):
    with (here/'forecast.csv').open() as f: predicted=list(csv.DictReader(f))
    observed=[]
    for row in predicted:
        ea,p=orbital(float(row['A_over_J']));eb,_=orbital(float(row['B_over_J']));d=ea-eb
        assert abs(d-float(row['binding_gap_over_J']))<2e-10 and abs(p-float(row['A_contact_probability']))<2e-10
        observed.append((row['family'],float(row['A_multiplier']),d,p))
    common=[r[2] for r in observed if r[0]=='common']
    assert all(left<right for left,right in zip(common,common[1:]))
    assert all(abs(r[2]-common[2])<2e-10 for r in observed if r[0]=='separate')
    assert abs(observed[-1][-1]-observed[-2][-1])>.1
    with (Path(out)/'readout.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['family','A_multiplier','binding_gap_over_J','A_contact_probability'])
        for cat,m,d,p in observed:w.writerow([cat,m,format(d,'.10f'),format(p,'.10f')])
if __name__=='__main__':run(sys.argv[1])
