"""Independent same-detector calibration after the registered area forecast failed."""
import csv
import numpy as np
from bench import moment
from record import ROOT,write
with (ROOT/'observations.csv').open() as f:
    raw=list(csv.DictReader(f))
rows=[]
for K in (0.,.75):
    w,plus,*_=moment(3,K,0)
    _,minus,*_=moment(3,K,np.pi)
    center=(plus+minus)/2
    for A in (.8,.8+2*np.pi/.8):
        sel=[r for r in raw if float(r['K'])==K and abs(float(r['area'])-A)<1e-9]
        ph=[(np.angle((float(r['M_0'])-center)-1j*(float(r['M_90'])-center))-np.angle(w))%(2*np.pi) for r in sel]
        b1,b2=map(lambda r:float(r['field']),sel)
        aliases=[(ph[0]+2*np.pi*l)/b1 for l in range(-2,4)]
        matches=[a for a in aliases if abs(w)>1e-9 and 0<=a<=10 and abs(np.exp(1j*b2*a)-np.exp(1j*ph[1]))<1e-7]
        ans=matches[0] if len(matches)==1 else -1
        rows.append(dict(K=K,true_area=A,calibrated_midpoint=center,contrast=plus-minus,
                         alias_count=len(matches),recovered_area=ans,area_error=abs(A-ans) if ans>=0 else -1))
write("calibrated-area.csv",rows)
