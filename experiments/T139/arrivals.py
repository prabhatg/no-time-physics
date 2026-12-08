"""Independent forward polarizations for two clock readouts at first remote arrival."""
import math
from functools import lru_cache
from collections import defaultdict
import numpy as np
from io45 import decode
from population import setup,options

@lru_cache(None)
def rotor_angle(delta):
    return 2*math.pi/17*(1+int(delta<0))
@lru_cache(None)
def rotation(direction,delta):
    v=np.array([.31*direction,0,.38+.21*delta]);a=np.linalg.norm(v);x,y,z=v/a
    S=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    return np.eye(3)+math.sin(a)*S+(1-math.cos(a))*S@S
@lru_cache(None)
def predictor_action(direction,delta):
    R=rotation(direction,delta)
    u=np.exp(1j*rotor_angle(delta));M=np.zeros((8,8),complex)
    M[0,0]=1;M[1,1]=u;M[2:5,2:5]=R;M[5:,5:]=u.conjugate()*R
    return M
def forecast_arrival(case,q,fixed):
    s0,K,E=setup(case)
    gate=len(s0)//2-1
    live={s0:np.array([1,1,1,0,0,1,0,0],complex)};bins=[]
    for _ in range(case['attempts']):
        new=defaultdict(lambda:np.zeros(8,complex));hit=np.zeros(8,complex)
        for s,vec in live.items():
            for t,p,j,d,da,_ in options(s,K,E,q,case['initial_bath'] if fixed else None):
                v=p*(predictor_action(d,da)@vec if j==gate else vec)
                if t[-1]:hit+=v
                else:new[t]+=v
        live=new
        bins.append(np.array([hit[0],hit[1],hit[2]+1j*hit[3],hit[5]+1j*hit[6]]))
    return np.array(bins)
@lru_cache(None)
def micro_action(d,da):
    # Vectorized density transformation. A second matrix stores exp(-ia)rho.
    H=np.array([[.38+.21*da,.31*d],[.31*d,-(.38+.21*da)]])/2
    eig,V=np.linalg.eigh(H);U=(V*np.exp(-1j*eig))@V.T
    S=np.kron(U,U.conjugate())
    A=np.exp(-2j*np.pi*(1+(da<0))/17)
    transform=np.zeros((8,8),complex);transform[:4,:4]=S;transform[4:,4:]=A*S
    return transform
def actual_arrival(case):
    from microscopic import initial_states,micro_edges
    K=case['bath_cells'];s0=decode(case['initial']);gate=len(s0)//2-1
    live={k:np.full(8,p/2,complex) for k,p in initial_states(case).items()};bins=[]
    for _ in range(case['attempts']):
        new=defaultdict(lambda:np.zeros(8,complex));total=np.zeros(8,complex)
        for (s,b),mass in live.items():
            for t,bt,j,d,da,_,p in micro_edges(s,b,K):
                y=p*(micro_action(d,da)@mass if j==gate else mass)
                if t[-1]:total+=y
                else:new[t,bt]+=y
        live=new
        bins.append([total[0]+total[3],(total[4]+total[7]).conjugate(),2*total[2],2*total[6]])
    return np.array(bins)
