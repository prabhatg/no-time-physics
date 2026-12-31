"""Co-located adversary. Standard library only. Synthetic checks, no observed data."""
from cmath import exp
from math import pi,sqrt,cos,sin,ceil,log
from random import Random
rng=Random(502043)
N=9                         # sites labelled -4 through 4
L=31                        # periodic auxiliary relative-coordinate grid
a=3                         # pitch in grid units
ports=[(j,s) for j in range(-4,5) for s in (0,1)]
idx={b:i for i,b in enumerate(ports)}
def mate(i,offset):
    j,s=ports[i]
    return idx.get((j+offset*(2*s-1),1-s),i)
def dft(sign):
    return [[exp(sign*2j*pi*x*k/L)/sqrt(L) for x in range(L)] for k in range(L)]
F,B=dft(-1),dft(1)
def fft(v,W=F):
    return [sum(x*y for x,y in zip(v,row)) for row in W]
def move(v,b):return [v[(x-b)%L] for x in range(L)]
def tag(A):return [move(v,ports[i][0]*a) for i,v in enumerate(A)]
def kick(A,q,memory):
    return [[f*exp(1j*q*(x+(ports[i][0]*a if memory else 0))) for x,f in enumerate(v)] for i,v in enumerate(A)]
def free(A,t,mu):
    return [fft([f*exp(-1j*(2*pi*(k if k<=L//2 else k-L)/L)**2*t/(2*mu))
                 for k,f in enumerate(fft(v))],B) for v in A]
def mix(A,offset,theta,memory):
    out=[]
    for i,v in enumerate(A):
        k=mate(i,offset)
        if k==i:
            out.append(v);continue
        b=0 if memory else a*(ports[i][0]-ports[k][0])
        out.append([cos(theta)*f-1j*sin(theta)*g for f,g in zip(v,move(A[k],b))])
    return out
def norm(A):return sum(abs(f)**2 for v in A for f in v)
def amp_gap(A,C):return max(abs(f-g) for v,w in zip(A,C) for f,g in zip(v,w))
def mom(A):return [[abs(f)**2 for f in fft(v)] for v in A]
# Every input starts at j=0 so tag is identity. Compare full conditional amplitudes.
tested=0
for trial in range(20):
    m,M=rng.uniform(.2,1),rng.uniform(1,10)
    mu=m*M/(m+M)
    A=[[complex(rng.gauss(0,1),rng.gauss(0,1)) if j==0 else 0j for x in range(L)] for j,s in ports]
    n=sqrt(norm(A))
    A=[[f/n for f in v] for v in A]
    C=A
    for step in range(12):
        offset=step%2
        theta=rng.choice([pi/2,pi/4,rng.uniform(-2,2)])
        q=rng.randint(-8,8)*2*pi/L
        t=rng.uniform(.01,1.)
        A=free(kick(mix(A,offset,theta,True),q,True),t,mu)
        C=free(kick(mix(C,offset,theta,False),q,False),t,mu)
        assert abs(norm(C)-1)<2e-11 and amp_gap(tag(A),C)<2e-11
        assert amp_gap(mom(A),mom(C))<2e-11
        tested+=1
print('intertwiner, norm, port-momentum laws, tolerance 2e-11:',tested,'prefixes')
# A finite open device has reflecting endpoints. A ring can store continuous phase only
# with an exceptional seam or a twisted edge. Operator order W = K T K^-1 T^-1.
for s in (0,1):
    for j in range(-4,5):
        new=ports[mate(mate(idx[(j,s)],0),1)]
        jump=1-2*s
        expected=(j+jump,s) if abs(j+jump)<=4 else (j,1-s)
        assert new==expected
print('open exits:',18,'inputs checked, two reflections')
for q in (2*pi/N,pi/2):
    z=exp(1j*q)
    w=[exp(1j*q*(j-(j-1)%N)) for j in range(N)]
    det=1
    for f in w:det*=f
    assert abs(det-1)<1e-12 and abs(w[0]-z**(1-N))<1e-12
    print('ring phase radians %.8f seam defect %.8f mean real fringe %.8f'%(q,abs(w[0]-z),sum(w).real/N))
# Leg counter-kicks realize physical shift for any mu. Momentum in units hbar=1.
for trial in range(250):
    m,M=rng.uniform(.2,1),rng.uniform(1,10)
    mu=m*M/(m+M);p=rng.uniform(-10,10);t=rng.uniform(.3,4.2)
    b=rng.choice([-a/2,a/2]);q=mu*b/t
    direct=exp(-1j*(p+q)**2*t/(2*mu))
    expected=exp(-1j*(p*p+q*q)*t/(2*mu))*exp(-1j*p*b)
    assert abs(direct-expected)<1e-11
    assert abs(q*t/m+q*t/M-b)<1e-12
print('finite-mass half-step and compensating kicks:',250,'cases')
# Exact eigenprojector endpoints of the two gapped dimer segments, Bloch off-diagonal phase.
for g in (.25,1.,4.):
    for k in [2*pi*i/17 for i in range(17)]:
        for phase in (1,exp(-1j*k)):
            for i in range(41):
                h=pi*i/40
                H00=-g*cos(h);H11=-H00;H10=-g*sin(h)*phase
                v0=cos(h/2);v1=sin(h/2)*phase
                assert abs(H00*v0+H10.conjugate()*v1+g*v0)<1e-12
                assert abs(H10*v0+H11*v1+g*v1)<1e-12
                assert abs(H00*H11-abs(H10)**2+g*g)<1e-12
    print('fixed pitch, gap %.2f, adiabatic step +1'%(2*g))
v=.8;err=.05
low=(1+sin(err))/2
high=(1+v*cos(err))/2
threshold=(low+high)/2
n=ceil(2*log(3/.05)/(high-low)**2)
print('port bounds %.7f %.7f midpoint %.7f n %d error bound %.8f'%(low,high,threshold,n,exp(-n*(high-low)**2/2).real))
