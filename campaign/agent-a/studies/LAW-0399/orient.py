"""Recompute alignment contrasts. Optional argument is the original RawData directory."""
import numpy as np
from pathlib import Path
from scipy.io import loadmat
from hashlib import sha256
import sys
files=['GS_Delta_1','GS_Delta_1p7','ES_Delta_1','ES_Delta_1p7']
def compress(root):
    out=['# Joshi et al. Zenodo 8279583 CC BY 4.0. First 5 axes then 5 adjacent-product sums, 10 bonds per class, 200 strings.']
    for tag in files:
        f=Path(root)/('dataRawParam_'+tag+'.mat')
        out.append('# '+tag+' '+sha256(f.read_bytes()).hexdigest())
        a=loadmat(f,simplify_cells=True)
        code=a['combtomohistory'].astype(int)
        assert np.all(code[:,:-5]==code[:,5:]) and code.shape==(243,51)
        bits=a['combdatasorted'].astype(np.int64)
        assert bits.shape==(243,201) and (bits[:,0]==np.arange(243)).all()
        d=bits[:,1:]^(bits[:,1:]>>1)
        spinprod=1-2*((d[:,:,None]>>np.arange(50))&1)
        grouped=spinprod.reshape(243,200,10,5).sum((1,2))
        out+=[' '.join(map(str,line)) for line in np.c_[code[:,:5],grouped]]
    return '\n'.join(out)+'\n'

path=Path('orient.txt')
if len(sys.argv)>1:
    s=compress(sys.argv[1])
    if path.exists():assert path.read_text()==s
    else:path.write_text(s)

def stats(row):
    m=row[:,:5]-1
    prod=row[:,5:]/2000
    score={};weights={};terms={}
    for a in (1,-1):
        for j in range(5):
            b=m[:,(a*np.arange(6)+j)%5]
            sign=1-2*((b[:,1:]+b[:,:-1])%2)
            same=(b[:,1:]//2==b[:,:-1]//2)
            assert same.sum()==same.size//3
            eq,diff=[(sign*prod)[mask].mean() for mask in (same,~same)]
            key=(a,j)
            score[key]=eq-diff
            terms[key]=(eq,diff)
            weights[key]=sign*np.where(same,3.,-1.5)/5
            assert abs(np.mean(np.sum(prod*weights[key],axis=1))-score[key])<1e-10
    true=(-1,0)
    print('winner',min(score,key=score.get),'equal unequal in literal and reflection',*('%.6f'%v for k in [(1,0),true] for v in terms[k]))
    print('map shift score gap family95_lower')
    for k in score:
        # A shot's contrast difference ranges over an interval of width 2 L1.
        width=2*abs(weights[k]-weights[true]).sum(1)
        rad=np.sqrt(np.mean(width**2)*np.log(27/.05)/(2*243*200))
        gap=score[k]-score[true]
        print(*k,'%.6f %.6f %.6f'%(score[k],gap,gap-rad))
for name,data in zip(files,np.loadtxt(path,dtype=int).reshape(4,243,10)):
    print(name)
    stats(data)
