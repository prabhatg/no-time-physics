"""Calorimetry in conserved canonical units, ground test on independent modes."""
import numpy as np
from math import sqrt,pi,exp,tan
M,N=256,1536
r=np.tan(pi/4-(np.arange(M)+.5)*pi/(2*M))
g=sqrt(1-.9999**2)
d=((1-g)/(1+g))**M
a=tan(pi/4-pi/(4*M))**N
bound=2*d/(1+d)+2*a+a*a
print('image, tail and combined bound %.10g %.10g %.10g'%(2*d/(1+d),2*a+a*a,bound))
assert bound<.01

def energies(c):
    z=r*np.exp(1j*np.arccos(c))
    return .5*abs((1-z**N)/(1-z))**2
def err(c,signed=True):
    values=(1+r*r)*energies(c)
    if not signed:values=values[r>0]
    return np.mean(values)*2*sqrt(1-c*c)-1
e=max(abs(err(c)) for c in np.linspace(-.9999,.9999,201))
print('201 spectral checks, worst relative %.10g'%e)
print('out of band %.10g, omit alternating %.10g'%(err(.999999),err(-.99,False)))
assert e<bound

# Extra disconnected coordinate 13. Work computed before each kick.
C=np.zeros((14,14))
for i in range(12):
    C[i,i+1]=C[i+1,i]=.48
prev=np.zeros((14,M))
q=prev.copy()
f=np.ones(M)
W=np.zeros(M)
for j in range(N):
    cq=C@q
    W+=f*(cq[0]-prev[0]+.5*f)
    nxt=2*cq-prev
    nxt[0]+=f
    prev,q=q,nxt
    f*=r
    if j<12:assert not np.any(q[j+1:])
    if j==12:assert np.max(abs(q[12]-.96**12))<1e-14
    assert not np.any(q[13])
# Isolate response to final kick via subtraction
base=2*C@q-prev
pert=base.copy()
pert[0]+=r**(N-1)
delta=pert-base
for i in range(12):
    assert not np.any(delta[i+1:])
    back=np.zeros_like(delta) if not i else old
    old,delta=delta,2*C@delta-back
assert np.max(abs(delta[12]))>1e-10
E=.5*np.sum(q*q+prev*prev-2*prev*(C@q),axis=0)
c,U=np.linalg.eigh(C)
ideal=U[0]**2@np.array([energies(x) for x in c])
loss=max(abs(E-W))
dif=max(abs(ideal-W))
print('path stored/source, spectral/source max absolute %.3e %.3e'%(loss,dif))
assert max(loss,dif)<1e-9
truth=.5*sum(U[0]**2/np.sqrt(1-c*c))
estimate=np.mean((1+r*r)*W)
print('ground prediction %.11g target %.11g relative %.6g thermal relative %.6g'%(
    estimate,truth,estimate/truth-1,estimate/(3*truth)-1))
assert abs(estimate/truth-1)<bound
