"""Check the exit. Reconstruct the first link charge at the Euclidean turning slice."""
from bounce import *
from write import run
for q in [3000,10000]:
    for h,L,n,T in [(.4,28,48,9),(.2,30,96,9)]:
        b=Bounce(q,h,L,n,T)
        u,z,p=b.solve(b.seed()).reshape(3,n+1,-1)
        j=(p[1]-p[0])/b.dt*(u[0]**2+u[1]**2)*.5
        zero=0*u[0]
        start=np.r_[u[0],zero,z[0],zero,j/u[0],zero,0.]
        EA=state(q,'A',h,L)[4]
        for g in [0.,.11]:
            a=run(q,0,h=h,L=L,T=150. if g else 40.,tail=40.,gamma=g,tol=1.e-9,start=start)
            out('q h drag E-EA Oinitial peak final',q,h,g,a[0,1]-EA,a[0,4],max(a[:,4]),a[-1,4])
