"""Radiation Wilson factor of two prescribed conserved current histories."""
from measure import np, roots_legendre, line, pi, K, free, flight
def exposure(n):
    x,w=roots_legendre(n)
    # Uniform vx=.5, lateral offset +/-sin²(pi*t/8).
    t=4*(1+x); y=np.sin(pi*t/8)**2
    vx=.5;vy=(pi/8)*np.sin(pi*t/4)
    mu=(1+x)/2
    phi=pi*(1+x)/4
    # Octant with either sign x. y,z reflections give 4 equivalent patches.
    nx=mu[:,None]
    ny=np.sqrt(1-nx**2)*np.cos(phi[None,:])
    weight=w[:,None]*w[None,:]*pi/8*4
    total=0.
    for k,d in zip(5*(1+x),5*w):
        sy=-2j*np.sin(k*ny[:,:,None]*y)*vx
        cy=2*np.cos(k*ny[:,:,None]*y)*vy
        for sign in (-1,1):
            phase=np.exp(1j*k*(1-sign*nx*vx)*t)*w*4
            jx=np.einsum('ijk,ik->ij',sy,phase)
            jy=np.einsum('ijk,ik->ij',cy,phase)
            transverse=abs(jx)**2+abs(jy)**2-abs(sign*nx*jx+ny*jy)**2
            total+=d*k*np.exp(-k*k/4)*np.sum(transverse*weight)
    return total/(4*K*(2*pi)**3)
a,b=exposure(48),exposure(72)
print("chi n48 n72",line(a,b))
assert abs(a-b)<1e-8 and b>0
t,S=free(320,.0625,.1,.8)
hit=flight(S,t)[0,1]
print("q V per_launch_mod even+ even- odd+ odd- loss, phase zero")
for q in [1,2]:
    V=np.exp(-q*q*b)
    print(q,line(V,V*hit,hit*(1+V)/2,0,0,hit*(1-V)/2,1-hit))
