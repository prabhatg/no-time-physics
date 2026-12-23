"""Independent geometry, transient response and proposed laboratory check."""
from math import pi,sqrt,cos,exp
from scipy.special import ive
from scipy.integrate import quad
from scipy.stats import norm
import numpy as np
def green(i,j):
    # inverse combinatorial Laplacian of infinite cubic lattice
    # u=1/sqrt(1+t), finite tail with limit 2/(4pi)^(3/2)
    def integrand(u):
        x=2*(u**-2-1)
        if x>5e8:return 2/(4*pi)**1.5
        return 2*ive(i,x)*ive(j,x)*ive(0,x)/u**3
    return quad(integrand,0,1,epsabs=1e-14,epsrel=1e-11)[0]
for d in [4/3,sqrt(2)]:
    R=np.array([[0.,1,d,1],[1,0,1,d],[d,1,0,1],[1,d,1,0]])
    J=np.eye(4)-.25
    L=np.linalg.pinv(-J@R@J/2)
    print('ratio, side and opposite conductance',d,-L[0,1],-L[0,2])
    assert abs(L[0,2]-(1/(2-d)-2/d)/2)<1e-12
for n in [4,8,16,32,64]:
    u,v=green(n,0),green(n,n)
    print('spacing, inverse Green diagonal ratio, 4pi n Gside',n,u/v,4*pi*n*u)
assert abs(u/v-sqrt(2))<.001
# Four sides in [0.995,1.005], both diagonals >=1.36 rule out common resistance.
# Conservative independent Gaussian 1-sigma max 0.004 on each block's SIX readings.
for sigma in [.004,.006,.01]:
    se=sigma/4
    alpha=min(1,12*norm.sf(.005/se))
    print('sd per block, simultaneous tail bound, joint coverage lower',sigma,alpha,1-alpha)
for m in [4,16]:
    w=2*pi/m
    print('shares, phase per step, split/common at exact null',m,w,(1-cos(m*w))/(m*(1-cos(w))))
# Grounded random walk: identical endpoint resistance on two graphs with unequal commute times.
for edges in [[(0,1),(1,2)],[(0,1),(1,2),(1,3)]]:
    A=np.zeros((len(edges)+1,)*2)
    for i,j in edges:A[i,j]=A[j,i]=1
    D=A.sum(axis=1)
    H=np.diag(D)-A
    x=np.zeros(len(D));x[0],x[2]=1,-1
    def hit(i,j):
        I=[k for k in range(len(D)) if k!=j]
        return np.linalg.solve(H[np.ix_(I,I)],D[I])[I.index(i)]
    print('resistance and commute',x@np.linalg.pinv(H)@x,hit(0,2)+hit(2,0))
for sigma,bias in [(.004,.002),(.003,.00025)]:
    se=sigma/4
    side=(.003-bias)/se
    diag=(sqrt(2)-1.377-bias)/se
    print('SD, bias, power lower at square',sigma,bias,max(0.,1-8*norm.sf(side)-4*norm.sf(diag)))
