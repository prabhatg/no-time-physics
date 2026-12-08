import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from io_study import ROOT,write
def main(out):
    inp=json.loads((ROOT/'inputs.json').read_text());gain0=inp['spin_material_gain'];k0=inp['rest_capture_rate']
    cal=[]; fit=None
    for d in (1.,0.,.5):
        X=quad(lambda t:k0*np.exp(-k0*t)*np.cos(d*gain0*t),0,np.inf,epsabs=1e-12)[0]
        Y=quad(lambda t:k0*np.exp(-k0*t)*np.sin(d*gain0*t),0,np.inf,epsabs=1e-12)[0]
        if fit is None:fit=k0*Y/X
        cal.append(dict(dial=d,X=X,Y=Y,fit_gain=fit,fit_error=abs(complex(X,-Y)-k0/(k0+1j*d*fit))))
    write(out,'calibration.csv',cal);forecast=[]
    for case,g,k,launch in inp['cases']:
        c1=k*k/(k*k+g*g);c2=k*k/(k*k+4*g*g)
        p=np.array([3/8+c1/2+c2/8,(1-c2)/4,3/8-c1/2+c2/8])
        if launch==2:p=p[::-1]
        for j,site in enumerate(inp['source_sites']):
            forecast.append(dict(case=case,site=site,record_mass=p[j],energy_change=2*(p[j]-int(j==launch)),clock_weak=p[2]/k,waiting_rival=1/k))
    write(out,'forecast.csv',forecast)
if __name__=='__main__':main(Path(sys.argv[1]))
