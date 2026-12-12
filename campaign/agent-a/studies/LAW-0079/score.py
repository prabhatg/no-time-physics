from pathlib import Path
import json,sys
import numpy as np
from itertools import product
from forecast import phase,sq,mul
root=Path(sys.argv[1])
packet=json.loads((root/'records.json').read_text())
p=np.load(root/'predictions.npz')
r=np.load(root/'reference.npz')
err={k:float(abs(r[k]-p[k]).max()) for k in p.files}
joint=np.max([abs(r[k]-p[k]).reshape(len(packet),-1).max(axis=1)
              for k in p.files if k!='field'],axis=0)
q=r['clocks']
z=q/abs(q)
diff=abs(z[:,2]-z[:,0]*z[:,1])
dist=[]
for i in range(0,96,4):
    a,b,c,d=[packet[j][0] for j in range(i,i+4)]
    for n in (1,2):
        for u,v in [(a,c),(b,d)]:
            assert mul(phase(u,n),phase(v,n))==(1,0)
    assert phase(a,1)==phase(b,1)
    sep=sq(tuple(x-y for x,y in zip(phase(a,2),phase(b,2))))
    dist.append(float(sep)**.5)
    assert np.array_equal(p['bat'][i],p['bat'][i+1])
    assert np.array_equal(p['means'][i],p['means'][i+1])
assert max(p['dark'][96:])==0
# Local reduced density matrices after tracing distinguishable charge and supports
branches=list(product(range(3),repeat=3))
def records(labels):
    row=[]
    for c,n in zip(labels,[1,1,2]):
        row.extend([n*(c!=0),n*(c==1),n*(c==2)])
    return row
assert len({tuple(records(x)) for x in branches})==27
# The battery alone is diagonal because orthogonal rails distinguish its levels.
# A B-only terminal phase leaves all diagonal records unchanged.
v=r['vec'].copy()
v[:,[j for j,b in enumerate(branches) if b[2]==1]]*=np.exp(1j/8)
assert np.max(abs(abs(v)**2-abs(r['vec'])**2))<1e-12
B=2*np.sum(v.reshape(-1,3,3,3)[:,:,:,1]*v.reshape(-1,3,3,3)[:,:,:,0].conj(),axis=(1,2))
assert max(abs(B-q[:,2]*np.exp(1j/8)))<1e-10
bridge=[]
for lo,hi,det in r['field']:
    # Four one-excitation alternatives, low and high incident/battery
    free=np.array([lo,hi,lo,hi])
    alt=np.array([lo,hi+det,lo,hi])
    swap=np.eye(4)[[2,3,0,1]]
    src=np.array([1,1,0,0])/np.sqrt(2)
    out=swap@src
    assert np.linalg.norm(swap*free-free[:,None]*swap)==0
    assert np.allclose(abs(out)**2,[0,0,.5,.5])
    assert abs(np.linalg.norm(swap*alt-alt[:,None]*swap,2)-abs(det))<1e-12
    bridge.append([lo,hi,det,det/2])
dct=dict(max_errors=err,passed=int(sum(joint<=1e-10)),contrast_min=float(abs(q).min()),
         pairs=int(sum(d>.001 for d in dist)),split=[min(dist),max(dist)],
         universal_primary=int(sum(diff[:96:4]<=.001)+sum(diff[1:96:4]<=.001)),
         universal_min=float(diff[:96].min()),universal_max=float(diff[:96].max()),
         dark_min=float(r['dark'][:96].min()),dark_max=float(r['dark'][:96].max()),
         bypass=float(abs(B-q[:,2]).min()),battery=r['bat'][0].tolist(),
         means=r['means'][:8:4].tolist(),miss=r['miss'][:8:4].tolist(),
         field=bridge)
(root/'score.json').write_text(json.dumps(dct,indent=2)+'\n')
np.savetxt(root/'routes.csv',np.c_[q.real,q.imag,diff,r['dark'],joint],delimiter=',',
           header='A1re,A2re,Bre,A1im,A2im,Bim,phasor_error,dark,forecast_max')
print(json.dumps(dct,indent=2))
