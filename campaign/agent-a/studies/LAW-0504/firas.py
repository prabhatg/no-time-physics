"""FIRAS monopole release, conditional band test of real incoming pairs."""
import numpy as np
from statistics import NormalDist
c,h,k=299792458.,6.62607015e-34,1.380649e-23
v,I,r,s=np.loadtxt('firas.csv',delimiter=',',skiprows=1).T
f=v*c*100
q=np.array([1000,176,-203,145,77,-5,-22,32,53,25,-3,7,29,29,3,-2,16,20,11,2,7,11,9,3,-4,-1,3,3,-1,-3,0,3,9,15,8,3,-2,0,-6,-6,0,2,8])/1000
ix=np.arange(len(v))
C=q[abs(ix[:,None]-ix[None,:])]*np.outer(s,s)*1e-6
assert len(q)==len(I)==43 and min(np.linalg.eigvalsh(C))>0
def bb(T):return 2*h*f**3/c**2/np.expm1(h*f/(k*T))*1e20
K=81*c*c/(4*np.pi*h)
def test(n,L=I):
    w=np.zeros_like(f)
    df=np.diff(f[:n])*np.pi*1e-20
    w[:n-1]+=df/2
    w[1:n]+=df/2
    F=w@L
    H=(w/f)@L
    G=K*H**4/F**3
    d=G*(4*w/f/H-3*w/F)
    return G,np.sqrt(d@C@d),F,F/H
print("n  last_GHz  required_g  sd_local  W/m2  harmonic_GHz")
for n in range(2,44):
    G,sd,F,a=test(n)
    print("%d %.4f %.7f %.7f %.7g %.4f"%(n,f[n-1]/1e9,G,sd,F,a/1e9))
print("five centers tests")
for T in [2.724,2.725,2.726]:
    print("T %.3f shifted g %.7f"%(T,test(5,I+bb(T)-bb(2.725))[0]))
# Fixed tangent at E = h*62 GHz. Truncate band at the fifth center.
# Integrate the positive dual kernel against left endpoint lower bounds.
L=62e9
assert 2*L>f[4] and min(np.diff(I[:5]))>0
w=12*c**2/(h*L**4)*1e-20*(2*L*np.log(f[1:5]/f[:4])-np.diff(f[:5]))
G=w@I[:4]
sdev=np.sqrt(w@C[:4,:4]@w)
z=NormalDist().inv_cdf(1-.025/(2*2*42))
print('monotone lower %.7f sd %.7f z %.5f shifted lower %.7f'%(G,sdev,z,w@(I+bb(2.724)-bb(2.725))[:4]-z*sdev))
print('Gaussian 90pct power max sd %.6f'%((G-4)/(z+NormalDist().inv_cdf(.9))))
print("Planck full analytic g %.7f"%(81/2*(2*1.202056903159594)**4/(np.pi**4/15)**3))
assert G>4 and test(43)[0]<4
