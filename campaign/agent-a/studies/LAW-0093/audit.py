"""Independent audits for Z3 witness, quantum entropy and elapsed-time tags."""
from fractions import Fraction as Q
from extra_predict import run,sigma,pairs
import numpy as np, json, itertools, math
from evaluate import reflect
a,b=[tuple(x/40 for x in row) for row in [(Q(38023,975),Q(1,2),Q(979,1950)),(Q(35489,910),Q(228,455),Q(1,2))]]
for p,q in [(a,b),pairs]:
    assert sum(p)==sum(q)==1
    assert sigma(Q(2,5),p)==sigma(Q(2,5),q)
    assert sigma(Q(3,5),p)!=sigma(Q(3,5),q)
    print('witness',p,q,'third contrast',run(p,.6)[2,5],run(q,.6)[2,5])
def entropy(v):
    return -sum(x*math.log(x) for x in v if x>1e-14)
# Enumerate each final tape word as a 4 x 9 environment vector.
# Only the two opposite rails change. Use the complement to read tape entropy.
for case,log in json.load(open('entropy.json')):
    u,w,mode,_,_,_=case
    if mode!='export': continue
    for n,live,S,H in log:
        A=np.zeros((36,2**n),complex)
        for l,(i,j) in enumerate(itertools.product(range(-1,2),repeat=2)):
            P=math.sqrt((2-abs(i))*(2-abs(j)))/4
            A[4*l,0]=A[4*l+3,-1]=P/2
            f=reflect(i*w,u,0)/reflect(i*w,0,0)*reflect(j*w/2,0,0)/reflect(j*w/2,.64,0)
            for tail in itertools.product(range(2),repeat=n-1):
                bits=(0,*tail)
                amp=P*2**(-n/2)
                for s,t in zip(bits,bits[1:]):
                    amp*=(-1)**(s*t)*f**s
                A[4*l+1+bits[-1],sum(x<<r for r,x in enumerate(bits))]=amp
        v=np.linalg.eigvalsh(A@A.conj().T)
        assert abs(entropy(v)-S)<1e-10
        assert abs(entropy((abs(A)**2).sum(axis=0))-H)<1e-10
    print('complement tape check passed for',u)
# Post-score stress test of the latch. A record of each of the two alternatives
# is left in a normalized tag. eta is its real overlap, not a time.
for u in [1,.25]:
    for eta in [0,.5,.95,.98,1]:
        v=np.array([1.,0.])
        t=np.array([eta,np.sqrt(1-eta**2)])
        C=0
        for i,j in itertools.product(range(-1,2),repeat=2):
            x,y=i*.6,j*.3
            l=reflect(x,0,0)*reflect(y,.64,0)
            r=reflect(x,u,0)*reflect(y,0,0)
            plus,minus=(l*v+r*t)/np.sqrt(8),(l*v-r*t)/np.sqrt(8)
            C+=(np.linalg.norm(plus)**2-np.linalg.norm(minus)**2)*(2-abs(i))*(2-abs(j))/16
        print('tag',u,eta,'C3',C*(63/64)**4)
