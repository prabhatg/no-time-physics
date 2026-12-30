"""Independent charge-shell scattering checks. All state amplitudes normalized per injection."""
from cmath import exp
from math import sqrt, pi, log, ceil, inf
from itertools import product
def ph(x):
    return exp(1j*x)
def inner(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))
def C(s,t):
    return (1-s)/(1-s*ph(t))
def apply(U,v):
    return [sum(a*b for a,b in zip(row,v)) for row in U]
def check_unit(U):
    for i,j in product(range(len(U)),repeat=2):
        assert abs(inner(U[i],U[j])-(i==j))<1e-11
def field(s,t):
    z=ph(t)
    r=sqrt(s)
    d=sqrt(1-s)
    U=[[0,r,d],[r,1-s,-r*d],[d,-r*d,s]]
    check_unit(U)
    # input 2, output 3 is routed back to input 3 with phase z
    x3=z*(-r*d)/(1-s*z)
    y=apply(U,[0,1,x3])
    assert abs(x3-z*y[2])<1e-11
    S=[[(1-s)*z/(1-s*z),r*(1-z)/(1-s*z)],[r*(1-z)/(1-s*z),C(s,t)]]
    check_unit(S)
    assert max(abs(y[j]-S[j][1]) for j in range(2))<1e-11
    return y[:2]
def loop(s,t):
    r=sqrt(s)
    return (r-ph(t))/(1-r*ph(t))
n=0
for s in (0,.01,.25,.5,.8,.97):
    for j in range(-200,201):
        t=j*pi/97
        assert abs(inner(field(s,0),field(s,t))-C(s,t))<1e-11
        assert abs(abs(loop(s,t))-1)<1e-11
        n+=1
print('one-arm two-port and lossless feedback checks',n)
s=.5
a,b=-pi/2,pi/2
A=inner(field(s,a),field(s,b))
assert abs(A-(.76-.32j))<1e-12
print('shifted pair geometric %.9f two-port %+.9f %+.9fi modulus %.9f'%(C(s,b-a).real,A.real,A.imag,abs(A)))
gap=(A.real-C(s,b-a).real)/2
print('single contrast plus-probability gap %.9g N per hypothesis test %d'%(gap,ceil(2*log(100)/gap**2)))
N=0
for s in (.05,.25,.5,.75,.9):
    for a,b in product((-.8,0.,pi/2,2.1),repeat=2):
        z=ph(b-a)
        target=s+(1-s)**2*z/(1-s*z)
        for m in (1024,2048):
            val=sum(loop(s,b+2*pi*j/m)*loop(s,a+2*pi*j/m).conjugate() for j in range(m))/m
            assert abs(val-target)<1e-11
        if s==.5:assert abs(val-C(s,b-a))<1e-11
        N+=1
print('static common phase quadrature checks',N)
n=0
for s,m in product((.05,.25,.5,.85,.98),range(2,17)):
    theta=[2*pi*j/m for j in range(m)]
    G=[[C(s,b-a) for b in theta] for a in theta]
    probs=[(1-s)*s**k/(1-s**m) for k in range(m)]
    assert abs(sum(probs)-1)<1e-13
    for k in range(m):
        vec=[ph(-k*x) for x in theta]
        out=apply(G,vec)
        assert max(abs(q-u*m*probs[k]) for q,u in zip(out,vec))<1e-11
    # Exact finite bank carrying n mod m without any clock.
    bank=[[sqrt(probs[k])*ph(k*x) for k in range(m)] for x in theta]
    assert max(abs(inner(bank[i],bank[j])-G[i][j]) for i,j in product(range(m),repeat=2))<1e-11
    n+=1
print('Gram spectra and folded banks',n)
print('s=1/2 three settings modulus %.9f rank-two ceiling test delta %.9f'%(1/sqrt(7),.5-1/sqrt(7)))
# ±1 quadratures with a known zero bin for no click and no unmodeled path-dependent selection.
d=(.5-1/sqrt(7))/2
n=ceil(4*log(12/.01)/(d*d))
print('three-setting per quadrature n',n,'six-cell total',6*n)
for m in (2,4,8,16,32):
    s=.5
    print('D %d best history success %.10f folded uniform error upper %.9g'%(m,1-s**m,2*s**m/(1-s**m)))
# Examples of same mean count, orthogonal outcomes and equal exit marginals,
# with joint coherence that differs.
for corr in ('independent','common','shifted'):
    # n from an orthogonal finite distribution on 0,1,2.
    n=3
    for x in (.4,pi/2):
        u=sum(ph(x*j) for j in range(n))/n
        if corr=='independent':z=sum(ph(x*(i-j)) for i,j in product(range(n),repeat=2))/n**2
        elif corr=='common':z=1
        else:z=sum(ph(x*(i-(i+1)%n)) for i in range(n))/n
        if corr=='independent':assert abs(z-abs(u)**2)<1e-13
        print('same marginals %s x %.6g real %.8g imag %.8g'%(corr,x,z.real,z.imag))
