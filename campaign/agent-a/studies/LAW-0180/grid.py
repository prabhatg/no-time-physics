"""Periodic BZ, commensurate transverse probe and unshifted Ward residual."""
from polar import solve
import numpy as np
def side(N,m,r):
    k=2*np.pi*np.arange(N)/N
    y,z=k[:,None],k[None,:]
    sy,sz=np.sin(y),np.sin(z)
    out=np.zeros(4)
    for x in k:
        sx,cx=np.sin(x),np.cos(x)
        M=m+r*(3-cx-np.cos(y)-np.cos(z))
        e=np.sqrt(sx*sx+sy*sy+sz*sz+M*M)
        p=sx*(cx+r*M)
        v2=cx*cx+r*sx*sx
        dia=2*(sx*sx-r*M*cx)/e
        P=2*(v2-p*p/e**2)/e
        out[0]+=(dia-P).sum()
        out[1]+=(P/(4*e**2)).sum()
        for j in (1,2):
            Y,B,E,Q=[np.roll(a,-j,axis=0) for a in (sy,M,e,p)]
            A=v2+(v2*(sx*sx+sy*Y+sz*sz+M*B)-2*p*Q)/(e*E)
            out[1+j]+=(P-2*A/(e+E)).sum()/(4*np.sin(j*np.pi/N)**2)
    return out/N**3*(1 if r else .25)
for r in (1,0):
    ref=solve(.1,64,r)
    for n in (48,96,144,192):
        w,I,a,b=side(n,.1,r)
        kap=(4*a-b)/3
        print('r',r,'side',n,'K0 %.6g I %.10f k1 %.10f k2 %.10f R %.10f c %.9f'%(w,I,a,b,kap,np.sqrt(kap/I)))
    assert abs(kap-ref[2])<2e-5 and abs(I-ref[1])<1e-8
    for m in [.1,.01,.001,.0001,1.e-8]:
        w,I,K,*_=solve(m,64 if m>1e-5 else 104,r)
        c=np.sqrt(K/I)
        k=np.sqrt(m)
        p=np.sin(k)
        M=m+r*(1-np.cos(k))
        v=p*(np.cos(k)+r*M)/np.sqrt(p*p+M*M)
        print('m',m,'c/low %.9f v(sqrt m) %.9f c/v %.9f Coulomb %.9f'%(c/np.sqrt(1+r*m),v,c/v,1/(4*np.pi*I)))
