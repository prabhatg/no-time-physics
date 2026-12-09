from common import *
from scipy.integrate import quad
RULES=[('metric','Newtonian_limit'),('metric','no_precession'),('metric','matched_redshift'),
       ('metric','matched_redshift'),('metric','matched_redshift')]
def run(i,rule):
    if i<2:
        if i==0:
            yield 'S2_2018','relativistic_redshift_scale',.90 if rule=='observe' else (1. if rule=='metric' else 0.),2*math.hypot(.09,.15)
        else:
            yield 'S2_2020','Schwarzschild_precession_scale',1.10 if rule=='observe' else float(rule=='metric'),.38
        return
    # First post-Newtonian PPN observables. γ and β do not change the
    # leading gravitational + transverse Doppler clock term.
    for eccentricity,mu_a in product((.35,.884),(.0002,.0008)):
        e= eccentricity; beta=1.;gamma=.35 if rule=='matched_redshift' else 1.
        pot=mu_a/(1-e);v2=mu_a*(1+e)/(1-e)
        if rule=='observe':
            # first-order Binet perturbation: secular cos(f) Fourier mode
            C=quad(lambda f:(1+e*math.cos(f))**2*math.cos(f),0,2*math.pi)[0]/math.pi
            precess=3*math.pi*C*mu_a/(e*(1-e*e))
        else:precess=2*math.pi*mu_a/(1-e*e)*(2+2*gamma-beta)
        vals=[{'redshift_per_mu_a':(pot+.5*v2)/mu_a},
              {'precession_per_mu_a':precess/mu_a},
              {'limb_delay_coefficient':1+gamma}][i-2]
        yield from yield_values(name(e,mu_a),vals)
