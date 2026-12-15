import numpy as np
from math import pi,sqrt
from itertools import product
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
S=[X,Y,Z]
H=2*np.eye(4)-np.roll(np.eye(4),1,axis=0)-np.roll(np.eye(4),-1,axis=0)
P=np.diag([1.,0,0,0])
def mobile(V):
    return np.linalg.eigvalsh(np.kron(H,np.eye(len(V)))+np.kron(P,V))
def scalar(u):
    return np.array(sorted([2.,*(2+np.roots([1,-u,-4,2*u]))]))
def helicities(values):
    return np.sort(np.concatenate([scalar(u) for u in values]))
def bloch(k,S=S):
    return mobile(2*sum(x*M for x,M in zip(np.sin(k),S)))
n=12
extrema=np.array([1e3,-1e3])
for i in product(range(n),repeat=3):
    k=2*pi*np.array(i)/n
    u=2*np.linalg.norm(np.sin(k))
    a=bloch(k)
    assert np.max(abs(a-helicities([u,-u])))<1e-10
    extrema=[min(a[0],extrema[0]),max(a[-1],extrema[1])]
print('side 12 all 1728 Bloch blocks',*[round(float(x),10) for x in extrema])
for delta in (1e-3,1e-5,1e-7):
    for ray in ([1,0,0],[1,1,0],[1,1,1],[2,3,-5]):
        T=bloch(delta*np.array(ray)/np.linalg.norm(ray))
        slopes=(T-[0,0,2,2,2,2,4,4])/delta
        if delta==1e-7:assert np.max(abs(slopes-[-.5,.5,-1,0,0,1,-.5,.5]))<1e-6
        print('radius',delta,ray,' '.join('%.7f'%(0 if abs(v)<1e-6 else v) for v in slopes))
for k in ([.3,.6,.7],[.7,-1.,-.2],[.1,.2,-.8]):
    k=np.array(k)
    deriv=np.sin(2*k)/np.linalg.norm(np.sin(k))
    x=bloch(k)-2
    slope=(x*x-2)**2/(x**4-2*x*x+8)
    slope*=np.array([-1,1,-1,0,0,1,-1,1])
    vel=np.outer(slope,deriv)
    err=0
    for i,step in enumerate(1e-5*np.eye(3)):
        err=max(err,max(abs((bloch(k+step)-bloch(k-step))/(2e-5)-vel[:,i])))
    assert err<1e-7
    print('k',*k,'speed',' '.join('%.8f'%v for v in np.linalg.norm(vel,axis=1)))
for frame in (S,[X]*3,[X,Y,(X+Z)/sqrt(2)]):
    hol=[]
    for i in range(3):
        A,B=frame[i],frame[(i+1)%3]
        hol.append(np.trace(A@B@A@B).real/2)
    gram=np.array([[np.trace(A@B).real/2 for B in frame] for A in frame])
    print('spin traces',*[round(float(v),6) for v in hol],'speeds',*[round(float(v),9) for v in np.sqrt(np.maximum(0,np.linalg.eigvalsh(gram)))/2])
def magnetic(k,q,charge):
    # Basis |x mod q>, physical Bloch wave e^(ik.r), shift forwards
    U=np.roll(np.eye(q),1,axis=0)*np.exp(-1j*k[0])
    V=np.diag(np.exp(2j*pi*np.arange(q)*charge/q-1j*k[1]))
    W=np.eye(q)*np.exp(-1j*k[2])
    hop=1j*(np.kron(U,X)+np.kron(V,Y)+np.kron(W,Z))
    return mobile(hop+hop.conj().T)
for i in product(range(4),repeat=3):
    k=pi*np.array(i)/4
    a,b,c=np.sin(k)
    u=2*np.hypot(a+b,c)
    v=2*np.hypot(a-b,c)
    assert np.max(abs(magnetic(k,2,1)-helicities([u,v,-u,-v])))<1e-10
    assert np.max(abs(magnetic(k,2,2)-np.repeat(bloch(k),2)))<1e-10
print('magnetic double cell, all 64 momenta pass')
k=np.array([.31,.31,0.])
unit=magnetic(k,2,1)
double=magnetic(k,2,2)
print('diagonal at .31, lowest quartet')
for x in (unit,double):print(' '.join('%.9f'%(0 if abs(v)<1e-11 else v) for v in x[:4]))
assert abs(unit[1])<1e-12 and abs(unit[2])<1e-12 and abs(double[1])>.1
for angle,q in [(0,1),(pi,2),(2*pi/3,3)]:
    phase=np.diag(np.exp(1j*np.array([angle,angle,-2*angle])))
    assert abs(np.linalg.det(phase)-1)<1e-12
    neutral=magnetic(k,q,0)
    col=np.sort(np.concatenate([magnetic(k,q,s) for s in (1,1,-2)]))
    diff=np.max(abs(col-np.repeat(neutral,3)))
    if q>1: assert diff>.01
    print('SU3 q',q,'trace %.9f %+.9fi adj %.9f max band change %.9f'%(np.trace(phase).real/3,np.trace(phase).imag/3,(abs(np.trace(phase))**2-1)/8,diff))
