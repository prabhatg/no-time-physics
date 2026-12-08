"""Finite one-excitation, two-clock interferometer on a tagged common carrier."""
import numpy as np
from scipy.linalg import block_diag

def walk(m,k):
    return np.diag(np.exp([-1j*k,1j*k]))@np.array([[np.cos(m),-np.sin(m)],[np.sin(m),np.cos(m)]])

def frame(m,k,analytic):
    seed=np.array([1,1j])/np.sqrt(2)
    if analytic:
        w=np.arccos(np.cos(m)*np.cos(k))
        P=(walk(m,k)-np.exp(1j*w)*np.eye(2))/(-2j*np.sin(w))
        u=P@seed
    else:
        ev,V=np.linalg.eig(walk(m,k));u=V[:,np.argmin(np.angle(ev))]
    u=u*np.exp(-1j*np.angle(np.vdot(seed,u)))/np.linalg.norm(u)
    return np.column_stack((u,[-u[1].conj(),u[0].conj()]))

def k_for(m,v):
    return np.arcsin(v*np.tan(m)/np.sqrt(1-v*v))

def leg(m,k,layers,dx):
    w=np.arccos(np.cos(m)*np.cos(k))
    f=frame(m,k,True)
    return np.exp(1j*k*dx)*f@np.diag(np.exp(np.array([-1j,1j])*w*layers))@f.conj().T

