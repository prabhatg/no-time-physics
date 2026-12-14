import json,sys
import numpy as np
from pathlib import Path
root=Path(sys.argv[1])
P=np.load(root/'forecasts.npz')
T=np.load(root/'reference.npz')['values']
def c(z):return z[...,0]+1j*z[...,1]
def ph(z):return z/abs(z)
def peaks(X):
    V=X.reshape(36,2,3,-1)
    g=V[:,:,0,0]
    e=1-V[:,:,1,0]
    mount=V[:,:,:,4]
    contrast=abs(c(V[:,:,2,1:3]))
    passed=(g>1e-5)&(e>1e-5)&(mount.min(axis=2)>1e-5)&(contrast>.05)
    return dict(excitation=g.min(),deexcitation=e.min(),mount=mount.min(),
                contrast=contrast.min(),passed=int(passed.sum()),
                pulse=np.max(abs(g[1::2]-g[::2]),axis=0).tolist())
out={'reference':peaks(T)}
for key in ['64','128']:
    x=P[key]
    diff=x[:,:8]-T
    err=np.c_[abs(diff[:,0]),abs(c(diff[:,1:3])),abs(diff[:,3:])]
    passed=np.all(err<=[.002,.002]+[.003]*5,axis=1)&(x[:,-1]<=1e-10)
    f,g,a,b=P['m'+key].T
    mismatch=b-a*g/f
    meter=x[:,9:12].sum(axis=1)-x[:,5:8].sum(axis=1)
    assert np.max(abs(meter-(x[:,8]-x[:,3]-x[:,13]+x[:,12])))<1e-10
    out[key]=dict(maxima=err.max(axis=0).tolist(),passed=int(sum(passed)),
               joint=int(passed.reshape(36,6).all(axis=1).sum()),
               balance=max(x[:,-1]),positive=peaks(x),
               work=[x[:,5:8].min(),x[:,5:8].max()],
               vacuumGroundTotal=x.reshape(36,2,3,-1)[::2,:,0,5:8].reshape(-1,3).sum(axis=1).min(),
               meterMax=max(abs(meter)),meterSplit=int(sum(abs(meter)>1e-10)),
               scaleErr=mismatch.tolist(),modePairs=P['m'+key].tolist())
    np.savetxt(root/('errors'+key+'.csv'),err,delimiter=',',
               header='population,coherence,field,mount,work1,work2,work3')
ramsey=c(T.reshape(36,2,3,8)[:,:,2,1:3])
transfer=c(P['transfer'])
error=abs(transfer-ramsey)
rival=abs(ph(ramsey[:,0])**2-ph(ramsey[:,1]))
bypass=abs(ramsey[:,1]*(np.exp(1j/8)-1))
out['clocks']=dict(maxError=error.max(),passed=int((error.max(axis=1)<=1e-9).sum()),
                 naivePass=int(sum(rival<=.002)),naiveMin=rival.min(),naiveMax=rival.max(),
                 bypassMin=bypass.min())
np.savetxt(root/'clocks.csv',np.c_[error,rival,bypass],delimiter=',',header='A,B,naive,bypass')
s=json.dumps(out,indent=2)+'\n'
(root/'scores.json').write_text(s)
for k,row in out.items():
    print(k,{a:b for a,b in row.items() if a!='modePairs'})
