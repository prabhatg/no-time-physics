"""Intensity reconstruction with a calibrated sink, at one detuning at a time."""
import numpy as np
from math import pi,sqrt
from scipy.stats import norm
from itertools import combinations
I=np.eye(3)
pairs=list(combinations(range(3),2))
states=np.array(list(I)+[(I[i]+a*I[j])/sqrt(2) for i,j in pairs for a in (1,1j)]).T
def invert(probs):
    A=np.diag(probs[:3]).astype(complex)
    for k,(i,j) in enumerate(pairs):
        a,b=probs[3+2*k:5+2*k]-.5*(A[i,i]+A[j,j])
        A[i,j]=a-1j*b
        A[j,i]=a+1j*b
    return A
def area(H):
    return (H[1,0]*H[2,1]*H[0,2]).imag
def measure(H,g,e,r,selective=False):
    n=len(H)
    W=np.zeros((n,3))
    W[:3]=np.diag(np.sqrt(g))
    mask=np.eye(n)
    if selective:mask[3:,3:]=0
    B=np.linalg.solve(e*np.eye(n)-H+1j*(W@W.T+r*mask),W)
    S=I-2j*W.T@B
    loss=1-np.sum(abs(S@states)**2,axis=0)
    assert np.all(loss>=-1e-13) and np.all(loss<=1+1e-13)
    R=invert(loss)/(2*r)
    assert np.max(abs(R-2*B.conj().T@mask@B))<1e-12
    d=abs(S[1,0])**2-abs(S[0,1])**2
    pred=-2*area(H)*(1+r/g[2])*np.linalg.det(R).real
    return S,loss,d,pred
H=np.array([[0,1,-1j],[1,0,1],[1j,1,0]],complex)
n=0
for diag in [(0,0,0),(-.7,.28,.9)]:
    for E in [-1.,-.2,0,.25,.9,1.7]:
        for g in [[1.,1.,1.],[.4,1.2,.8]]:
            for r in [.015625,.125,.25,.75]:
                for A in (H,H.conj(),H.real):
                    S,l,d,pred=measure(A+np.diag(diag),g,E,r)
                    assert abs(d-pred)<2e-12
                    n+=1
print('loss tests',n)
# Independent Poisson-free binomial samples per preparation, ideal readout.
# Estimate nine losses on separate launches. Contrast uses two independent batches.
def estimate(loss,r):
    return -2*area(H)*(1+r)*np.linalg.det(invert(loss)/(2*r)).real
def se(S,l,r):
    J=[]
    for v in np.eye(9)*1e-5:
        J.append((estimate(l+v,r)-estimate(l-v,r))/2e-5)
    v=np.sum(np.array(J)**2*l*(1-l))
    for p in abs(S[[1,0],[0,1]])**2:v+=p*(1-p)
    return sqrt(v)
z=norm.isf(.025/24)+norm.ppf(.90)
for r in [1/32,1/8,1/4,1/2,1.]:
    S,l,d,pred=measure(H,[1.]*3,0,r)
    scale=se(S,l,r)
    print('sink',r,'D %.8g SD-coeff %.8g N-for-0.1 %d'%(d,scale,np.ceil((scale*z/.1)**2)))
    if r==.25:
        print('nine probabilities',' '.join('%.8g'%p for p in l))
        print('power rows',' '.join('%.8g'%p for p in (abs(S)**2).ravel()))
        print('biased by 1pct missed outputs %.8g'%(estimate(.01+.99*l,r)-.99*d))
# Same central three-site matrix, one hidden mode attached at the first site
# Retune that site so the reduced central matrix at E=0 agrees exactly.
H4=np.zeros((4,4),complex)
H4[:3,:3]=H
H4[0,3]=H4[3,0]=.6
H4[3,3]=.43
H4[0,0]=.36/.43
for r in [.03125,.25]:
    s,_,_,_=measure(H,[1.]*3,0,r)
    for mask in [True,False]:
        S,l,d,p=measure(H4,[1.]*3,0,r,mask)
        if mask: assert np.max(abs(S-s))<1e-12
        print('selective',mask,'sink',r,'D %.8f predicted %.8f residual %.8f'%(d,p,p-d))
# A reverse-order population test at a=0.1, b=0.2. Equal allocations.
p,q=.7411338492,.7393778326
N=np.ceil(z**2*(p*(1-p)+q*(1-q))/(p-q)**2)
print('graph return shots per arm',int(N))
# Does the fourth mode that fools the entire zero-loss ratio still hide?
mask4=np.zeros((4,4),complex)
mask4[3,3]=.43
mask4[3,:3]=mask4[:3,3]=sqrt(3)
mask4[1,0]=mask4[2,1]=mask4[2,0]=1j
mask4[0,1]=mask4[1,2]=mask4[0,2]=-1j
for e in [0.,.73]:
    _,_,d,p=measure(mask4,[1.]*3,e,.25)
    print('masked fourth E',e,'sink .25 D %.8f predicted %.8f residual %.8f'%(d,p,p-d))
