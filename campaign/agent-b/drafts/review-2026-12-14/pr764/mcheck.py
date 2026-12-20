# Independent numerical value of M = int_0^inf -log(1 - J(z)) dz, J(z) = E[k(z Y)], k(t) = (t/2) K_2(sqrt t)
import numpy as np
from scipy import integrate, special
c=np.pi/24
def k(t): 
    t=np.asarray(t,float); out=np.ones_like(t); m=t>1e-12
    out[m]=t[m]/2*special.kv(2,np.sqrt(t[m])); return out
def J(z):
    f=lambda y: k(np.array([z*y]))[0]*2*c*y*np.exp(-c*y*y)
    return integrate.quad(f,0,np.inf,limit=400,epsabs=1e-14,epsrel=1e-12)[0]
F=lambda z: 4/np.sqrt(6)*(1-J(z))
print("F(.1), F(1), F(10):",F(.1),F(1),F(10))
g=lambda z: -np.log(1-J(z))
parts=[(0,1e-6),(1e-6,1e-3),(1e-3,1),(1,10),(10,100),(100,1e4)]
M=sum(integrate.quad(g,a,b,limit=400,epsrel=1e-11)[0] for a,b in parts)
M+=integrate.quad(lambda z: 8*np.pi/z**2,1e4,np.inf)[0]   # asymptotic tail J ~ 8 pi / z^2
print("M =",M,"  (A's enclosure [6.830807869, 6.831372182])")
