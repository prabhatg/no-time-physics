import json,zlib
from pathlib import Path
import numpy as np
from contact import bench
def acquire(cfg):
    rng=np.random.default_rng(cfg['seed'])
    for c in cfg['cases']:
        j=c['j'];kernel=bench(j,np.radians(c['theta'])); n=c['n'];m=np.full(n,j,dtype=float);history=[]
        for _ in range(c['depth']):
            before=m.copy();port=np.zeros(n,int)
            for k,rows in kernel.items():
                ix=np.flatnonzero(before==k);pq=np.array([i[2] for i in rows]);q=rng.choice(len(rows),size=len(ix),p=pq/pq.sum())
                port[ix]=np.array([i[1] for i in rows])[q];m[ix]=np.array([i[0] for i in rows])[q]
            # The archived source level is a simulated hidden-value audit. Analysis sees terminal instruments only.
            history.append(m.astype('i1'))
        if cfg['kind_of_meter']=='spring':
            force=c['scale']*(before-m);k,b=cfg['apparatus'][c['material']]
            displacement=force/k
            for _ in range(14):displacement-=(k*displacement+b*displacement**3-force)/(k+3*b*displacement**2)
            true=displacement
        else:
            # An ideal reversible reset actuator raises m in single steps, costing one independently calibrated gap per step.
            remaining=m.copy();true=np.zeros(n)
            while np.any(remaining<j):
                active=remaining<j;true[active]+=c['scale'];remaining[active]+=1
        adc=np.round(1000*(true+rng.normal(0,.006,n))).astype('i2');miss=rng.random(n)<.018
        rec=np.stack([np.where(miss,2,port),np.where(miss,-999,adc)],axis=1).astype('<i2')
        Path(c['name']+'.i16le.z').write_bytes(zlib.compress(rec.tobytes(),9))
        Path(c['name']+'.audit-i8.z').write_bytes(zlib.compress(np.stack(history).tobytes(),9))
if __name__=='__main__':acquire(json.loads(Path('inputs.json').read_text()))
