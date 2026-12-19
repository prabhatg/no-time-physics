import numpy as np
def drive(x):
    a,b,c=x[:,5:].T
    det=a*c-b*b
    def solution(u,v):
        t=(c*u-b*v)/det;l=(a*v-b*u)/det
        return np.c_[t,l,l-t]
    # Units k_z² per scalar mode intensity. Common overall normalization.
    change=solution(1,2)
    bare=solution(2,-3)
    conf=solution(8/3,-5/3)
    maxwell=solution(1,-1)
    assert abs(conf-bare-(2/3)*change).max()<1e-10
    return np.c_[x[:,:3],change,bare,conf,maxwell]
def study(hi,lo):
    X=np.loadtxt(hi+'.dat');Y=np.loadtxt(lo+'.dat')
    full=drive(X);prev=drive(Y)
    for d in np.unique(X[:,0]):
        for n in (4,192):
            i=(X[:,0]==d)&(X[:,1]==n)
            b=full[i,5]
            print(int(d),n,'range, drift, pass count',*['%.7g'%z for z in [b.min(),b.max(),abs(b-prev[i,5]).max()]],sum(abs(b)<.005))
    return full
X=study('matrix792','matrix680')
Y=study('low384','low256')
np.savetxt('stress.dat',np.r_[Y,X],fmt='%.12g')
for z in X[-2:]:print('q8',*['%.7g'%v for v in z])
