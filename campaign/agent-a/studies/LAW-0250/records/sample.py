"""Exploratory, synthetic detector records aggregated without timestamps."""
import numpy as np
rng=np.random.default_rng(250)
N=2500000
n,e,d=.25,.8,.00001
def counts(delta):
    # Inclusion-exclusion of vacuum marginal moments.
    B=e*e*n*(n+1)/2
    G=1+e*n
    p=[]
    for mask in range(16):
        l=(mask&3).bit_count();r=(mask>>2).bit_count()
        if min(l,r)==0:q=G**(l+r)
        elif l==r==1:q=G*G-B*(1+(1 if mask in (5,10) else -1)*np.cos(delta))
        else:q=G**abs(l-r)*(G*G-2*B)**min(l,r)
        p.append((1-d)**(l+r)/q)
    for i in range(4):
        for m in range(16):
            if not m&(1<<i):p[m]-=p[m|(1<<i)]
    assert min(p)>0 and abs(sum(p)-1)<1e-12
    return rng.multinomial(N,p)
def moment(row):
    return sum((((k>>1)&1)-(k&1))*(((k>>3)&1)-((k>>2)&1))*x for k,x in enumerate(row))/N
def parity():
    # Matched port occupancy, independent masks conditioned on B source number.
    M=32
    P=np.zeros(M+1);P[0]=1
    Q=np.zeros((M+1,M+1))
    for l in range(M+1):
        from math import comb
        for j in range(l,M+1):Q[l,j]=comb(M-l,j-l)*d**(j-l)*(1-d)**(M-j)
    p=np.zeros_like(Q)
    for j in range(31):
        p+=.8*.2**j*np.outer(P@Q,P@Q)
        add=P*(1-np.arange(M+1)/M)*e
        P=P-add+np.roll(add,1)
    return rng.multinomial(N,(p/p.sum()).ravel()).reshape(p.shape)
def decode(rows,pairs):
    observed=np.array([moment(row) for row in rows]).reshape(2,2,2)
    z=np.arctan2(observed[:,:,1],observed[:,:,0])/(2*np.pi)
    coarse=(z[1]-z[0])%1*15
    coarse[coarse>14.5]-=15
    y=z[0]+np.rint(coarse-z[0])
    h=np.array([1,-1]*16+[1])
    W=-observed[0,0,0]+h@pairs@h/N
    guard=.006
    for a in (pairs,pairs.T):
        guard+=2*((a[2:].sum()/N+.003)/31+(a[3:].sum()/N+.003)*32**2/(31*30)+32*d)
    print('u v W guard lower',*('%.8f'%f for f in ((y[0]+y[1])/2,(y[0]-y[1])/2,W,guard,W-guard)))
rows=[counts(2*np.pi*(r*x-o)) for r in [1,16/15] for x in [2.5,1.8] for o in [0,.25]]
for i,row in enumerate(rows):print('phase',i,*row)
p=parity()
for i,j in zip(*np.nonzero(p)):print('parity',i,j,p[i,j])
decode(rows,p)
