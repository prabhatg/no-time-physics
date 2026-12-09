"""Two individual published astronomical likelihood summaries, used separately."""
import math,json
from pathlib import Path

def read(key,c,mode,n):
    if key=='gyro':
        if mode!='measured':
            return (0. if mode=='rival' else -39.2),{}
        data=json.loads(Path('measurement.json').read_text())
        m=data['west_east']; sig=data['sigma']
        return m,dict(uncertainty=sig,GR_residual_sigma=(-39.2-m)/sig,zero_spin_residual_sigma=-m/sig,coordinate="west-east only")
    z=c['z'];T0=c['T0']
    if mode!='measured':
        p=.9 if mode=='rival' else 1.
        return T0*(1+z)**p,{}
    d=json.loads(Path('measurement.json').read_text())
    out={}
    gp=[]
    for key,p in [('adiabatic',1.),('beta_0.1',.9)]:
        gT=(1+z)**p
        gz=p*T0*(1+z)**(p-1)
        gp.append((gT,gz))
        var=d['sigma']**2+(gT*c['sigma_T0'])**2+(gz*c['sigma_z'])**2
        out[key]=dict(predicted=T0*gT,residual=T0*gT-d['temperature'],sigma=math.sqrt(var),normalized=(T0*gT-d['temperature'])/math.sqrt(var))
    out['covariance_of_residuals']=d['sigma']**2+gp[0][0]*gp[1][0]*c['sigma_T0']**2+gp[0][1]*gp[1][1]*c['sigma_z']**2
    return d['temperature'],out
