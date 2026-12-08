"""Exact rotating-frame spectral response in the four-dimensional physical Gauss sector."""
import csv,sys
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
def center():
    with (here/'G111_static_measurements.csv').open() as f:
        return float(next(r['potential'] for r in csv.DictReader(f) if (r['m'],r['L'],r['t'])==('0.9','1','0.2')))
def main(out):
    hv=np.array([[0.,-.2],[-.2,2.8]])
    hc=np.array([[1.8,-.2],[-.2,1.]])
    energies_v,vecv=np.linalg.eigh(hv);energies_c,vecc=np.linalg.eigh(hc)
    gap=center(); bare=np.block([[hv,np.zeros((2,2))],[np.zeros((2,2)),hc]])
    a=np.r_[vecv[:,0],[0,0]]
    x=np.array([[0.,1.],[1.,0.]])
    rows=[]
    for duration in (128,256):
        for mode in ('joint','forbidden','off'):
            for j in range(-2,3) if mode=='joint' else [0]:
                omega=gap+j*np.pi/duration
                h=bare.copy();h[2:,2:]-=omega*np.eye(2)
                if mode=='joint':
                    h[:2,2:]=.0025*x;h[2:,:2]=.0025*x
                ev,U=np.linalg.eigh(h)
                final=U@(np.exp(-1j*ev*duration)*(U.T@a))
                ground=abs(vecc[:,0]@final[2:])**2; sector=np.vdot(final[2:],final[2:]).real
                work=np.vdot(final,bare@final).real-energies_v[0]
                rows.append([duration,mode,j,omega,ground,sector,work])
    with (Path(out)/'forecast.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['duration','drive','j','omega','charged_ground','charged_sector','bare_energy_gain'])
        w.writerows([[*r[:3],*[format(x,'.13g') for x in r[3:]]] for r in rows])
if __name__=='__main__':main(sys.argv[1])
