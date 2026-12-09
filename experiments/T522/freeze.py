import json, numpy as np
from pathlib import Path
from contact import analytic
def truth(c):
    dist={(m,False): float(w) for m,w in c.get('states',[[c['j'],1]])}
    j=c['j']; angle=np.radians(c['theta']); visibility=c.get('visibility',1.); phi=np.radians(c.get('phi',0.))
    trajectory=[]
    for t in range(c.get('depth',1)):
        p=r=both=up=0.; new={}
        for (m,flag),w in dist.items():
            for n,b,x in analytic(j,m,np.pi-angle if flag else angle,visibility,phi):
                if x<=1e-15: continue
                v=w*x
                # Feedback uses the actual optical bit. A missing electrical tag leaves the probe unflipped.
                trigger=(.969*(.988 if b else .012)) if c.get('feedback') else 0.
                for f,prob in [(True,trigger),(False,1-trigger)]:
                    if prob: new[n,f]=new.get((n,f),0.)+v*prob
                p+=v*b; r+=v*(n<m); both+=v*b*(n<m); up+=v*(n>m)
        trajectory.append(dict(port=p,loss=r,both=both,gain=up,cov=both-p*r))
        dist=new
    return trajectory
def predictions():
    cfg=json.loads(Path('inputs.json').read_text())
    data={}
    for c in cfg['cases']:
        items=truth(c); pred=items[-1]; theta=np.radians(c['theta'])
        rigid=(1-c.get('visibility',1.)*np.cos(np.radians(c.get('phi',0.)))*np.cos(theta))/2
        rivals={'rigid':dict(port=rigid,loss=0.,both=0.,cov=0.),'reset':items[0],
                'independent':dict(**{k:pred[k] for k in ('port','loss')},both=pred['port']*pred['loss'],cov=0.)}
        if c.get('rival')=='open-loop':
            rivals['open-loop']=truth(dict(c,feedback=False))[-1]
        if c.get('rival')=='fixed-spin':
            fixed=dict(c,j=1); rivals['fixed-spin']=truth(fixed)[-1]
        if c.get('rival')=='matched-mean':
            surrogate=dict(c,states=[[0,1.]]); rivals['matched-mean']=truth(surrogate)[-1]
        data[c['name']]=dict(candidate=pred,rival=rivals[c.get('rival','rigid')],trajectory=items)
    return data
if __name__=='__main__': Path('forecasts.json').write_text(json.dumps(predictions(),indent=2)+'\n')
