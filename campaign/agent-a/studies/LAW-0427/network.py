"""Units hbar = 1, frequency scale = 1. Basis A,L,R,B,dL,dR."""
import numpy as np
from scipy.linalg import expm
I=np.eye(6)
A,L,R,B,D,E=I
g=np.sqrt(3)/2
J=np.array([L+D,R+E]).T/np.sqrt(2)
K=np.array([A,(L-D)/np.sqrt(2),(R-E)/np.sqrt(2),B]).T
Q=J@J.T
def system(sign):
    h=np.diag([g,1,g,0,sign],1)
    return h+h.T
def kick(i,phase=np.pi):
    return I+(np.exp(1j*phase)-1)*np.outer(J[:,i],J[:,i])
def go(h,t):
    return expm(-1j*h*t)
def word(h,ts,ops):
    z=A
    for t,k in zip(ts,ops):
        z=k@go(h,t)@z
    return B@go(h,ts[-1])@z
a=np.pi/3
b=np.pi/2
times=[a,b,a]
