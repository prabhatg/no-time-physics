from math import sqrt,pi,exp
from itertools import permutations
import numpy as np
from z3 import Reals,If,Solver,sat,unsat,Or,Sum

def check(name,*terms,expected=unsat):
    s=Solver();s.add(*terms)
    ans=s.check()
    assert ans==expected
    print(name,ans)

V=np.array([[4*(i==j)-1 for i in range(4)] for j in range(4)])
B=np.array([1,1,-1,-1])
M=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
assert np.array_equal(M@M.T,4*np.eye(3))
assert np.array_equal(M.T@M,V)
def T(s):return -min(s)
for n in (1,2,4,8):
    for s in [n*V[0],-n*V[0],n*B]:
        assert sum(s)==0
        r=np.linalg.norm(M@s/4)
        print('ray',tuple(map(int,s)),'r %.7f round-speed %.7f'%(r,r/(.5*(T(s)+T(-s)))),'forward reverse chain0,0',int(T(s)),int(T(-s)),int(T(s)+s[0]),int(T(-s)-s[0]))
for orientation in (1,-1):
    for perm in permutations(range(4)):
        steps=[s+T(s) for s in V[list(perm)]*orientation]
        assert all(np.all(q>=0) and min(q)==0 for q in steps)
        assert np.all(sum(steps)==(4 if orientation==1 else 12))
    print('CIRCUIT direction, increments',orientation,steps)
s=Reals('s0 s1 s2 s3');b=Reals('b0 b1 b2 b3');t=Reals('t')[0]
def mx(v):
    m=v[0]
    for a in v[1:]:m=If(a>m,a,m)
    return m
check('least_time',Sum(s)==0,*[t+x>=0 for x in s],t<mx([-x for x in s]))
check('cannot_retime_all_four',*[1+sum(int(x)*v for x,v in zip(w,b))==3-sum(int(x)*v for x,v in zip(w,b)) for w in V])
check('can_retime_one',sum(int(x)*v for x,v in zip(V[0],b))==1,expected=sat)
check('single_zero',Sum(s)==0,t>0,*[t+x>=0 for x in s],t+s[0]==0,expected=sat)
check('half_speed_inside_all',Sum(s)==0,Sum([v*v for v in s])==4,Or([v< -2 for v in s]))
# Bound from the finite direction set of shortest integer displacement vectors.
def green(N,diag):
    C=np.cos(2*pi*np.arange(N)/N)
    a,b=C[:,None],C[None,:]
    L=(8*(1-a*b)) if diag else 2*(2-a-b)
    # Continuum-normalized operator eigenvalues, excluding all zero modes
    # on the full periodic cube before restricting to its connected component.
    pairs=[(n,i) for n in [1,2,4,8,16] for i in (0,1)]
    values=np.zeros(len(pairs))
    for j,c in enumerate(C):
        D=4*(L+8*a*b*(1-c)) if diag else L+2*(1-c)
        D[D<1e-12]=np.inf
        A=np.fft.ifft2(1/D).real
        for k,(n,i) in enumerate(pairs):
            d=(4 if diag else 1)*n
            values[k]+=A[d,d*i]*C[(d*i*j)%N]
    return (values*(16 if diag else 1)/N).reshape(-1,2)
for N in (96,192,384):
    for tag in (False,True):
        G=green(N,tag)
        # The n=8 comparison requires the doubled point d=64 to be before
        # the periodic midpoint; skip for the smaller BCC box.
        for i,n in enumerate([1,2,4,8]):
            if tag and 8*n>=N/2:continue
            R=(G[i]-G[i+1])*8*pi*n*np.array([1,sqrt(3)])
            print('N',N,'body' if tag else 'chain','n',n,'work/continuum B vertex %.7f %.7f'%tuple(R))
def interference(Ta,Tb):
    a,b=exp(-Ta/16),exp(-Tb/16)
    ok=(a+b)/2
    d=sqrt(a*b)*exp(-abs(Ta-Tb)/4)
    for q in [1,2]:
        angles=np.arange(12)*pi/12
        p=np.array([[(ok+e*j*d*np.cos(2*q*angles))/4 for e in [-1,1]] for j in [-1,1]])
        assert p.min()>=-1e-13 and max(abs(p.sum((0,1))-ok))<1e-13
        assert max(abs(p[0].sum(0)-ok/2))<1e-13
        assert abs(np.ptp(p[0,0]+p[1,1])-d)<1e-13
        print('q',q,'ports(++,+- at 0),lost,V,incident,mean deposited %.8f %.8f %.8f %.8f %.8f %.8f'%(p[1,1,0],p[1,0,0],1-ok,d/ok,d,q*q*ok/32))
for name,Ta,Tb in [('common speed',8*sqrt(3),8*sqrt(3)),('isotropic max',4*sqrt(3),4*sqrt(3)),('order max',4,12),('order wait',12,12)]:
    print(name,Ta,Tb);interference(Ta,Tb)
