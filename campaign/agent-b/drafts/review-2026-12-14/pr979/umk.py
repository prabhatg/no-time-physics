import numpy as np
# first-order momentum change per step ~ g*tau*sum y^3 * delta y for y=cos(kx+alpha): nonzero only if 4k = 0 mod 2pi (umklapp)
for N,m in [(4,1),(8,2),(8,1),(12,3),(12,1),(6,1),(16,4),(16,2)]:
    x=np.arange(N); k=2*np.pi*m/N; a=np.pi/8
    y=np.cos(k*x+a); d=(np.roll(y,-1)-np.roll(y,1))/2
    print("N=%2d k=%.4f*pi 4k/2pi=%.2f  sum y^3 dy = %+.6f"%(N,k/np.pi,4*k/(2*np.pi),(y**3*d).sum()))
