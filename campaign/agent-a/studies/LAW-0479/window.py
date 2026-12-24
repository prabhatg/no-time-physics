"""Exact algebra and exploratory gap-window test."""
from slab import result, L0, R, phi, gamma, D, L,H, w,r,base,slab
from math import pi,exp
import z3 as z
from scipy.integrate import quad
def ask(label,expect,*args):
    s=z.SolverFor("QF_NRA")
    s.add(*args)
    a=str(s.check())
    print(label,a)
    assert a==expect
x,d,p,t,u,v,A,B,q,w1,w2=z.Reals("x d p t u v A B q w1 w2")
T='sat';F='unsat'
pole=[0<x,x<1,d>0,(1-x)*(1+d-x)==1,p*(1+(1-x)**2)==1]
ask('stable anchor with zero eigenvalue',F,d>0,(1+d)==1)
ask('fixed mass lighter than matched 0478',F,*pole,d==1,4*x<=p)
ask('fixed mass lighter than nominal KSVZ proton comparison',F,*pole,d==1,1000*x<=390*p)
ask('necessary conditional floor violated',F,*pole,d>=B,B>0,x*(2+B)<B)
ask('tiny mass with finite spin projection',T,*pole,x==z.Q(1,10**12),p>z.Q(1,2))
ask('nonzero area mismatch',F,A>0,A*u-A*v==0,u!=v)
ask('break area with additional curvature',T,A>0,B>0,u>0,(A+B)*u==A*v,u!=v)
ask('diagonal calibration hides sign',T, A>0,B>0,t>u,u>0,(A*t-B*u)!=(A*t+B*u))
ask('mixed violates strict log concavity',F,A>0,B>0,t>u,u>0,(A*t-B*u)**2<=(A-B)*(A*t*t-B*u*u))
ask('positive mixture can be strictly concave in log',F,A>0,B>0,(A*t+B*u)**2>(A+B)*(A*t*t+B*u*u))
ask('fixed SN old HESS joint',F,q==15713,108*q<82600*100,q<7700)
ask('fixed SN only',T,q==15713,108*q<82600*100)
ask('SN tenfold',F,q==15713,1080*q<82600*100)
# Conditional numerical screens, not confidence limits. Units of q are 10^-23.
# A conservative internal subinterval of x from slab.py. Use narrower than .105812 to .118288.
ask('mass subwindow if anchor free',T,*pole,107<=1000*x,1000*x<=117,1000*x<210*p)
ask('mass subwindow if anchor frozen',F,*pole,107<=1000*x,1000*x<=117,d==1)
ask('HB and RGB unit coefficients',F,w1==768,w2==338,w1<47000,w2<130)
ask('HB and RGB suppressed electron coefficient',T,w1==768,w2==0,w1<47000,w2<130)
# Ward diffusion in an empty gap: y''=(k^2+m0^2)y-m0^2*A.
# Integrate against normalized 30 x^2(1-x)^2 on gaps 25..100 um.
def pair(k,sign=-1,anchor=1.,eps=0.):
    import numpy as np
    # Change ss, keep aa,as row fixed. Add an optional dimensionless kinetic mixing.
    from scipy.linalg import eigh
    val,vec=eigh([[1.,-1.],[-1.,1+anchor]],[[1.,eps],[eps,1.]])
    lens=L0/np.sqrt(val)
    def calc(z):
        terms=np.array([slab(l,z,D,k) for l in lens])
        aa=vec[1]**2@terms
        yy=(vec[0]*vec[1]*[1,-sign])@terms
        return aa,yy
    return calc
for k in (0,2*pi/1000):
    for sign,delta,eps in ((-1,1,0),(-1,.25,0),(-1,4,0),(1,1,0),(-1,1,.1)):
        fn=pair(k,sign,delta,eps)
        def test(x,j):
            z=25+75*x
            a,y=fn(z)
            W=30*x*x*(1-x)**2
            dd=60*(1-6*x+6*x*x)/75**2
            return (a*W if j==0 else y*((1+(k*L0)**2)*W-L0**2*dd))
        left,right=[quad(test,0,1,args=(j,),epsabs=1e-12)[0] for j in (0,1)]
        print('k %.8f sign %d anchor %.2f kinetic %.2f scalar %.8g spin %.8g relative error %.8g'%
              (k,sign,delta,eps,left,right,0. if abs(right/left-1)<1e-12 else right/left-1))
        if sign==-1 and eps==0:assert abs(right/left-1)<1e-12
        else:assert abs(right/left-1)>.001
# finite readout via composite Simpson weights, including signed noise propagation
for n in (4,8,16,32,64):
    a=y=na=ny=0.
    for i in range(n+1):
        x=i/n
        A,Y,_=result(25+75*x)
        coef=(1 if i in (0,n) else (4 if i%2 else 2))/(3*n)
        W=30*x*x*(1-x)**2
        J=W-L0**2*60*(1-6*x+6*x*x)/75**2
        a+=coef*A*W;y+=coef*Y*J/R
        na+=(coef*W)**2;ny+=(coef*J)**2
    print('subintervals %d residual %.8g scalar %.8g norms %.8g %.8g'%(n,y/a-1,a,na**.5,ny**.5))
