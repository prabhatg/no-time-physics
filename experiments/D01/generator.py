"""Coordinate-bearing generator and scoring truth; outside the reader's interface."""
import numpy as np
from reader import Order


def sample(seed,mean):
    rng=np.random.default_rng(seed)
    return rng.random((rng.poisson(mean),2))


def markers(length,rapidity,shape,center=(.5,.5)):
    d=length*np.exp([rapidity,-rapidity]);d[1]*=(1 if shape=='timelike' else -1)
    return np.stack((center-d/2,center+d/2))


def lengths(coords):
    return np.sqrt(abs(np.prod(coords[1]-coords[0])))


def materialize(points,pairs,seed,warp='none'):
    # Hand off a complete anonymous order table. No coordinates or endpoint
    # ranks are present in the interface consumed by reader.read().
    coords=np.concatenate((points,np.array([[0.,0.],[1.,1.]]),*pairs))
    if warp=='boost':coords=coords*np.exp([.9,-.9])
    elif warp=='scale':coords=3*coords
    elif warp=='distort':coords=coords**2
    n=len(points); ids=np.random.default_rng(seed).permutation(len(coords)); array=coords[ids]
    inv=np.argsort(ids); sample_mask=int.from_bytes(np.packbits(ids<n,bitorder='little').tobytes(),'little')
    # Chunk construction bounds temporary memory even at the high density.
    def build(less):
        rows=[]
        for i in range(0,len(coords),192):
            v=array[i:i+192]
            if less: block=(v[:,0,None]<array[:,0])&(v[:,1,None]<array[:,1])
            else: block=(v[:,0,None]>array[:,0])&(v[:,1,None]>array[:,1])
            packed=np.packbits(block,axis=1,bitorder='little')
            rows.extend(int.from_bytes(row.tobytes(),'little') for row in packed)
        return tuple(rows)
    order=Order(build(False),build(True))
    labels=[tuple(map(int,inv[k:k+2])) for k in range(n+2,len(coords),2)]
    return order,sample_mask,int(inv[n]),int(inv[n+1]),labels,coords
