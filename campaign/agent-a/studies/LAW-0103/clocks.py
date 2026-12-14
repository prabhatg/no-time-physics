import numpy as np
from model import make
x,z,e=make()
c=(sum(z)-z[15]+sum(w for i,j,w in e if i!=15 and j!=15))/100
u=x[15]/100
v=(z[15]+sum(w for i,j,w in e if i==15 or j==15))/100
print('calibration center, A X,Z, angular gap',c,u,v,2*np.hypot(u,v))
def load(name):return np.loadtxt(name+'.csv',delimiter=',',skiprows=1)
for case in ['split','square','square2','direct']:
    y=load(case)
    r=load('joint')
    print(case,'norm, ledger drift, A B wave connected peak changes',abs(y[:,2]-1).max(),abs(y[:,3]-y[0,3]).max(),abs(y[:,4:8]-r[:,4:8]).max(0))
    assert abs(y[:,2]-1).max()<1e-8
    if case=='square2':print('refinement',abs(y-load('square')).max())
    if case=='direct':print('DCT versus Bessel',abs(y-r).max())
