import numpy as np
from scipy.linalg import expm
from routing import c,p,w,kernel
e=p**4
def trial(n):
    g=np.arange(1,n+1,dtype=float)
    A=np.diag(np.sqrt(g*(n+1-g)),-1)
    U=expm(np.arcsin(np.sqrt(e))*(A-A.T))
    a=np.sqrt(c)*e**.75*np.eye(n+1)[0]
    b=U.T@(np.pad(w,(0,n))[:n+1]*(U@a))
    # real displacements in x and p, apply x then p then inverses, with negative p
    u=np.zeros(n+1);v=u.copy()
    angle=0
    peak=0
    for dx,dy in [(a,0),(0,-b),(-a,0),(0,b)]:
        angle+=np.sum(dy*u-dx*v)/2
        u+=dx;v+=dy
        peak=max(peak,(u@u+v@v)/2)
    assert np.max(abs(U.T@U-np.eye(n+1)))<1e-11
    assert max(abs(u))+max(abs(v))<1e-11
    assert abs(angle+kernel(e)[n])<1e-11
    return angle,peak
if __name__=='__main__':
    print('layer, phase, peak coherent occupation')
    for j in range(13):
        print(j,*('%.11f'%x for x in trial(j)))
