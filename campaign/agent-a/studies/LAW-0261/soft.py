"""Double spacelike continuum at rest. Dimensionless momenta in T units."""
from math import pi,sqrt
import numpy as np
from scipy.special import roots_legendre,expit
def rho(w,k,m,g):
    z=w/k
    assert abs(z).max()<1
    L=np.arctanh(z)-.5j*pi
    a=w-g*g/(6*k)*L
    b=k+g*g/(6*k)*(1-z*L)
    d=a*a-b*b-m*m
    return -np.imag(a/d)/pi,-np.imag(b/d)/pi
def soft(T,Q,m,N,h=1,alpha=.06,cut=.8):
    g=sqrt(4*pi*alpha);e=m/T
    assert Q<=.25*T and m<=.1*T
    y,v=roots_legendre(N)
    k=(y[:,None]+1)*(.8*g-e/(2*cut))/2+e/(2*cut)
    r=k*cut-e/2
    w=r*y-e/2
    a,b=rho(w,k,0,g)
    c,d=rho(w+e,k,Q/T,g)
    z=a*c-b*d
    assert z.min()>=0
    f=expit(-w)-expit(-w-e)
    val=(.8*g-e/(2*cut))/2 * v @ ((k*k*r*z*f)@v)
    return 192*h*h*(Q/m)**2*(T/m)**2*val
def show():
    M=2.435e18;f2=M*.938272;m=9059.32
    D=m*m*f2/32;H=sqrt(D/3)/M
    print('Q T cut/margin q16 q32 q64 narrow halfAlpha h0')
    for q,T in [(60000,300000),(60000,500000),(90000,500000),(90000,600000)]:
        C=m**3/(32*pi*f2)*D/(4*H*(pi**2/30)*106.75*T**4)
        a,b,c=[soft(T,q,m,i) for i in (16,32,64)]
        z=soft(T,q,m,32,h=0)
        print(q,T,*['%.10g'%x for x in (C*c,a,b,c,soft(T,q,m,64,cut=.6),soft(T,q,m,64,alpha=.03),z)])
        assert z==0 and abs(b/c-1)<.01
if __name__=='__main__':show()
