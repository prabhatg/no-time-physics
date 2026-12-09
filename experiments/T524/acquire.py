"""Independent block-matrix apparatus, with early optical emission traced out."""
import json,zlib
from pathlib import Path
import numpy as np

def spin_projector(axis):
    a,b=np.deg2rad(axis);return (np.eye(2)+np.array([[np.cos(a),np.sin(a)*np.exp(-1j*b)],[np.sin(a)*np.exp(1j*b),-np.cos(a)]]))/2
def readout(c):
    j=c['j'];m=np.arange(-j,j+1);d=len(m);v=np.diag(np.sqrt((j-m[:-1])*(j+m[:-1]+1)),k=-1)
    x,y,z=(v+v.T)/2,(v-v.T)/(2j),np.diag(m)
    h=np.kron([[0,1],[1,0]],x)+np.kron([[0,-1j],[1j,0]],y)+np.kron(np.diag([1,-1]),z)
    vals,vec=np.linalg.eigh(h);rho=np.diag([0.]*(d-1)+[1.])
    for step,(axis,phase) in enumerate([(a,180) for a in c['pumps']]+[(c['read'],c['phase'])]):
        U=(vec*np.exp(1j*np.radians(phase)*(vals<0)))@vec.conj().T; joint=np.kron(spin_projector(axis),rho)
        if step<len(c['pumps']):
            mixture=(joint+U@joint@U.conj().T)/2;rho=np.trace(mixture.reshape(2,d,2,d),axis1=0,axis2=2)
            if c.get('mark'): rho=np.diag(np.diag(rho))
        else:
            out=[]
            for sign in (1,-1):
                channel=(np.eye(2*d)+sign*U)/2
                out.extend(np.real(np.diag(channel@joint@channel.conj().T)).reshape(2,d).sum(0))
    p=np.maximum(out,0);return p/p.sum()
def run():
    cfg=json.loads(Path('inputs.json').read_text());rng=np.random.default_rng(cfg['seed'])
    for c in cfg['cases']:
        weights=readout(c);d=int(2*c['j']+1); outcome=rng.choice(len(weights),p=weights,size=c['n']);port=outcome//d; m=outcome%d
        # One ideal common return flag with 2% random deadtime. Retain explicit missing issues.
        miss=rng.random(c['n'])<.02;adc=np.round(32*m+rng.uniform(-3,3,c['n'])).astype('i2')
        rec=np.stack([np.where(miss,2,port),np.where(miss,-999,adc)],axis=1).astype('<i2')
        Path(c['name']+'.i16le.z').write_bytes(zlib.compress(rec.tobytes(),9))
if __name__=='__main__':run()
