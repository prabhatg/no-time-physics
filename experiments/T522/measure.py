"""Acquire synthetic port and pointer records independently of the closed forecasts."""
import json,zlib
from pathlib import Path
import numpy as np
from contact import bench

def pointer(delta,rng):
    # A spring of stiffness 4 force/length moves 0.25 length per force unit.
    # ADC reads in 1/128 length units. Positive angular momentum loss is a positive mark.
    adc=np.rint((32*np.asarray(delta))+rng.normal(0,6.5,len(delta))).astype(np.int16)
    adc[rng.random(len(adc))<0.025]=-999
    return adc

def optical(port,rng):
    d=np.logical_xor(port,rng.random(len(port))<0.012).astype(int)
    d[rng.random(len(port))<0.031]=2
    return d

def acquire():
    cfg=json.loads(Path('inputs.json').read_text()); rng=np.random.default_rng(cfg['seed'])
    caln=cfg.get('caln',32000)
    pcal=np.array([np.bincount(optical(np.full(caln,i),rng),minlength=3) for i in range(2)])
    # Known signed static loads drive independent pointer calibration. Readings retained.
    rcal=np.array([pointer(np.full(caln,i),rng) for i in [-1,0,1]])
    Path('pointer-calibration.i16le.z').write_bytes(zlib.compress(rcal.astype('<i2').tobytes(),9))
    phase=np.array([np.sum(rng.random(caln)<p) for p in [0.,1.,.5]])
    Path('calibration.json').write_text(json.dumps(dict(port_counts=pcal.tolist(),static_loads=[-1,0,1],
        trials_per_load=caln,phase_negative_counts=phase.tolist(),phase_checks=['aligned bright plus sector',
        'prepared minus sector in reference interferometer','same sector with quadrature offset'],
        phase_counts_pre_detector=True,mark_pitch_ADC=32,force_per_mark=1,compliance=.25),indent=2)+'\n')
    out={}
    for c in cfg['cases']:
        size=c['n']; j=c['j']; states=c.get('states',[[j,1.]])
        m=rng.choice([x[0] for x in states],p=[x[1] for x in states],size=size)
        switch=rng.integers(0,2,size=size)
        kernel=bench(j,np.radians(c['theta']),c.get('visibility',1.),np.radians(c.get('phi',0.)))
        back=bench(j,np.pi-np.radians(c['theta']),c.get('visibility',1.),np.radians(c.get('phi',0.)))
        flag=np.zeros(size,bool)
        rec=[]
        for t in range(c.get('depth',1)):
            init=m.copy(); port=np.zeros(size,int)
            for (label,val),rows in {(label,val):rows for val,ops in [(False,kernel),(True,back)] for label,rows in ops.items()}.items():
                ix=np.flatnonzero((init==label)&(flag==val))
                if not len(ix): continue
                weights=np.array([r[2] for r in rows]); s=rng.choice(len(rows),size=len(ix),p=weights/weights.sum())
                m[ix]=np.array([r[0] for r in rows])[s]; port[ix]=np.array([r[1] for r in rows])[s]
            observed_port=optical(port,rng)
            flag=(observed_port==1) if c.get("feedback") else np.zeros(size,bool)
            raw=pointer(init-m,rng)
            # Both source axes make the stated angle with the common input; opposite azimuthal signs
            # cancel in these populations by axial symmetry. The switch is independently recorded.
            rec.append(np.stack([switch,observed_port,raw],axis=1).astype('<i2'))
        Path(c['name']+'.i16le.z').write_bytes(zlib.compress(np.stack(rec).tobytes(),9))
if __name__=='__main__': acquire()
