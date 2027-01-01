"""Noiseless end-to-end controls for the shared pixel reducer, independent synthetic inputs."""
from contextlib import redirect_stdout
from io import StringIO
import json, numpy as np
from math import log
from reduce import tabular
L=8208.
w=np.arange(8050.,8400.,.8)
low,high=.31,.58
# Direct predicted emitter redshifts, in the order O(x), N(ax), N(x), O(bx)
zs=[low,high,.650285401,.261862651,.249782808,.659207211]
rows=[dict(Z=z,FIBERID=i+1,CLASS='GALAXY',ZWARNING=0) for i,z in enumerate(zs)]
for mode in ('transparent','common','gain','absorber','linear','population'):
    arr=[]
    for j,z in enumerate(zs):
        s=1+z
        if j<2:
            f=1.+(w-L)*.0002
            if mode=='common':f*=np.where(w<L,1.3,1.)
            if mode=='gain':f*=np.where(w<L,s,1.)
            if mode=='absorber':f*=np.where(w<L,1.,1./s)
            if mode=='linear':f+=(-1)**j*(w-L)*.004
            if mode=='population' and j==1:f*=np.where(w<L,1.58/1.31,1.)
        else:
            f=np.ones_like(w)
            ls=[4960.295,5008.239] if j in [2,5] else [6549.86,6585.27,6564.614]
            for e,h in zip(ls,[-1.,3.,8.]):
                u=np.log(w/(s*e))*299792.458/140
                f+=h*np.exp(-u*u/2)/(np.sqrt(2*np.pi)*(140/299792.458)*w)
        arr.append(f)
    y=np.array(arr)
    iv=np.ones_like(y)
    iv[0,::11]=0
    buf=StringIO()
    with redirect_stdout(buf):tabular('boss',0,0,w,y,iv,np.zeros_like(y),rows)
    r=json.loads(buf.getvalue().split(' ',1)[1])
    a,b=r[4]
    d=log(b[2]*a[5]/(b[5]*a[2]))
    assert abs(d-(0 if mode in ['transparent','common','linear'] else log(1.58/1.31)))<5e-8
    for v in r[5]:
        assert v[0]==1 and abs(v[1]+1)<1e-7 and abs(v[2]-3)<1e-7
    print(mode,'contrast %.7f'%(0. if abs(d)<1e-8 else d),'signed flux fits 4')
