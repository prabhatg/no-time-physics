"""Retarded full-site tight-binding solution. No isolated calibrations or port graph solver."""
import numpy as np


def reference(k,arms):
    # Independent graph numbering: interiors first in incoming word order, junctions last.
    n=2+sum(map(len,arms))
    left,right=n-2,n-1
    h=np.zeros((3*n,3*n))
    def index(site,material):
        return n*material+site
    def connect(p,q):
        for material in range(3):
            i,j=index(p,material),index(q,material)
            h[i,j]-=1.
            h[j,i]-=1.
    pos=0
    for word in arms:
        last=left
        for contact in word:
            connect(last,pos)
            if contact!='.':
                branch={'A':(1,2/3),'B':(2,1.)}[contact]
                i,j=index(pos,0),index(pos,branch[0])
                h[i,j]=h[j,i]=branch[1]
            last=pos
            pos+=1
        connect(last,right)
    ext=[index(site,m) for site in (left,right) for m in range(3)]
    energy=-2*np.cos(k)
    lead=np.cos(k)+1j*np.sin(k)
    effective=energy*np.eye(3*n)-h.astype(complex)
    effective[ext,ext]+=lead
    incident=np.zeros((3*n,6),complex)
    incident[ext,:]=2j*np.sin(k)*np.eye(6)
    wave=np.linalg.solve(effective,incident)
    return wave[ext]-np.eye(6),np.linalg.cond(effective)
