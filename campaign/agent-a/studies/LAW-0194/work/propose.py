"""Dense transverse sums folded only by interchange and signs, binary64 proposal."""
import math
import numpy as np
from scipy.optimize import brentq

print("face,W,L,e2x8,eta,p,energy_nano")
for face in [0,1]:
  for W in [8,16]:
    a = 2*np.pi/W
    for L in [16,32,48,64]:
        q = 2*np.pi*np.arange(L)/L
        x = np.sin(q/2)**2
        z = np.arccosh(9/(2+np.cos(q))-2)**2/4 if face else x
        i,j = np.triu_indices(L//2+1)
        freq = np.full(L//2+1,2)
        freq[[0,-1]] = 1
        weight = freq[i]*freq[j]*(2-(i==j))
        shell = x[i]+x[j]
        h = x[:,None]+shell[None,:]
        omega = 2/a*np.sqrt(z[:,None]+(z[i]+z[j])[None,:])
        omega[0,0] = np.inf
        h[0,0] = 1
        w = np.arccosh(3*(math.cosh(a)+2)/(2+np.cos(q))-2)/a
        for n in [1,4]:
            for eta in [0,1]:
                pref = n/8/(2*(a*L)**3)*weight[None,:]*(shell[None,:]/h)*(1+eta*h)**2/omega
                for p in range(L//2+1):
                    recoil = w[(p-np.arange(L))%L]
                    j = np.zeros(L)
                    j[1:] = (w[p]-recoil[1:])/(2/a*np.sin(q[1:]/2))
                    j[0] = (math.cosh(a*w[p])+2)*np.sin(q[p])/((2+np.cos(q[p]))*math.sinh(a*w[p]))
                    d = recoil[:,None]+omega
                    g = pref*(j[:,None]**2)
                    def f(e):
                        return w[p]-e-np.sum(g/(d-e))
                    hi = min(w[p],d.min()-1e-12)
                    root = hi if f(hi)>=0 else brentq(f,-5,hi)
                    print(face,W,L,n,eta,p,round(1e9*root),sep=",")
