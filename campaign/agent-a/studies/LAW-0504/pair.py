"""LAW-0504. Independent free-pair checks in dimensionless phase units. Python stdlib."""
from math import acos, sin, cos, pi, sqrt, prod, comb
from cmath import exp

def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def trace(a):
    return sum(r[i] for i,r in enumerate(a))
def spin(k,w):
    U=eye(2)
    for j in w:
        d='xyz'.index(j.lower())
        a=k[d] if j.islower() else -k[d]
        c,s=cos(a),sin(a)
        R=([[c,-1j*s],[-1j*s,c]],[[c,-s],[s,c]],[[exp(-1j*a),0],[0,exp(1j*a)]])[d]
        U=mm(R,U)
    return acos(trace(U).real/2)
def vector(k,w):
    R=eye(3)
    for j in w:
        d='xyz'.index(j.lower())
        a=k[d] if j.islower() else -k[d]
        b,c=(d+1)%3,(d+2)%3
        p=eye(3)
        p[b][b]=p[c][c]=cos(a)
        p[c][b]=sin(a)
        p[b][c]=-sin(a)
        R=mm(p,R)
    return acos((trace(R)-1)/2)
def word_checks():
    P='xyzzyx'
    W=P*4+''.join(s.upper()*2 for s in P)+P*4
    print('Equal split. M, r, pair speed, one spinor speed, error ratio')
    for w,M in [(P,2),(W,12)]:
        for r in [.05,.1]:
            k=(r/sqrt(3),)*3
            f=spin(k,w)/(M*r)
            v=2*spin([x/2 for x in k],w)/(M*r)
            assert abs(v-vector(k,w)/(M*r))<5e-13
            print(M,r,'%.9f %.9f %.5f'%(v,f,(f-1)/(v-1)))
        for j in range(1,101):
            k=[.042*sin(j*d) for d in (1,2,3)]
            assert abs(vector(k,w)-2*spin([x/2 for x in k],w))<1e-11
    print('200 arbitrary-direction phase tests under 1e-11')
def census():
    # cubic torus of L cells per axis, integers h_i in [-L/2,L/2)
    # total vector (0,0,L/4). Collinear endpoint zero modes included as an upper bound.
    print('L, total K index, collinear count, local fraction, shell count delta=.01, shell fraction')
    for L in (32,64,128,256,512):
        k=L//4
        x=1.01*k
        # Maximum transverse radius squared at each longitudinal integer.
        # Direct count of (i,j) points within each disk.
        counts=[]
        for z in range(-L//2,L//2):
            b2=(x*x-k*k)/4*(1-((2*z-k)/x)**2)
            if b2<0:continue
            n=int(sqrt(b2))
            for i in range(-n,n+1):
                counts.append(2*int(sqrt(max(0,b2-i*i)))+1)
        print(L,k,k+1,'%.8g'%(float(k+1)/L**3),sum(counts),'%.8g'%(sum(counts)/L**3))
    print('continuum shell fraction %.8g'%(pi/6*(.25)**3*1.01*(1.01**2-1)))
def survival():
    # K=c=1. Both preparations use E=K+j*delta and total k along z.
    A=[(1,.5),(3,.5)]
    B=[(0,.125),(2,.75),(4,.125)]
    for power in [0,1,2]:
        assert sum(p*j**power for j,p in A)==sum(p*j**power for j,p in B)
    print('Mode retention at t=pi/(2 delta): delta, largest transverse relative k/K, carrier cycles, A, B')
    for d in (1.e-2,1.e-4,1.e-6):
        def survival_probability(state):
            amp=0j
            for j,p in state:
                q2=j*d*(2+j*d)/4
                energy=sqrt(1+4*q2)
                amp+=p*exp(-1j*(energy-1)*pi/(2*d))
            return abs(amp)**2
        a,b=survival_probability(A),survival_probability(B)
        assert a<1e-15 and abs(b-.25)<1e-9
        print(d,'%.7g %.7g %.5f %.5f'%(sqrt(d*(2+4*d)),1/(4*d),a,b))
def mode_count():
    # For uniform Schmidt weights, count norm by configurations.
    for R in [1,4,16,32]:
        for n in range(R+1):
            ratio=(n+1)*comb(R,n+1)/(R*comb(R,n))
            assert abs(ratio-(1-n/R))<1e-14
    print('57 equal-Schmidt ladder ratios verified including saturation')
def bind():
    # Normalized w=(1,1,1)/sqrt(3), kinetic excesses 1,2,4. K=1.
    from fractions import Fraction as F
    from itertools import product
    d=(1,2,4)
    def excess(v):
        return sum(x*x*y for x,y in zip(v,d))-F(sum(x*y for x,y in zip(v,d))**2,sum(d))
    count=0
    for v in product(range(-4,5),repeat=3):
        e=excess(v)
        assert e>=0 and (e==0)==(v[0]==v[1]==v[2])
        count+=1
    assert sum(d)==7 and excess((1,1,1))==0
    print('Tuned bound pair kinetic 10/3, interaction -7/3, total 1: %d rational form checks'%count)
if __name__=='__main__':
    word_checks()
    census()
    survival()
    mode_count()
    bind()
