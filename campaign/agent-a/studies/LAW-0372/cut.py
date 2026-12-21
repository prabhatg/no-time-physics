"""Independent timelike scalar-channel cut by explicit physical polarizations and gamma matrices."""
import numpy as np
from numpy.polynomial.legendre import leggauss
I=np.eye(2); Z=I*0
s=[np.array(m) for m in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
gam=np.array([np.block([[I,Z],[Z,-I]])]+[np.block([[Z,m],[-m,Z]]) for m in s])
def slash(p): return np.einsum('i,ijk->jk',p*[1,-1,-1,-1],gam)
def calc(r,n,E,g=1):
    b=np.sqrt(1-r)
    p=E*np.array([1,0,0,b]);ps=slash(p)
    axes=np.eye(3)[:2]
    y,w=leggauss(n)
    tab=np.zeros((4,5))
    for bin in range(4):
        for i in range(n):
            c=(y[i]+1+2*bin)/4-1
            x=(1+b*c)/2
            for theta in np.arange(8)*np.pi/4:
                z=np.sqrt(r*(1-c*c))
                k=E/2*np.array([2*x,z*np.cos(theta),z*np.sin(theta),b+c])
                ks=slash(k)
                assert abs(k[0]-np.linalg.norm(k[1:]))<1e-11
                v=k[1:]/k[0]
                t=np.array([-np.sin(theta),np.cos(theta),0])
                pol=np.array([t,np.cross(v,t)])
                J=2*(p[0]*k[0]*(axes@pol.T)+np.cross(p[1:],axes)@np.cross(k[1:],pol).T)
                photons=np.sum(J**2,axis=1)
                J0=(p[0]+k[0])*gam[0]
                J1=J0+.5*(ps+ks)
                values=np.array([*(np.trace(ps@A@ks@A).real/2 for A in (J1,J0)),*photons,16*p[0]**2*k[0]**2])/E**4
                # Full off-shell convention and a reduced vertex differ by inverse legs.
                exact=[(1+x)**2*(4*x-r)+2*(1+x)*x*r+r*r/4,
                       (1+x)**2*(4*x-r),*[4*((2*x-r/2)**2-r*(k[j]/E)**2) for j in (1,2)],16*x*x]
                assert np.max(abs(values-exact))<1e-9,(r,x,values,exact)
                tab[bin]+=values*w[i]*g*g/64
    return tab
if __name__=='__main__':
    print('denominator full_D reduced_D photon_X photon_Y scalar D-X four bin integrals')
    for d in [16,256,4096]:
        a=calc(1/d,32,1.)
        b=calc(1/d,64,2.)
        assert np.max(abs(a-b))<1e-9
        vals=b.sum(axis=0)
        if d==4096:assert np.max(abs(vals-np.array([17,17,16,16,16])/3))<.01
        diff=b[:,0]-b[:,2]
        print(d,*['%.10f'%x for x in [*vals,sum(diff),*diff]])
    assert np.max(abs(calc(1/16,8,1.,0)))==0
    print('null coupling exact')
