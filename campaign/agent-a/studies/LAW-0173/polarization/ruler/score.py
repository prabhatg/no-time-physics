import numpy as np
from math import pi
R=np.loadtxt('data.txt',skiprows=1)
assert R.shape==(64,17)
for T in [8,10]:
    A=R[R[:,0]==T]
    D=A[A[:,1]==2]
    assert np.array_equal(D[:,5],A[A[:,1]==4][:,5])
    err=(D[:,5]*24/pi)**.25/(2*T/3)-1
    print('T',T,'timelike RMS %.6f bias %.6f'%(np.mean(err**2)**.5,np.mean(err)))
    for d in [2,4]:
        Q=A[A[:,1]==d]
        e=Q[Q[:,6]>0,7]/d-1
        print('d',d,'missing',16-len(e),'RMS %.6f bias %.6f penalized %.6f'%(np.mean(e**2)**.5,e.mean(),((sum(e**2)+16-len(e))/16)**.5))
print("fp fn noiseOK algWrong algOK algCycle ratWrong ratOK ratCycle",*R[:,8:].sum(axis=0).astype(int))
assert R[:,12].sum()==64
# Three antichains, every cross-layer link between consecutive layers.
for n in [1,4]:
    cases=[]
    for shift in range(3):
        level=(np.arange(3*n)//n+shift)%3
        L=(level[:,None]-level[None,:]==1).astype(int)
        assert not np.any(L@L@L)
        K=n*L-L@L
        cases.append((K-K.T,level[:,None]>level[None,:]))
    for j in range(3):
        assert np.array_equal(cases[j][0],cases[j-1][0])
        assert not np.array_equal(cases[j][1],cases[j-1][1])
    print("VERIFIED at b=1/%d three distinct orders share the same signed commutator"%n)
for P in [np.array([[0,0],[1,0]]),np.zeros((2,2))]:
    assert not np.any(P*((P@P)==1))
print("VERIFIED two-event bypass ambiguity")
