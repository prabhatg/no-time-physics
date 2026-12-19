"""Additive matter and elementary-particle kinetic screens. Natural masses in GeV."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
from flint import ctx,acb,arb as A
from scipy.integrate import quad,solve_ivp
import numpy as np
ctx.prec=144
one=A(1);H=A('6.58212e-25');HC=A('1.97327e-16')
year=A(31557600);Gyr=year*10**9;solar=A('1.98847e30')
c=A(299792458);joule=A('1.602176634e-10');kg=c*c/joule
Mpc=A('3.0856775814913673e22')
H0=A('67400')/Mpc;om=A('.315');rad=A('.000092');lam=1-om-rad
ai=one/3401
Q=(A(5)/3).gamma()*(16/(5*A.pi()))**(one*2/3)/(6*A(62)/75)
L=[('A','11.545','7.512','24.927'),('B','18.419','13.075','31.152')]
speeds=[30000,c/1000,550000]
def coeff(x):return Q*(one/A('1.22089e19')/A(x).sqrt())**(one*8/3)
def kick(m,g):return coeff(g)*m**(one*17/3)
def limit(t,v,g):
    m=((v/c)**2*H/(6*coeff(g)*t))**(one*3/11)
    assert m.rel_accuracy_bits()>85 and (6*kick(m,g)*t/H/m**2).overlaps((v/c)**2)
    return m
def E(a):return (rad+om*a+lam*a**4).sqrt()/a**2
def integ(a,b,p):
    if a==b:return A(0)
    val=acb.integral(lambda x,h:x**(p+1)/(rad+om*x+lam*x**4).sqrt(analytic=h),a,b)
    assert val.imag.contains(0) and val.real.rel_accuracy_bits()>100
    chk=quad(lambda x:x**(p+1)/np.sqrt(.000092+.315*x+.684908*x**4),float(a),float(b),epsabs=1e-13,epsrel=1e-12)[0]
    assert abs(chk-float(val.real))<1e-10
    return val.real/H0
def vals(*arg):return ' '.join('%.10g'%float(x) for x in arg)
def report(z,T,tk,tr):
    print('formation pre post effective kinetic Gyr',z,vals((T-tr)/Gyr,tr/Gyr,T/Gyr,tk/Gyr))
    for name,g,lo,hi in L:
        for speed in speeds:
            v=A(speed);center=limit(T,v,g)
            print('mass',name,vals(v/1000),'center',center.str(13),'G envelope, kineticOnly, reset',vals(limit(T,v,lo),limit(T,v,hi),limit(tk,v,g)),vals(limit(tr,v,g)) if tr>0 else 'NA')
            if z==1:assert abs(center/limit(10*Gyr,v,g)-1)<A('.2')
def expansion():
    report('free10',10*Gyr,10*Gyr,10*Gyr)
    for z in [0,.5,1,2,5,10]:
        a=1/(one+A(str(z)))
        pre=integ(ai,a,2)/a**2
        post=integ(a,one,0)
        w=10*H0*E(a);d=w*post
        kinetic=pre*d.cos()**2+post/2+(2*d).sin()/(4*w)
        pot=pre*d.sin()**2+post/2-(2*d).sin()/(4*w)
        assert (kinetic+pot).overlaps(pre+post)
        report(z,pre+post,kinetic,post)

def additive():
    Na=A('21.424')
    p=A('.938272');n=A('.939565');e=A('.000510999')
    for name,g,_,_ in L:
        K=11*kick(p,g)+12*kick(n,g)+11*kick(e,g)
        J=11*kick(p,g)/p+12*kick(n,g)/n+11*kick(e,g)/e
        N=kg/Na
        sigma=c*(6*N*K/H/kg**2).sqrt()
        heat=3*(J-K/(Na*N))/H*year*10**9
        assert sigma<A('1e-9') and heat<A('.01')
        print(name,'Na K, kg rms m/s, internal eV/atom/year and 10Gyr, J/kg/year',vals(K,sigma,heat,heat*10**10,heat*joule*N/10**9))
        print(name,'free mass minus measured proxy GeV per atom',vals(11*p+12*n+11*e-Na))
        a=(5*A.pi()/16)*(A('1.22089e19')*A(g).sqrt()/kg)**4
        print(name,'P(whole kg first Y<=1) upper bound',a.str(9))
        for v in [120,150,170]:
            for size in ([100,1000,7478,10000,100000] if v==150 else [7478]):
                T=A('.983')/v/H
                b=2*A.pi()*T/(size*Na*A('133e-9')/HC)
                price=2*T*b**2/3
                loss=price*size*K
                assert (-loss).exp()>A('.06')
                print(name,'fringe v N loss additive atom whole',v,size,vals(loss,price*size*kick(Na,g),price*kick(size*Na,g)))
def ballistic():
    ai0=float(ai)
    def hub(a):return np.sqrt(9.2e-5+.315*a+.684908*a**4)/a**2
    def kernel(a0):
        # In units of c/H0 and momentum diffusion divided by H0.
        def rhs(t,Y):
            a=np.exp(t)
            return np.array([a*a,Y[0]/a**2,2*Y[1]/a**2])/hub(a)
        sol=solve_ivp(rhs,(np.log(ai0),np.log(a0)),[0.,0.,0.],method='DOP853',rtol=1e-11,atol=1e-16)
        assert sol.success
        def lag(a):return quad(lambda b:1/(b**3*hub(b)),a,a0,epsabs=1e-10,epsrel=1e-11)[0]
        D=quad(lambda a:a/hub(a)*lag(a)**2,ai0,a0,epsabs=1e-13,epsrel=1e-10)[0]
        assert abs(sol.y[2,-1]/D-1)<1e-8
        return D
    z=5;D=kernel(1/(1+z))
    print('ballistic dimensionless kernel at z=5 %.11g'%D)
    for name,g,_,_ in L:
        zf=1
        a=one/2
        T=integ(ai,a,2)/a**2+integ(a,one,0)
        ref=float(limit(T,c/1000,g))
        for mass in (5.,10.,ref,100.):
            rms=float((2*coeff(g)*A(mass)**(one*11/3)/H/H0).sqrt()*c/H0/Mpc)*np.sqrt(D)
            print('ballistic z5 mass rms_Mpc power10h khalf_h/Mpc',name,vals(mass,rms,np.exp(-(10*.674*rms)**2),np.sqrt(np.log(2))/(.674*rms)))
        # Post-score sensitivity for a 95% *sufficient* energy-process bound.
        f=A('.05')**(one*3/11)
        print('maximal-process sufficient .05 limits 30/299.79/550 km s',name,*[(f*limit(T,A(v),g)).str(12) for v in speeds])
if __name__=='__main__':
    additive()
    expansion()
    ballistic()
