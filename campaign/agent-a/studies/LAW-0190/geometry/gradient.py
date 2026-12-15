import test as f
import numpy as np
from scipy.optimize import brentq
def triangle(m,Y,p):
    x=m*m
    R,F=f.B,f.F
    e,A=f.calc(x,R,1.)
    # Stable cos difference, with cancellation guard for near-equal lines
    a,b=f.Byz*F(f.ax-p),f.Byz*F(f.ax+p)
    db=f.Byz*2/3*np.sin(f.ax)*np.sin(p)
    dz=(x+1.5)*db/(f.h*a*b)
    def term(C):
        k,B=f.calc(x,C,1.)
        d=2*(np.sinh((k+e)/2)**2-np.sinh(Y/2)**2)
        value=A*np.sinh(k+e)/(2*np.sinh(k)*d)
        grad=(1/np.tanh(k)+np.sinh(k+e)/d-1/np.tanh(k+e))/(2*np.sinh(k))
        return value,value*grad
    left,_=term(a)
    right,_=term(b)
    _,limit=term((a+b)/2)
    use=dz<1e-5*(x+1.5*(1-a))
    q=np.divide(left-right,dz,out=limit,where=~use)
    return f.avg(q/(f.h*f.h*a*b))
def run(n):
    f.setup(n)
    out=[]
    for m in (.1,.05,.025,.0125):
        x=m*m
        target=f.pair(x)[0](0)+1/(2*np.pi**2)
        p=f.rest(x)
        B,rates,edge=f.pair(x,1,p)
        y=brentq(lambda z:B(z)-target,0,.9999999*edge,xtol=1e-15)
        q2=4*np.sin(p)**2
        T=triangle(m,y,p)
        dY=4*q2*T/(6*rates(y)[3])
        b,r,e=f.pair(x)
        y0=brentq(lambda z:b(z)-target,0,.99999*e,xtol=1e-15)
        assert abs(1+2*triangle(m,y0,0)/r(y0)[1])<1.e-10
        print('n %d m %.5f P %.8f Y %.8f T %.8f dY %.8f dY/Y %.8f'%(n,m,p,y,T,dY,dY/y))
        out.append(dY/y)
    return np.array(out)
A=run(44)
B=run(60)
C=run(74)
print('change %.3g %.3g'%(max(abs(A-B)),max(abs(B-C))))
assert max(abs(B-C))<1.e-5
