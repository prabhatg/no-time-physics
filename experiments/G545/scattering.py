"""Local reversible scattering. Two- and three-port real-mode memories and
an event queue resolved only by port availability, without a time coordinate."""
import math
import random
import numpy as np

A=.24;B=.72;C=.46

def theta(k,g):return 2*math.atan(k*g)
def clock(k,gs):return sum(theta(k,g) for g in gs)
def frames(k):
    if k==A:
        J=np.array([[0.,-1.],[1.,0.]])
        x=np.array([1.,0.])
    else:
        J=np.array([[0.,-1.,1.],[1.,0.,-1.],[-1.,1.,0.]])/math.sqrt(3.)
        x=np.array([1.,-1.,0.])/math.sqrt(2.)
    return J,x,J@x

def scatter(J,p,impedance):
    I=np.eye(len(J))
    return np.linalg.solve(I-impedance*J,(I+impedance*J)@p)

def propagate(k,legs,permutation):
    # Each primitive contact is eligible only when its predecessor supplied
    # a packet. Source and detector ports are distinguished; internal labels
    # are random opaque tokens. No state evolves while buffered.
    J,x,y=frames(k);rng=random.Random(permutation)
    names=rng.sample(range(100,10000),sum(map(len,legs)))
    edges={};term=[];cache={};nr=0
    for i,leg in enumerate(legs):
        parent=-i-1;cache[parent]=x.copy()
        for g in leg:
            name=names[nr];nr+=1
            edges[name]=(parent,g);parent=name
        term.append(parent)
    trace=[]
    while edges:
        elig=[i for i,(parent,_) in edges.items() if parent in cache]
        name=rng.choice(sorted(elig));parent,g=edges.pop(name)
        cache[name]=scatter(J,cache[parent],k*g)
        trace.append([name,parent,g])
    projected=[complex(x@cache[i],y@cache[i]) for i in term]
    return projected,trace

def angle(z):return math.atan2(z.imag,z.real)
def fused(k,x,y):return (x+y)/(1-k*k*x*y)
def force_mark(J,F):
    # The pickup converts a momentum reversal to a load on a calibrated tip.
    # Absolute rest 2, two springs in series, 9 and 15 force/mark.
    K=np.array([[9.+15.,-15.],[-15.,15.]])
    return 2+np.linalg.solve(K,[0.,J+F])[1]

def two_ratio(k,gs):
    z,_=propagate(k,[gs],87)
    return math.tan(angle(z[0])/2)/k

def pair_readings(c):
    return [two_ratio(s,c['sequence']) for s in (A,B)]

def pair_inversion(Ra,Rb):
    # Ratio equations Ra(1-a²P)=S=Rb(1-b²P).
    den=B*B*Rb-A*A*Ra
    if abs(den)<1e-12:return None
    p=(Rb-Ra)/den
    s=Ra*(1-A*A*p)
    disc=max(0.,s*s-4*p)
    return sorted(((s-math.sqrt(disc))/2,(s+math.sqrt(disc))/2))

def triplet_partner(seq,shift):
    # Fix both Cayley sums and perturb the second elementary symmetric
    # polynomial; solve the remaining two linear moment equations.
    ra,rb=[math.tan(clock(k,seq)/2)/k for k in (A,B)]
    p=sum(seq[i]*seq[j] for i in range(3) for j in range(i+1,3))+shift
    ua=ra*(1-A*A*p);ub=rb*(1-B*B*p)
    prod=(ua-ub)/(B*B-A*A); s=ua+A*A*prod
    roots=np.roots([1,-s,p,-prod])
    if max(abs(v.imag) for v in roots)>1e-9:raise ValueError(('nonreal',roots))
    return sorted(float(v.real) for v in roots)
