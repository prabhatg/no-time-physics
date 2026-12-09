"""Clebsch-Gordan channel expressed as spin-index Kraus blocks."""
import json
from pathlib import Path
import numpy as np

def spin(s):
    th,ph=np.deg2rad(s)
    return np.array([np.cos(th/2),np.exp(1j*ph)*np.sin(th/2)])
def kraus(j,axis,delta):
    m=np.arange(-j,j+1);D=len(m);d=2*j+1; I=np.eye(D)
    jp=np.diag(np.sqrt(j*(j+1)-m[:-1]*(m[:-1]+1)),k=-1); z=np.diag(m)
    e=np.exp(1j*np.radians(delta)); diag=(j+1+j*e)*I/d; k=(1-e)/d
    a,b=spin(axis); arm=[a*(diag+k*z)+b*k*jp.T,b*(diag-k*z)+a*k*jp]
    return [[(amp*I+(-1)**port*u)/2 for amp,u in zip((a,b),arm)] for port in (0,1)]
def obs(c,rival):
    j=c['j']; D=int(2*j+1);rho=np.zeros((D,D),complex);rho[-1,-1]=1
    pumps=c['pumps'][::-1] if rival=='reverse' else c['pumps']
    for axis in pumps:
        ops=kraus(j,axis,180);rho=sum(k@rho@k.conj().T for ks in ops for k in ks)
        if rival=='project' or c.get('mark'): rho=np.diag(np.diag(rho))
    out=[sum(k@rho@k.conj().T for k in ks) for ks in kraus(j,c['read'],c['phase'])]
    rates=np.stack([np.diag(r).real for r in out]);p=rates[1].sum(); t=rates[:,-1].sum();both=rates[1,-1]
    return dict(port=p,top=t,both=both,cov=both-p*t)
if __name__=='__main__':
    cfg=json.loads(Path('inputs.json').read_text())
    Path('forecasts.json').write_text(json.dumps({c['name']:{'candidate':obs(c,None),'rival':obs(c,cfg['rival'])} for c in cfg['cases']},indent=2)+'\n')
