"""Midpoint characteristic integration in cosmic proper time. Redshift shells with their individual emission scale factors."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from math import sqrt,exp,hypot,pi
g=.1; C=100*pi*pi/30
def equilibrium(T):
    # Equilibrium comparison, never used to close the collisionless system.
    m=.3/T
    return 32768*T**4/(2*pi*pi)*quad(lambda x:x*x*hypot(x,m)/np.expm1(hypot(x,m)),0,70,epsabs=1.e-13)[0]
def run(B,dt,keep=False):
    n=int(60/dt);a2=np.zeros(n)
    # Every bin carries a fixed comoving energy at injection.
    D=.04*(1-np.exp(-dt*g))*np.exp(-dt*g*np.arange(n))
    A=1.;V=0.;M=.04;H0=sqrt(.04/3);old=None
    out=[]
    def density(i,A):
        u=a2[:i]/A**2;E=np.sqrt(.36+.64*u)
        return B*(D[:i]@E)/A**3,B*(D[:i]@(u/E))*.64/(3*A**3)
    for i in range(n):
        # Midpoint log scale factor estimated from the left Friedmann equation.
        Ah=A*exp(dt*H0/2)
        a2[i]=Ah**2
        Mmid=M*exp(-dt*g/2)
        vr=(V+(1-B)*Ah*(M-Mmid))/Ah**4
        hr=density(i,Ah)[0]+B*(M-Mmid)/Ah**3
        H=sqrt((Mmid/Ah**3+vr+hr)/3)
        A*=exp(dt*H);M=.04*exp(-(i+1)*dt*g);V+=(1-B)*Ah*D[i]
        v=V/A**4;m=M/A**3
        r,P=density(i+1,A)
        h=sqrt((m+v+r)/3)
        row=np.array([(i+1)*dt,A,m,v,r,P,h,4*C**.25*V**.75/3])
        if keep: out.append(row)
        if old is not None and old[3]>.001>=v:
            cross=old+(row-old)*((old[3]-.001)/(old[3]-v))
            if not keep:return cross[4]/cross[3]
        old=row;H0=h
    return cross,np.array(out)
if __name__=='__main__':
    T=(.001/C)**.25
    print('Tv, equal-temperature hidden/visible, .366 ratio rho/rad',T,equilibrium(T)/.001,equilibrium(.366*T)/.001)
    for B in (0,.001,.01,.1):
        c,r=run(B,.025,True)
        Th=brentq(lambda t:equilibrium(t)-c[4],.001,.2) if B else 0.
        t,a,m,v,e,P,H,S=r.T
        res=np.gradient(H,.025,edge_order=2)+.5*(m+4*v/3+e+P)
        print('B cross',B,c,'ratio',c[4]/.001,'equiv Th/Tv',Th/T,'late rhoh/rad',e[-1]/v[-1],
          'late entropy',S[-1],'Raychaudhuri residual',abs(res).max())
        if B==.01:np.savetxt('thermal.csv',r[::10],delimiter=',',comments='',fmt='%.11g',
           header='t,a,parent,visible,hidden,pressure,H,visible_entropy')
    a,b=[brentq(lambda B:run(B,dt)-.01,0,.1,xtol=1e-12) for dt in (.05,.025)]
    print('max B coarse fine delta',a,b,abs(a-b))
    assert abs(a-b)<1e-5
