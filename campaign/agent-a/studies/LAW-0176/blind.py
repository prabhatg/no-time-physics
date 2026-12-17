"""Packet reader. Takes no coordinates, durations, distances, reference fields or hidden key."""
import numpy as np
from scipy.special import exp1
import json
from math import pi,sqrt,log,log1p,cos,sin
def infer(N,A,B,C):
    # Signature +---. Event volume one. No distance scale in physical units.
    H=np.eye(len(A))-1./len(A)
    factor=24/pi
    D,E,F=[np.sqrt(factor*M) for M in (A,B,C)]
    K=-H@D@H/2
    u,s,v=np.linalg.svd(K)
    assert s[3]>0 and s[3]>=.1*s[0] and s[4]<=.5*s[3]
    a=-H@(E[:,::2]-E[:,1::2])/2
    b=-H@(F[::2]-F[1::2]).T/2
    d2=np.diag(b.T@((v[:4].T/s[:4])@u[:,:4].T)@a)
    assert max(d2)<0
    return [(N*factor)**.25,*np.sqrt(-d2)]
def read(msg):
    N,A,B,C,S,paths=msg
    A,B,C=map(np.array,(A,B,C))
    elapsed=infer(N,A,B,C)
    mark=min(range(len(A)),key=lambda j:S[j][0])
    def fg(x):
        return log1p(x[0]),x[2+mark]/(1+x[0])
    def gate(x,y):
        u,v=fg(x)
        r,s=fg(y)
        a=2*pi*(u*s-v*r)
        # Non-Abelian probe. Exchange reversal gives inverse.
        b=2*pi*(u*u*s-v*r*r)
        t=np.hypot(a,b)
        o=(1j*a+b)*np.sinc(t/pi)
        M=np.array([[cos(t),o],[-o.conjugate(),cos(t)]])
        assert np.max(abs(M.conj().T@M-np.eye(2)))<1e-12
        return a,M
    results=[]
    m=0
    for i,j,X in paths:
        p,q=S[i],S[j]
        assert p[0]<p[1] and q[0]>q[1]
        amp=[]
        for y in X:
            a,G=gate(p,y)
            b,H=gate(y,q)
            amp.append((a+b,H@G))
        phase=[]
        deficits=[]
        for (a,G),(b,H) in zip(amp[::2],amp[1::2]):
            phase.append(a-b)
            deficits.append(float(4-2*np.trace(G@H.conj().T).real))
        # register phases, not a metric flux reference
        k=len(phase)
        m+=k
        inc=len(X)+.8*sum(map(cos,phase))
        area=pi*(A[i,j-len(S)+len(A)]*24/pi)**.5
        results.append([phase,len(X),inc,area,deficits])
    R=elapsed[0]/2
    area=4*pi*R*R
    density=m/area
    w=2-6*density*exp1(1/(2*pi))
    def entropy(d):
        return m*(log(5)-.8*log(4)+.4*log(d))
    assert infer(N,A,B,C)==elapsed
    return [elapsed,results,[entropy(d) for d in (1,2,3)],w]
if __name__=='__main__':
    with open('inferred.jsonl','w') as f:
        for line in open('records.jsonl'):
            print(json.dumps(read(json.loads(line)),separators=(',',':')),file=f)
