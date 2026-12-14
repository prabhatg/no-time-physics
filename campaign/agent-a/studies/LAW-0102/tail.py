"""Exploratory extension beyond the frozen constant interval."""
from audit import read,base,T,target
import numpy as np
from scipy.linalg import block_diag,expm
d=np.linspace(-80,80,40001)
err=np.array([abs(read(u)-target).max() for u in d])
print('wider grid',d[err.argmin()],err.min(),'continuous lower bound',err.min()-.002*T[-1])
A=base[:20,:20]
B=base[20:,20:]
width=max(np.linalg.eigvalsh(A)[-1],np.linalg.eigvalsh(B)[-1])-min(np.linalg.eigvalsh(A)[0],np.linalg.eigvalsh(B)[0])
direct=block_diag(A,B)
start=np.zeros(40)
start[::5]=8**-.5
y=np.array([expm(-1j*t*direct)@start for t in T]).reshape(-1,2,2,2,5)
z=np.stack([(y.conj()*np.flip(y,j)).sum((1,2,3,4)).real for j in [2,3]]+[(abs(y[...,2])**2).sum((1,2,3))],1)
r=abs(z-target).max()
deviation=2*.19*(2+T[-1]*.19)/(80-width)
print('width static-error maximum-tail-deviation tail-lower',width,r,deviation,r-deviation)
np.savetxt('wide.csv',np.c_[d.reshape(-1)[:-1:100],err[:-1].reshape(-1,100).min(1)],fmt='%.12g',delimiter=',',comments='',header='left,minimum_next_100_nodes')
