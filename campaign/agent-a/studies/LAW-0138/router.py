"""Autonomous scattering router, path qubit coherence and a finite record reset audit."""
import itertools as it
import numpy as np
from collections import Counter
import math
import csv
# A static scale-independent star vertex, in order inlet, low, high.
def vertex(i):
    U=np.eye(3)
    if i: U[[0,1 if i<0 else 2]]=U[[1 if i<0 else 2,0]]
    return U
for i in [-1,0,1]:
    S=vertex(i)
    plus=(np.eye(3)+S)/2
    minus=(np.eye(3)-S)/2
    for z in (.1,1.,20.):
        # outgoing derivatives ik(out-in), values in+out
        assert np.max(abs(minus@(np.eye(3)+S)))<1e-14
        assert np.max(abs(plus@(1j*z*(S-np.eye(3)))))<1e-14
        assert np.all(S.T@S==np.eye(3))
    print('port',i,'output',S[:,0])
# pilot calibration -> prediction -> output. Uncompute prediction using retained calibration.
counts=Counter()
for i,j,k in it.product(range(3),repeat=3):
    # trit i=raw calibrated band, j=initial forecast scratch, k=blank log
    logs=(i,j,k)
    j=(j+i)%3
    if logs[1]==0:
        latch=(0,-1,1)[j]
        out=vertex(latch)[:,0]
        counts[int(np.argmax(out))]+=1
    j=(j-i)%3
    i,k=k,i
    assert (k,j,i)==logs  # old record moved into spare, scratch restored
print('final outputs',counts,'retained calibration log states',3)
# Evaluate probabilities without sampling; true matched and dephased controls.
from math import cos,sin
W=np.array([[1,1j],[-1j,1]],dtype=complex)/2
# basis order: detector branch, reference; expectation gives (1+Im(exp(i theta)))/2.
assert np.allclose(W@W,W)
for theta in (-1.065,-.795,.855):
    for coherence in (0.,.5,1.):
        Q=coherence*np.exp(1j*theta)
        rho=np.array([[1,Q],[np.conj(Q),1]])/2
        prob=np.trace(W@rho).real
        assert abs(prob-(1+coherence*sin(theta))/2)<1e-14
        print('phase visibility high',theta,coherence,prob)
# Equal past and total preparation energy; opposite next port. Unit M²/L scaled out.
E=(.09,.64)
for future in E:
    source=1.5
    pilot=E[0]
    packet=.2
    reserve=source-pilot-future-packet
    assert reserve>=0
    print('pilot target packet residual',pilot,future,packet,reserve)
# Independent check of an energy-conserving splitter isometry on the two source states.
# Pump charges in 1/100 of the pulse energy unit. 2K input splits into equal K,K.
states=[]
for n in (9,64):
    source=(2*n,0,0)
    both=(0,n,n)
    assert sum(source)==sum(both)
    states+=[source,both]
assert len(set(states))==4
# Challenge to monotone phase tag. Extra focusing after the first caustic.
for g in (.3,.8):
    print('stability',g,1-g*g,'coherence for 75% at worst locked error',
          .5/abs(sin(abs(3*(g**2-.355))-.02)))
print('refocused positive width',cos(2*math.pi),'K',(2*math.pi)**2)
