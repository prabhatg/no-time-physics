import json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from io_study import ROOT,read,write
PAULI={'X':np.array([[0,1],[1,0]],complex),'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1.,-1.])}
V={a:np.eye(3)[j] for j,a in enumerate('XYZ')}
def rotate(initial,axisangle):
    t=np.linalg.norm(axisangle)
    if t==0:return initial
    k=axisangle/t
    return np.cos(t)*initial+np.sin(t)*np.cross(k,initial)+(1-np.cos(t))*np.dot(k,initial)*k
def main(out):
    cfg=json.loads((ROOT/'inputs.json').read_text())
    energy=float(next(r['energy_before'] for r in read(ROOT/'T32_source_ledger.csv') if r['case']=='normal' and r['site']=='3'))/2
    ticks=float(read(ROOT/'G95_fitted.csv')[0]['A_period'])
    cal=[];gaps={}
    for mat,vals in cfg['mechanical_gaps'].items():
        for axis,g in vals.items():
            h=cfg['offsets'][mat]*np.eye(2)+g*energy*PAULI[axis]/2
            norms,vectors=np.linalg.eigh(PAULI[axis])
            e=np.diag(vectors.conj().T@h@vectors).real
            measured=(e[1]-e[0])/energy;gaps[mat,axis]=measured
            cal.append(dict(material=mat,axis=axis,E_minus=e[0],E_plus=e[1],signed_gap_over_E0=measured,E0=energy,fronts_per_tick=ticks))
    write(out,'mechanical.csv',cal)
    I=gaps['A','Z']*4/ticks
    # Independent Ramsey read of the one calibrated matter pulse only.
    init=np.ones(2)/np.sqrt(2)
    h=cfg['offsets']['A']*np.eye(2)+cfg['mechanical_gaps']['A']['Z']*PAULI['Z']/2
    f=expm(-1j*h*(4/ticks)/cfg['action_unit_hbar'])@init
    contrasts={}
    for axis in ('X','Y'):
        plus=(np.eye(2)+PAULI[axis])/2
        p=np.vdot(f,plus@f).real
        contrasts[axis]=2*p-1
    alpha=np.arctan2(contrasts['Y'],contrasts['X'])/I
    write(out,'calibration.csv',[dict(action=I,X=contrasts['X'],Y=contrasts['Y'],fitted_alpha=alpha,unit='radians_per_E0_tick')])
    rows=[]
    for name,mat,initial,word in cfg['cases']:
        for model in ('shared','wrong_B','ignore_order'):
            r=V[initial].copy(); action=np.zeros(3)
            for axis,n in word:
                vec=alpha*gaps[mat,axis]*n/ticks*V[axis]
                if model=='wrong_B' and mat=='B':vec*=.8
                if model=='ignore_order':action+=vec
                else:r=rotate(r,vec)
            if model=='ignore_order':r=rotate(r,action)
            rows.append(dict(case=name,material=mat,model=model,**{axis+sign:(1+mul*r[j])/2 for j,axis in enumerate('XYZ') for sign,mul in [('plus',1),('minus',-1)]}))
    write(out,'forecast.csv',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
