import cmath
from math import sqrt
from transfer import A,K,LAG,M,R,T,histories,write

def measure(pulses):
    # Independent kinematics with the two free arms closed, in a uniform differential field.
    # Integrate the acceleration on successive intervals and sample the laser-phase positions.
    events=sorted([(t,'release',n) for t,n in pulses if t<=2*T]+[(T,'laser',0),(2*T,'laser',0)])
    last=z=v=area=g=q=0.
    measured=[]
    for t,event,n in events:
        dt=t-last
        z+=v*dt+0.5*g*dt*dt
        v+=g*dt
        area+=g*dt
        if event=='laser':
            measured.append(z)
        else:
            q+=n
            e=q*.00572
            g=.5*(e*sqrt(1-2*M/A)+e*e/(2*A))/R**2
        last=t
    phase=K*(measured[1]-2*measured[0])
    return area/T,phase

if __name__=='__main__':
    results=[]
    for (world,route),paths in sorted(histories('source-profile.csv','local_elapsed').items()):
        clock=phase=0.
        fringe=0j
        for w,p in paths:
            c,y=measure(p)
            clock+=w*c
            phase+=w*y
            fringe+=w*cmath.exp(1j*y)
        results.append(dict(world=world,route=route,normalized_clock=clock,phase=phase,real=fringe.real,imag=fringe.imag,visibility=abs(fringe)))
    write('observations.csv',results)
