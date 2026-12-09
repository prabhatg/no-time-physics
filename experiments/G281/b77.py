from common import *
from scipy.integrate import quad
RULES=[('FLRW','mild_stretch','static'),('open_coast','flat_coast','flat_LCDM'),
       ('open_coast','flat_coast'),('open_coast','flat_coast','flat_attenuated'),
       ('flat_LCDM','open_coast','flat_coast')]
BAO=[(.510,13.62,.25,20.98,.61,-.445),(.706,16.85,.32,20.08,.60,-.420),
     (.930,21.71,.28,17.88,.35,-.389),(1.317,27.79,.69,13.82,.42,-.444),
     (2.330,39.71,.94,8.52,.17,-.477)]
def run(i,rule):
    if i==0:
        yield 'DES-1504','stretch_exponent',{'observe':1.003,'FLRW':1.,'mild_stretch':.85,'static':0.}[rule],2*math.hypot(.005,.010)
        return
    for z,dm,sm,dh,sh,rho in BAO:
        model=('open_coast' if i!=4 else 'flat_LCDM') if rule=='observe' else rule
        E=lambda q:math.sqrt(.3*(1+q)**3+.7) if model=='flat_LCDM' else 1+q
        if rule=='observe' and i!=4:
            # Numerically propagate the transverse Jacobi field for the open
            # coasting reference instead of using sinh(log(1+z)).
            state=advance(lambda x,y:np.array([y[1],y[0],1.])/(1+x),z,[0.,1.,0.])
            D=state[0]
        else:
            radial=quad(lambda x:1/E(x),0,z)[0]
            D=math.sinh(radial) if model=='open_coast' else radial
        if i==1: value=(1+z)-E(z);key='redshift_drift_over_H0';tol=.01
        if i==2: value=D/(1+z);key='angular_distance_H0_over_c';tol=.01
        if i==3:
            # Equal emitted luminosity, conventional luminosity distance.
            value=1/((1+z)*D)**2
            if model=='flat_attenuated':
                value*=(math.log1p(z)/math.sinh(math.log1p(z)))**2
            key='scaled_flux';tol=.01
        if i==4:
            F=dm/dh
            if rule=='observe':value=F
            else:value=D*E(z)
            key='AP_ratio'
            # Model-independent, delta-method uncertainty including the
            # published within-bin correlation. No global likelihood is used.
            tol=2*F*math.sqrt((sm/dm)**2+(sh/dh)**2-2*rho*sm*sh/(dm*dh))
        yield name(z),key,value,tol
