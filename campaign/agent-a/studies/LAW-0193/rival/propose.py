"""Ordinary floating proposals only. All claims checked separately."""
import numpy as np
from scipy.optimize import brentq
from math import pi,sqrt,sinh,cosh
print('D,L,kappa,low1e7,high1e7,edgeL1e7,edgeH1e7,chargeL1e7,chargeH1e7')
def box(x):
    n=round(10**7*x)
    return n-1,n+1
for D,L in [(24,24),(48,48),(24,48),(24,96),(48,96)]:
    mode=L//D
    M=pi*sqrt(2)/D
    m=sinh(M/2)
    p=2*pi/L
    a=(2+np.cos(p*np.arange(L)))/3
    b=a[:,None,None]*a[None,:,None]*a[None,None,:]
    c=(3+2*m*m)/b-2
    E=np.arccosh(c)
    R=2/(b*np.sinh(E))
    def bubble(w,shift):
        S=E+np.roll(E,(shift,shift),(0,1))
        return np.mean(R*np.roll(R,(shift,shift),(0,1))*np.sinh(S)/(np.cosh(S)-cosh(w*M)))
    edge=(E+np.roll(E,(mode,mode),(0,1))).min()/M
    charged=E[mode,mode,0]/M
    inv=bubble(0,0)+1/(2*pi**2)
    for k in [-1,0,1,8]+([64,512] if D==48 else []):
        shift=mode*int(k>=0)
        cap=edge if shift else 2.
        def inverse(w):
            return inv-bubble(w,shift)+max(0,k)*(2-2*np.cos(p*mode))**2*(2-2*cosh(w*M))
        w=brentq(inverse,0,cap-1e-7)
        print(D,L,k,*box(w),*box(cap),*box(charged),sep=',')
