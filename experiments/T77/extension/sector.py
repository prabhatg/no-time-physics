"""Passive two-flavour neutral-kaon benchmark in the CP-conserving approximation."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import write_rows
import numpy as np
from scipy.linalg import expm
from actuator import trial
from ranging import visit
def run():
    rows=[]
    for v in [.4,.6]:
        for P in [-.6,0.,.6]:
            t,_,back=visit(v,8.,P,10*v,0.,False);tau=(t+back)*np.sqrt(1-v*v)*1e-11
            d=trial(v=v,P=P,flight=t/10)
            V=np.array([[1,1],[1,-1]])/np.sqrt(2)
            eig=np.array([-0.5j/8.954e-11,5.293e9-.5j/5.116e-8])
            state=expm(-1j*tau*(V@np.diag(eig)@V.T))@np.array([1.,0.])
            a,b=np.exp(-1j*tau*eig);flip=abs((a-b)/2)**2
            survival=(abs(a)**2+abs(b)**2)/2
            assert abs(survival-np.linalg.norm(state)**2)<1e-12 and abs(flip-abs(state[1])**2)<1e-12
            rows.append(dict(v=v,P=P,proper_seconds=tau,flipped_and_returned=d['return_yield']*flip,
                surviving_and_returned=d['return_yield']*survival,returned_but_decayed=d['return_yield']*(1-survival),
                mechanical_miss=d['miss'],external_work=d['external_work'],clock_reunion_error=d['reunion_error']))
    return rows

if __name__=='__main__':
    write_rows(sys.argv[1],run())
