"""Crossing of the radial energy centroid. Linear normalization from transported quanta."""
from gravity import grid
from transfer import Setup,table
import numpy as np
from multiprocessing import Pool
def evolve(args):
    L,s,weak=args
    c=Setup(sender=s)
    h0=1e-8 if weak else c.energy*c.m
    start=[5.,9.][s];direction=[-1,1][s]
    rhs,launch=grid(L)
    y=launch(start,h0,direction)
    dt=1.5/L
    a0=rhs(y,True)[1]
    times=np.zeros(2);drift=0
    for j in range(4*L):
        k,a=rhs(y,True)
        p=rhs(y+dt*k/2);q=rhs(y+dt*p/2);m=rhs(y+dt*q)
        y=y+dt/6*(k+2*p+2*q+m)
        b=rhs(y,True)[1];drift=max(drift,abs(b[0]-a0[0]))
        if direction*(b[4]-7)<=0:
            r=(7-a[4])/(b[4]-a[4])
            times+=dt*r*(a[2:4]+.5*r*(b[2:4]-a[2:4]))
            assert drift<1e-8
            return [L,s,int(weak),h0,a0[0],a0[4],a0[5],(j+r)*dt,*times,drift]
        times+=dt*(a[2:4]+b[2:4])/2
    raise ValueError('crossing')
if __name__=='__main__':
    f,w=table('radial','L sender weak energy ADM initialCentroid initialFlux t tauA tauB drift')
    with Pool(4) as pool:
        rows=pool.map(evolve,[(L,s,b) for L in (512,1024) for s in (0,1) for b in (True,False)])
    for r in rows:w(r)
    for a,b in zip(rows[::2],rows[1::2]):print(*a[:2],'strong minus weak',*(np.array(b[7:10])-a[7:10]))
    f.close()
