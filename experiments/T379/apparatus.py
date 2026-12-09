"""A coined walk, homogeneous plane-wave interferometry and material readouts."""
import math
import numpy as np

def dispersion(t,k):
    return math.acos(math.cos(t)*math.cos(k))

def group(t,k):
    return math.cos(t)*math.sin(k)/math.sin(dispersion(t,k))

def root(t,v):
    return math.asin(math.tan(t)*v/math.sqrt(1-v*v))

def unitary(t,k):
    c,s=math.cos(t),math.sin(t)
    return np.diag(np.exp([-1j*k,1j*k]))@np.array([[c,-1j*s],[-1j*s,c]])

def spectral(t,k):
    eig,vec=np.linalg.eig(unitary(t,k))
    ix=np.argmin(eig.imag)
    z=vec[:,ix]
    after=np.array([[math.cos(t),-1j*math.sin(t)],[-1j*math.sin(t),math.cos(t)]])@z
    return -np.angle(eig[ix]),float(abs(after[0])**2-abs(after[1])**2)

def configure(test):
    base=dict(theta=.25,theta2=.8,n=40,v=0.,k=0.,dk=.16,load=.25)
    varies=[(0,0,.18),(.25,.19,.20),(.40,.33,.25),(.50,.45,.31),(.60,.69,.33),(-.50,-.45,.31)]
    return [dict(base,v=v,k=k,load=load) for v,k,load in varies]

def reading(test,c,measure=False):
    t,u,n,v,k,d,j=(c[key] for key in ('theta','theta2','n','v','k','dk','load'))
    def velocity(theta,q):
        return spectral(theta,q)[1] if measure else group(theta,q)
    def phase(theta):
        if measure:
            lo,hi=-math.pi/2,math.pi/2
            for i in range(60):
                mid=(lo+hi)/2
                if velocity(theta,mid)<v: lo=mid
                else: hi=mid
            q=(lo+hi)/2
            # Six readouts per cycle or better: temporal phase and spatial grating phase unwrapped locally.
            increments=[]
            for sign in (1,-1):
                eig,vec=np.linalg.eig(unitary(theta,sign*q))
                ix=np.argmin(eig.imag); z=vec[:,ix]; s=z.copy()
                for _ in range(n):
                    updated=unitary(theta,sign*q)@s
                    increments.append(-np.angle(np.vdot(s,updated)))
                    s=updated
            return (sum(increments)-2*n*v*q)/(2*n*theta)
        q=root(theta,v)
        return (dispersion(theta,q)-v*q)/theta
    if test=='T378':
        # Probe travels on each straight leg between moving endpoints. In the ideal-ray comparator
        # the round-trip / rest-period ratio is 1/sqrt(1-v²), including *supplied* mirror contraction.
        optics=math.sqrt(1-v*v)
        if measure:
            gap=math.sqrt(1-v*v)
            period=gap/(1-v)+gap/(1+v)
            optics=2/period
        return phase(u)-optics,0.
    if test=='T379': return phase(u)-phase(t),0.
    if test=='G440': return n*velocity(u,k),n*k/math.sqrt(u*u+k*k)
    if test=='G441':
        va=velocity(u,k+d); vb=velocity(u,k-d)
        return n*(va-vb),n*(group(u,d)-group(u,-d))
    # Equal-magnitude counterpropagating spectral components form a grating, which supplies
    # reciprocal-lattice momentum on the chosen nonwrapping branch. Prescribed perfect reflection.
    if measure:
        grating=np.exp(2j*k*np.arange(4)); q2=np.angle(grating[1:]*np.conj(grating[:-1])).mean()
        force=j*q2
        # independently solve mechanical displacements in a 4-spring marked bar (pinned base).
        A=4*np.array([[2,-1,0,0],[-1,2,-1,0],[0,-1,2,-1],[0,0,-1,1]],float)
        extension=np.linalg.solve(A,[0,0,0,force])[-1]
    else: extension=2*j*k
    # Match d(v)/dk at the calibration k=0 in the competing velocity-push law.
    rival=2*j*math.tan(u)*group(u,k)
    return 4+extension,4+rival
