"""Finite two-mode Gibbs ensemble; matched forward and reverse optical contacts."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import write_rows
import numpy as np
from actuator import G,pulse
from optics import optical,readout_mixture
def run():
    rows=[]
    for N in [2,5]:
        for beta in [0.,3.,12.]:
            gap=.04;weights=np.exp(-beta*gap*np.arange(N+1));weights/=sum(weights)
            ds=[optical(N=N,n=n,area=.6) for n in range(N+1)]
            F=sum(w*d['return_yield'] for w,d in zip(weights,ds))
            # Paired reverse transition from n-1 at reversed detuning and conjugate coupling.
            R=sum(weights[n-1]*abs(pulse(gap,G*np.sqrt(n*(N-n+1)),.6,False))**2 for n in range(1,N+1))
            pred=np.exp(-beta*gap)
            assert abs(F/R-pred)<1e-12
            d=readout_mixture(ds,weights)
            rows.append(dict(N=N,beta=beta,forward_return=F,reverse_return=R,ratio=F/R,
                expected_ratio=pred,miss=d['miss'],source_spent=d['source_spent'],recoil_work=d['recoil_work'],
                external_work=d['external_work'],clock_reunion_error=d['reunion_error']))
    return rows

if __name__=='__main__':
    write_rows(sys.argv[1],run())
