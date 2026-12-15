"""Infinite-volume Ward expansion and finite, unsmoothed external-momentum tests."""
import numpy as np
from numpy import cos,sin,pi
def kernel(p,m,q=None):
    # i=0 transverse, j=1 momentum, 2 and 3 spectators.
    x,y,u,v=p
    R=(2+cos(u))*(2+cos(v))/9
    a,b=(2+cos(x))/3,(2+cos(y))/3
    sx,cy=sin(x/2)**2,cos(y/2)**2
    H=m*m+1.5*(1-a*b*R)
    V=.5*sin(x)*b*R
    W=.5*cos(x)*b*R
    if q is None:
        V2=-.5*sin(x)*R*cy/24
        W2=-R*sx*(1-3*cy)/48
        H1=.5*sin(y)*a*R
        H2=.5*cos(y)*a*R
        return (W/H, V*V/H**2, W2/H,-2*V*V2/H**2,V**2*(H*H2-H1**2)/(4*H**4))
    cp=cos((y+q)/2)
    cm=cos((y-q)/2)
    c=cos(y/2)
    Hp=m*m+1.5*(1-a*(2+cos(y+q))/3*R)
    Vq=.5*sin(x)*R*(1+(c+cp)**2/2)/3
    Wq=R*cos(x)/6+(2*R/3)*((1-sx)*cy/2-sx*((c+cp)**2+(c+cm)**2)/16)
    return Wq/H,Vq**2/(H*Hp)

def integral(n,m):
    z,w=np.polynomial.legendre.leggauss(n)
    z=(z+1)/2
    w=w*z
    x=z*z*pi
    wg=w[None,:,None,None]*w[None,None,:,None]*w[None,None,None,:]
    total=np.zeros(5)
    for j in range(n):
        values=kernel((x[j],x[None,:,None,None],x[None,None,:,None],x[None,None,None,:]),m)
        total += 2*w[j]*np.array([np.sum(wg*v) for v in values])
    return total
def main():
    masses=(.1,.05,.025,.0125)
    print('n m seagull(0) exchange(0) Ward | κ_contact κ_vertex κ_denominator κ')
    old=None
    for n in (24,40,56):
        values=[]
        for m in masses:
            a,b,c,d,e=integral(n,m)
            print(n,m,*(f'{x:.10f}' for x in (a,b,a-b,c,d,e,c+d+e)), flush=True)
            values.append(c+d+e)
        if old is not None:print('refinement max %.4g'%max(abs(np.array(values)-old)))
        if n==56:assert max(abs(np.array(values)-old))<2e-6
        old=np.array(values)
    target=np.log(2)/(12*pi*pi)
    print('log increment %.10f'%target)
    for j in range(1,len(masses)):
        delta=values[j]-values[j-1]
        print('step',masses[j],'%.10f rel %.7f'%(delta,delta/target-1))
    pred=2*values[2]-values[1]
    print('held out %.10f observed %.10f rel(increment) %.7f'%(pred,values[3],(pred-values[3])/(values[3]-values[2])))
    print('β₀ m Z residue*N speed speed(B×1.10)')
    for beta in (0,2,4):
        for m,k in zip(masses,values):
            print(beta,m,'%.9f %.9f 1 %.9f'%(k+beta,1/(k+beta),np.sqrt((k+1.1*beta)/(k+beta))))
if __name__=='__main__':main()
