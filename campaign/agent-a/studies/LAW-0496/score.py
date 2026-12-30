"""LAW-0496. Fixed gate scores. Standard library, no random numbers."""
from math import pi, expm1, sqrt, erfc, atan, cos, hypot
import csv
from statistics import NormalDist
N=NormalDist()
mu=1.66053906892e-27
c=299792458
h=6.62607015e-34
unit=h/(2*pi*mu*c*c)
dt=5.391247e-44
r=-expm1(-9.8*6.37e6/c**2)
theta=2*pi*2.207e-25*c*c*dt/h
def points():
    with open('Xu2b.csv',newline='') as stream:
        for T,ms,C,err in list(csv.reader(stream))[1:]:
            t=float(ms)/1000
            n=int(t/dt)
            A=n*theta**2*r*(1-r)
            yield float(T),t,float(C),float(err),A
def main():
    rows=list(points())
    assert len(rows)==44
    cut=N.inv_cdf(1-.0125/len(rows))
    print('Cs rate %.11g r %.11g theta %.11g cut %.11g'%(r*(1-r)*theta**2/dt,r,theta,cut))
    print('T_ms t_s observed error A local joint zlocal zjoint information_local information_joint')
    results=[[],[]]
    for T,t,C,s,A in rows:
        L=max(0,C-cut*s)
        limits=1/(1+A),1/sqrt(1+2*A)
        need=A*L/(1-L),2*A*L**2/(1-L**2)
        Z=[(C-B)/s for B in limits]
        for i in (0,1):
            results[i].append((Z[i],t,T,need[i]))
        print(' '.join('%.10g'%x for x in (T,t,C,s,A,*limits,*Z,*need)))
    for name,q in zip(('local','joint'),results):
        z,t,T,_=max(q)
        info=max(a[-1] for a in q)
        print('%s failures %d peak %.9g at %.5g s T %.5g ms family p <= %.9g logL vs saturated at peak %.9g'%(name,sum(a[0]>cut for a in q),z,t,T,22*erfc(z/sqrt(2)),-z*z/2))
        print('required info multiple %.10g slope fraction <= %.10g'%(info,1/sqrt(info)))
    print('peak power vs shift .04 sigma .01018447 = %.7g; sigma for 90 pct = %.7g'%(N.cdf(.04/.01018447-cut),.04/(cut+N.inv_cdf(.9))))
    # Table I, MHz. Gap derivative, linear photon dispersion.
    a,p,x,y=384225534.98,777210326.98,546455143.,546474960.7
    P=sqrt(a*p/(x*y))
    print('Li product sqrt minus 1 %.10g sd %.10g'%(P-1,.5*P*hypot(1.6/a,1.25/p,.43/x,.43/y)))
    z=N.inv_cdf(1-.0125/2)
    print('unit %.10g s, threshold %.9g, SR z %.7g'%(unit,z,1.5/2.3))
    for B in (.338,(p*y-a*x)/(p*y+a*x),(p*x-a*y)/(p*x+a*y)):
        for mass in [7.01545,7.]:
            maxv=cos(atan(mass))
            assert B>maxv
            ell=(1.5-z*2.3)*1e-9
            L=sqrt(-ell*(2+ell)*(1-B*B))/B/mass
            print('beta %.11g m %.7g p=1 max %.9g connected %.9g delta %.9g s'%(B,mass,maxv,L,L*unit))
    # Exploratory three-path sodium geometry. T=T1+const.
    # Varying T1 replaces one q drift by 2q, adds the return interval at q.
    obs,err=3.06,.10
    print("Na transferred notch normalized %+.7g +/- %.7g"%(2*(obs-3)/3,2*err/3))
    for exponent in (0,1,2):
        pred=2**(exponent-1)+1
        zz=(obs-pred)/err
        print('Na exponent %d predicted %.6g z %.6g logL relative to quadratic %.7g'%(exponent,pred,zz,-.5*(zz**2-((obs-3)/err)**2)))
    print('Na f %.9g Hz statistical sigma %.9g Hz nominal offset in statistical sigma %.7g'%(24997.3,24997.3*6.7e-6,-2e-4/6.7e-6))
if __name__=='__main__':
    main()
