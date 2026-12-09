"""Finite heat release in a flat FLRW fluid; independent expanding-cell integrator."""
from math import exp, sqrt
K=.5  # 8πG/3 in model units
AE=.35
AO=1.
P=.40
MIRROR=.055
OPACITY=.7
MD,CR,CH,LAMBDA=1.10,.060,.021,.72
CASES=[("unfired",1,0,1,.61,.75,.20),("photons",1,1,1,.61,.80,.10),
       ("thermal",1,1,1,.61,.10,.80),("late",1.2,-1.15,1.4,.79,.44,.36),
       ("early",1.1,.9,.85,.46,.22,.70),("storage",1.2,1.,1.1,.52,0,0),
       ("signed_reverse",1,-1,1,.61,.80,.10)]
UNITS=["t0","t0","1/t0","L0","L0"]

def qint(f,a,b,n=160):
    h=(b-a)/n
    return h*(f(a)+f(b)+sum((4 if j%2 else 2)*f(a+j*h) for j in range(1,n)))/3

def coefficients(case,active):
    _,q,v,m,ap,f,h=case
    w=(.8*q*v)**2/(625*m) if active else 0.
    return w,(MD+2*m-(f+h)*w,CR+f*w*ap,CH+h*w*ap**2)

def analytic(case,active,dust=False,clear=False):
    name,q,v,m,ap,f,h=case
    W,after=coefficients(case,active)
    if dust: after=(MD+2*m,CR,CH)
    def values(a,co):
        md,cr,ch=co
        hub=sqrt(K*(md/a**3+cr/a**4+ch/a**5+LAMBDA))
        dt=1/(a*hub)
        return dt,dt/a,dt/sqrt(1+P**2/a**2)
    traversals=[(AE,ap,(MD+2*m,CR,CH)),(ap,AO,after)]
    clock=sum(qint(lambda a:values(a,co)[2]-values(a,co)[0],lo,hi) for lo,hi,co in traversals)
    chi=sum(qint(lambda a:values(a,co)[1],lo,hi) for lo,hi,co in traversals)
    da=AE*chi
    l,r=ap,AO
    for _ in range(46):
        mid=.5*(l+r)
        if qint(lambda a:values(a,after)[1],ap,mid,40)<2*MIRROR:l=mid
        else:r=mid
    delay=qint(lambda a:values(a,after)[0],ap,(l+r)/2)
    if qint(lambda a:values(a,after)[1],ap,AO)<2*MIRROR: raise ValueError("unreturned")
    drift=1/(AE*values(1,after)[0])-1/(AE*values(AE,(MD+2*m,CR,CH))[0])
    opacity=0. if clear else OPACITY*h*W*qint(lambda a:values(a,after)[0]/a**3,ap,AO)
    dl=chi/AE*exp(opacity/2)
    return [clock,delay,drift,da,dl]

def evaluate(case,active,n):
    name,q,v,m,ap,f,h=case
    W,_=coefficients(case,active)
    # State coordinates: dust, radiation and nonrelativistic thermal energy
    # per coordinate cell, proper time, null range, moving minus home time,
    # optical depth. Integrate dE=-p dV rather than analytic scaling.
    y=[MD+2*m,CR/AE,CH/AE**2,0.,0.,0.,0.]
    first_H=sqrt(K*(sum(y[:3])/AE**3+LAMBDA))
    echo=None;emission=None;chi_emit=None
    for seg,(lo,hi) in enumerate(((AE,ap),(ap,AO))):
        if seg:
            y[0]-=(h+f)*W;y[1]+=f*W;y[2]+=h*W
            emission=y[3];chi_emit=y[4]
        def rhs(x,state):
            ed,er,eh=state[:3];hub=sqrt(K*((ed+er+eh)/x**3+LAMBDA))
            dt=1/(x*hub)
            return [0.,-er/x,-2*eh/x,dt,dt/x,dt*(1/sqrt(1+P**2/x**2)-1),
                    OPACITY*h*W*dt/x**3 if seg else 0.]
        ds=(hi-lo)/n
        for i in range(n):
            x=lo+i*ds
            old=y
            k1=rhs(x,y);k2=rhs(x+ds/2,[u+ds*s/2 for u,s in zip(y,k1)])
            k3=rhs(x+ds/2,[u+ds*s/2 for u,s in zip(y,k2)])
            k4=rhs(x+ds,[u+ds*s for u,s in zip(y,k3)])
            y=[u+ds*(a+2*b+2*c+d)/6 for u,a,b,c,d in zip(y,k1,k2,k3,k4)]
            if seg and echo is None and y[4]>=chi_emit+2*MIRROR:
                frac=(chi_emit+2*MIRROR-old[4])/(y[4]-old[4])
                echo=old[3]+frac*(y[3]-old[3])-emission
    if echo is None: raise ValueError("unreturned")
    last_H=sqrt(K*(sum(y[:3])+LAMBDA))
    # Photon flux F=L exp(-tau)/(4π χ² (1+z)²); an uncorrected standard
    # candle returns the inferred luminosity distance below.
    return [y[5],echo,last_H/AE-first_H,AE*y[4],y[4]/AE*exp(y[6]/2)],y

def rows(axis):
    for case in CASES:
        name,q,v,m,ap,f,h=case;W,after=coefficients(case,True)
        p=analytic(case,True)[axis]-analytic(case,False)[axis]
        alt=analytic(case,True,dust=axis!=4,clear=axis==4)[axis]-analytic(case,False)[axis]
        a,y=evaluate(case,True,640);b,_=evaluate(case,False,640)
        c,_=evaluate(case,True,160);d,_=evaluate(case,False,160)
        e0=MD+2*m+CR/AE+CH/AE**2
        ledger=dict(case=name,charge=q,drive=v,mass=m,kick=.8,release_scale_factor=ap,
          release_work=W,photon_injection=f*W,heat_injection=h*W,retained_strain=(1-h-f)*W,
          receiver_rest_pair=2*m,single_receiver_work_B119_units=W*625/2,initial_dust=MD+2*m,initial_photon=CR/AE,initial_heat=CH/AE**2,
          final_dust=y[0],final_photon=y[1],final_heat=y[2],vacuum_density=LAMBDA,
          vacuum_pressure=-LAMBDA,final_matter_p_dV_work=e0-sum(y[:3]),
          total_initial_cell_energy=e0+LAMBDA*AE**3,final_cell_energy=sum(y[:3])+LAMBDA,
          vacuum_p_dV_work=-LAMBDA*(1-AE**3),optical_depth=y[6],
          final_pressure=y[1]/3+2*y[2]/3-LAMBDA)
        yield ledger,dict(case=name,prediction=p,evaluator=a[axis]-b[axis],alternative=alt,
             coarse=c[axis]-d[axis],absolute_reading=a[axis],unfired=b[axis],unit=UNITS[axis])

# Added after checking the preceding published result.
CASES.extend([('matched_early', 1.08, 1.06, 1.2, 0.47, 0.38, 0.49), ('matched_late', 1.08, 1.06, 1.2, 0.71, 0.38, 0.49)])
