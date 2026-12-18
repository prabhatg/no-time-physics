# Reproduce LAW-0286 det M = 27xyz - (1+3S)/2 and read the form as a cubic elastic form.
import numpy as np, sympy as sp
rng=np.random.default_rng(1); worst=0
for _ in range(2000):
    n=rng.normal(size=3); n/=np.linalg.norm(n)
    u=np.cross(n,rng.normal(size=3)); u/=np.linalg.norm(u); v=np.cross(n,u)
    hp=np.outer(u,u)-np.outer(v,v); hx=np.outer(u,v)+np.outer(v,u)
    Q=lambda a,b: 1.5*np.dot(np.diag(a),np.diag(b))-0.5*np.trace(a@b)
    M=np.array([[Q(hp,hp),Q(hp,hx)],[Q(hx,hp),Q(hx,hx)]])
    x,y,z=n**2; worst=max(worst,abs(np.linalg.det(M)-(27*x*y*z-(1+3*(x*x+y*y+z*z))/2)))
print('max |det M - formula| over 2000 random directions',worst)
# the form (3/2)sum h_aa^2 - tr(h^2)/2 on traceless h: weight on diagonal (E) and off-diagonal (T2) strains
E=np.diag([1,-1,0.]); T=np.zeros((3,3)); T[0,1]=T[1,0]=1
for name,h in [('diagonal traceless (E)',E),('off-diagonal (T2)',T)]:
    print(name,'form/tr(h^2) =',(1.5*np.sum(np.diag(h)**2)-0.5*np.trace(h@h))/np.trace(h@h))
