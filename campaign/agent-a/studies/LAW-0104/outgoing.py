"""Independent 1D wave equation audit. No analytic field used by the update."""
import numpy as np
import csv

def propagate(rate,n):
    # Speed one, grid spacing = time step. The outgoing front cannot hit the far wall.
    # Compare the wave energy and a detector at x=0.75 to the stored oscillator loss.
    dt=3/n
    t=np.arange(n+1)*dt
    w=np.sqrt(80**2-rate**2/4)
    q=np.sqrt(.1)/w*np.exp(-rate*t/2)*np.sin(w*t)
    p=np.sqrt(.1)*np.exp(-rate*t/2)*np.cos(w*t)-rate*q/2
    e=(p**2+(80*q)**2)/2
    phi=np.zeros(n+4)
    velocity=phi.copy()
    d=n//4
    flux=[0.]
    peak=0.
    for i in range(1,n+1):
        # Leapfrog interior velocities at half steps and displacements at integer steps
        velocity[1:-1]+=np.diff(phi,2)/dt
        velocity[0]=(np.sqrt(rate)*q[i]-phi[0])/dt
        phi+=velocity*dt
        ref=np.sqrt(rate)*q[i-d] if i>=d else 0.
        peak=max(peak,abs(phi[d]-ref))
        flux.append(-velocity[d]*(phi[d+1]-phi[d])/dt)
    # For a right-moving solution use the downstream bond at the new time.
    energy=dt/2*(velocity@velocity)+np.sum(np.diff(phi)**2)/(2*dt)
    return peak,energy,abs(energy-(e[0]-e[-1])),dt*sum(flux),abs(dt*sum(flux)-(e[0]-e[n-d]))

with open('outgoing.csv','w') as file:
    out=csv.writer(file,lineterminator='\n')
    out.writerow('rate,steps,profile_error,wave_energy,loss_error,detector_energy,delayed_error'.split(','))
    for rate in [0,.25,.5]:
        for n in [2048,4096,8192]:
            row=propagate(rate,n)
            print(rate,n,*row)
            out.writerow([rate,n,*row])
            assert row[0]<1e-10
            if rate and n>2048:assert row[2]<previous[2]/3 and row[4]<previous[4]/3
            previous=row
