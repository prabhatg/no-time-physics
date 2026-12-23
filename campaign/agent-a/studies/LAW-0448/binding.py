"""Exploratory. A breathing quadrupole coupled reciprocally to one tensor mode."""
import numpy as np
def simulate(g=.2):
    M=np.array([[1.,g],[g,1.]])
    K=2*np.eye(2)
    D=np.linalg.solve(M,K)
    vals=np.linalg.eigvalsh(D)
    assert vals.min()>0 and vals.max()<4
    z=np.zeros((1026,2))
    z[0,0]=.1
    z[1]=z[0]-.5*D@z[0]
    for n in range(1,len(z)-1):
        z[n+1]=2*z[n]-z[n-1]-D@z[n]
    dz=np.diff(z,axis=0)
    energy=((dz@M*dz).sum(axis=1)+(z[1:]@K*z[:-1]).sum(axis=1))/2
    assert np.ptp(energy)<1e-12
    U=np.zeros((len(z),9))
    U[:,4]=z[:,0]
    U0=np.zeros(9)
    U0[3:6]=1.
    dx=lambda u:np.roll(u,-1,axis=1)-u
    div=lambda u:u-np.roll(u,1,axis=1)
    rho=U0+div(dx(U))
    J=-np.diff(dx(U),axis=0)
    S=np.diff(U,n=2,axis=0)
    assert np.max(abs(np.diff(rho,axis=0)+div(J)))<1e-14
    assert np.max(abs(np.diff(J,axis=0)+dx(S)))<1e-14
    assert np.min(rho[1:-1]-abs(S))>=0
    assert np.max(abs(rho@(np.arange(9)-4.)**2-2-2*z[:,0]))<1e-12
    return vals,z,energy
if __name__=='__main__':
    for g in (0.,.2):
        vals,z,E=simulate(g)
        print('g %.2f eigenvalues %.7f %.7f energy %.7f max_abs_wave %.7f'%(
            g,*vals,E[0],abs(z[:,1]).max()))
        if g:
            print('phase rates',*['%.7f'%(2*np.arcsin(np.sqrt(x)/2)) for x in vals])
            assert abs(z[:,1]).max()>.08
