"""Translate wave packets along characteristics and integrate each transit exactly."""
import numpy as np, json
from scipy.linalg import expm
from scipy.signal import fftconvolve
from functools import lru_cache
from time import perf_counter
import sys

def shape(label,x):
    if label=='bare': return np.ones_like(x,dtype=complex)
    weights={'A':[.1,.1,.8],'B':[.425,.475,.1]}
    v=[(0,.64 if label=='R' else .25)]
    if label!='R':
        for a,p in zip([.2,.5,.8],weights[label]):
            v.extend([(a,p/2),(-a,p/2)])
    k=np.arccos(-x/2)
    M=np.zeros((len(x),len(v)+2,len(v)+2),complex)
    M[:,0,:2]=[-1,1]
    M[:,1,0]=np.exp(1j*k)
    M[:,1,1]=x
    for j,(e,p) in enumerate(v,2):
        M[:,1,j]=M[:,j,1]=-np.sqrt(p)
        M[:,j,j]=x-e
    h=np.zeros((len(x),len(v)+2,1),complex)
    h[:,0,0]=1
    h[:,1,0]=-np.exp(-1j*k)
    return np.linalg.solve(M,h)[:,0,0]/(-np.exp(2j*k))

@lru_cache(2)
def beams(label,d,delta,bw,N,dt,shift):
    # Fourier amplitudes at the two entrance planes. Times measured on the
    # incident characteristics; the integrator uses their full difference.
    x=np.fft.fftfreq(N,dt)*2*np.pi
    use=abs(x)<1.95
    E=x[use]
    z=shape(label,E)
    w=shape('R' if label!='bare' else 'bare',E)
    def pulse(width,offset,delay,factors):
        y=np.exp(-((E-offset)/(width*bw))**2/4+1j*delay*E)
        y/=np.linalg.norm(y)
        A=np.zeros((3,N),complex)
        for j,f in enumerate(factors): A[j,use]=y*f
        return np.fft.fftshift(np.fft.fft(A,axis=1,norm='ortho'),axes=1)
    s=pulse(.18,delta,shift,[1,z,z*z])
    r=pulse(.24,-delta/2,d+shift,[1,w,w*w])
    # Time-domain sums over independent absolute entrances for each separation.
    # Four populations and the complex coherence of the opposite-rail pair.
    populations=[]
    for i,j in [(0,0),(0,2),(1,1),(2,2)]:
        populations.append(fftconvolve((abs(s[i])**2)[::-1],abs(r[j])**2)/4)
    overlap=fftconvolve((s[0]*s[1].conj())[::-1],r[2]*r[1].conj())/4
    return np.array(populations+[overlap.real,overlap.imag])

@lru_cache(16)
def transit(N,dt,L,rate):
    A=np.zeros((5,5))
    B=A.copy()
    A[1,0]=B[2,0]=np.arctan(3)/L
    B[3,1]=A[4,2]=np.arctan(2)/L
    A-=A.T.copy()
    B-=B.T.copy()
    V=np.diag([0,-rate/2,-rate/2,0,0])
    vec=np.array([1.,0,0,0,0])
    # Evolve from just outside until both leave. No time window selects an arrival.
    D=np.arange(N)*dt
    mask=D>=L
    results=[]
    for first,second in [(B,A),(A,B)]:
        y=np.empty((5,N))
        y[:,mask]=expm((second+V)*L)@((expm((first+V)*L)@vec)[:,None]*
                        np.exp(np.diag(V)[:,None]*(D[mask]-L)))
        for k in np.flatnonzero(~mask):
            t=D[k]
            y[:,k]=expm((second+V)*t)@expm((first+second+V)*(L-t))@expm((first+V)*t)@vec
        results.append(y*y)
    return np.hstack((results[0][:,:0:-1],results[1]))
def solve(case,N,dt,L,shift=0):
    label,d,delta,bw,sign,rate,eta=case
    incident=beams(label,d,delta,bw,N,dt,shift)
    coeff=transit(N,dt,L,rate)
    final=incident@coeff.T
    populations=final[:4].sum(axis=0)
    no,storedS,storedR,rs,rr=populations
    dumped=1-sum(populations)
    assert dumped>-1e-10
    stranded=storedS+storedR
    if rate:
        dumped+=stranded
        stranded=0.
    # Trace each orthogonal herald. Unitary mixing of the full rail density matrix.
    P=np.zeros(4)
    for k,o in [(3,1),(4,sign)]:
        angle=o*np.pi/6
        c,s=np.cos(angle),np.sin(angle)
        U=np.eye(4)
        U[1:3,1:3]=[[c,s],[-s,c]]
        rho=np.diag(final[:4,k]).astype(complex)
        rho[1,2]=eta*complex(*final[4:,k])
        rho[2,1]=np.conj(rho[1,2])
        P+=(U@rho@U.T).diagonal().real
    J=[]
    for mass,bit in [(5,2),(7,1)]:
        mu=1/(1/mass+1/(2*mass))
        J.append(np.sqrt(2*mu)*sum(p*(1 if i&bit else -1) for i,p in enumerate(P)))
    herald=rs+rr+stranded+dumped
    weights=np.array([no,stranded,dumped,P.sum()])
    assert min(weights)>-1e-9 and min(P)>-1e-9
    assert abs(sum(P)-rs-rr)<1e-10
    assert abs(sum(weights)-1)<1e-9
    assert abs(weights@[2,1+1,1+1,2]-2)<1e-9
    assert abs(weights@[8+8,3+5+8,3+5+8,3+11+1+1]-16)<1e-8
    return np.r_[P,P[1]-P[2],J,rs,rr,no,stranded,dumped,herald]
if __name__=='__main__':
    n=int(sys.argv[1])
    start=perf_counter()
    N=2**n
    dt=4096/N
    out=[]
    for case,_ in json.load(open('locked.json')):
        rows=[solve(case,N,dt,L).round(12).tolist() for L in [.5,.125,.03125]]
        out.append([case,rows])
    json.dump(out,open('timed%d.json'%n,'w'))
    print(n,perf_counter()-start)
