from itertools import product
import math
import numpy as np
import line

J,D=.86,1.13
rL,rR=line.R_LEFT,line.R_RIGHT
a,b=(1-rL*rL)*rR,rL
def word_law(n,q,lag):
    for word in product((-1,1),repeat=n):
        p=.5
        for i in range(1,n):
            fresh=q if word[i-1]==word[i] else 1-q
            p*=fresh if i==1 else (1-lag)*fresh+lag*int(word[i-2]==word[i])
        yield word,p

def signal(word):
    seq=np.zeros((len(word)-1)*3+1+12)
    seq[0:(len(word)-1)*3+1:3]=word
    return seq

def line_forward(word):
    seq=signal(word)
    v=line.initial()
    out=np.zeros(2)
    for t,s in enumerate(seq):
        v=line.step(v,s,1)
        out+=v[6:8]**2
        if t==6: probe=float(v[7]**2)
    return np.r_[out,v[:6]@v[:6]],probe

def line_kernel(word):
    # Echoes enter the right port at offsets 3+6m and the left at 6+6m.
    seq=signal(word)
    tl,tr=math.sqrt(1-rL*rL),math.sqrt(1-rR*rR)
    y=np.zeros_like(seq)
    x=-rL*seq
    for k in range((len(seq)//6)+1):
        off=3+6*k
        if off<len(seq):y[off:]+=seq[:-off]*tl*tr*(rL*rR)**k
        off=6+6*k
        if off<len(seq):x[off:]+=seq[:-off]*tl*tl*rR*(rL*rR)**k
    vals=[y@y,x@x]
    return np.r_[vals,len(word)-sum(vals)]

def spin_vector(word):
    v=np.array([1/math.sqrt(2),1/math.sqrt(2),0.])
    h=math.hypot(J,D)
    for s in word:
        u=np.array((J,0,s*D))/h
        v=v*math.cos(h)+np.cross(u,v)*math.sin(h)+u*(u@v)*(1-math.cos(h))
    return v

def spin_amplitudes(word):
    h=math.hypot(J,D)
    psi=np.array([1,np.exp(1j*math.pi/4)])/math.sqrt(2)
    for s in word:
        op=np.array([[s*D,J],[J,-s*D]])/h
        psi=math.cos(h/2)*psi-1j*math.sin(h/2)*(op@psi)
    z=2*psi[0].conjugate()*psi[1]
    return [z.real,z.imag,abs(psi[0])**2-abs(psi[1])**2]
