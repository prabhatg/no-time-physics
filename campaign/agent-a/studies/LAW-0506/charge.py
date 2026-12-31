"""Wilson determinant directly on the full zone. Proper vertex, per unit Dirac species."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from math import pi,asinh,log,sqrt,exp,expm1
import numpy as np
from scipy.special import roots_legendre
me=.000510999
cut=1.22089e19
m0=expm1(me/cut)
def wilson(m,n):
    v,u=roots_legendre(n)
    v=(v+1)/2;u=u/2
    w=u[:,None,None]*u[None,:,None]*u[None,None,:]
    a=asinh(pi/m)
    y=0.
    # split log radial interval to resolve the upper end
    r,s=roots_legendre(n)
    for lo,hi in zip([0.,min(a,5.),max(min(a,5.),a-6.)],[min(a,5.),max(min(a,5.),a-6.),a]):
        if lo==hi:continue
        for t,b in zip((lo+hi)/2+(hi-lo)*r/2,s*(hi-lo)/2):
            p=m*np.sinh(t)
            h=p*v
            angles=[p,h[:,None,None],h[None,:,None],h[None,None,:]]
            W=m+sum(2*np.sin(k/2)**2 for k in angles)
            x=[np.sin(k)**2 for k in angles]
            c=[np.cos(k) for k in angles]
            R=W**2+sum(x)
            # x and y are either maximal/nonmaximal or both nonmaximal
            def term(i,j):
                return x[i]*x[j]*(2*(W+c[i])*(W+c[j])/R-1)**2
            y+=4*b*m*np.cosh(t)*p**3/pi**4*np.sum(w*(2/R**2)*(1-term(0,1)-term(1,2)))
    return y

def clifford():
    x=np.array([[0,1],[1,0]],complex)
    y=np.array([[0,-1j],[1j,0]])
    z=np.diag([1,-1])
    return np.array([np.kron(x,m) for m in [x,y,z]]+[np.kron(y,np.eye(2))])

def triplet(m,n):
    # Direct four-dimensional midpoint torus, even trace integrand in each axis.
    g=clifford()
    I=np.eye(4)
    v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
    U=[np.kron(np.eye(4),q[:,None]) for q in v]
    a=pi*(np.arange(n)+.5)/n
    total=0.
    for block in np.array_split(np.arange(n**4),max(1,n**4//1200)):
        k=a[np.array(np.unravel_index(block,(n,)*4))]
        cs=np.cos(k)[:,:,None,None]
        sn=np.sin(k)[:,:,None,None]
        D=(4+m)*np.eye(12)-sum(U[j]@(cs[j]*I-1j*sn[j]*g[j])@U[j].T for j in range(4))
        S=np.linalg.inv(D)
        V=sn[:2]*I+1j*cs[:2]*g[:2,None]
        A=(U[0].T@S@U[1])@V[1]@(U[1].T@S@U[0])@V[0]
        total+=np.trace(A@A,axis1=-2,axis2=-1).sum().real
    return -total/(2*n**4)
if __name__=='__main__':
    print('m K20 K32 K44')
    for m,ref in [(.1,.042290903434732),(.3,.020181333700959),(1,.004979342635757),(8,5.577589853186e-5),(m0,.88353561838)]:
        vals=[wilson(m,n) for n in (20,32,44)]
        print('%.10g'%m,*['%.12g'%x for x in vals])
        assert abs(ref-vals[-1])<1e-7
    for n in [3,5,7,9,11,13]:
        z=triplet(m0,n)
        print('directional n',n,'K %.12g leading %.12g'%(z,1/(81*4**4)))
        if n==11:z11=z
    assert abs(z-z11)<1e-10
    print('operator bound on absolute directional K %.9g'%(2/(8/3)**4))
    for name,h in [('none',0.),('control',3*wilson(8,24)),('directional',z)]:
        a=4*pi*(vals[-1]+h)
        b=4*pi*h
        R=64*(pi*pi-9)/27/a**4
        print(name,'inverse %.10g heavy %.9g ratio %.10g cycles %.8g relative to data %.7g'%(a,b,R,1/R,R/5.7069218682e-9))
        print('OPAL electron leading log %.8g anomaly leading %.8g'%(log(6.07/1.81)/(3*pi*a),1/(2*pi*a)))
    print('putative rest energies GeV %.10g %.10g'%(cut*log(9+3*m0),cut*log(11/3+m0)))
    print('visible spectrum 0505 log plus directional, approximate Wilson finite term %.8g'%(77.2223401+8*(pi*4*.013391998663+4*pi*z)))
