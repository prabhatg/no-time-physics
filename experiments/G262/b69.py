from common import *
RULES=[('lorentz','galilean')]*5
def run(i,rule):
    # Two identical rest masses start at home. Opposite prescribed impulses
    # launch one clock, reverse it at the wall, and stop it at reunion.
    for L,p,m in product((1.1,2.8),(0.,.45,1.15),(1.,1.8)):
        E=math.hypot(m,p);u=p/E
        if p==0:lab=2*L;proper=lab;span=L;ratio=1.;work=0.
        elif rule=='observe':
            # Compare coordinate encounters to an independently advanced comoving
            # transverse light oscillator and canonical Hamiltonian velocity.
            lab=2*brentq(lambda t:p/math.sqrt(p*p+m*m)*t-L,0,100)
            proper=lab*math.sqrt(1-u*u)
            span=math.sqrt((L/(1+u))*(L/(1-u)))*(1-u*u)
            ratio=math.sqrt((1-u)/(1+u))
            work=math.sqrt(p*p+m*m)-m
        else:
            rel=rule=='lorentz'
            lab=2*L/(u if rel else p/m)
            proper=lab*(m/E if rel else 1.)
            span=L*(m/E if rel else 1.)
            ratio=(m/(E+p)) if rel else 1/(1+p/m)
            work=(E-m) if rel else p*p/(2*m)
        vals=[{'traveler_cycles':proper,'home_cycles':lab},{'Ramsey_real':math.cos(.81*proper),'Ramsey_imag':math.sin(.81*proper)},
              {'rest_rod_in_traveler_frame':span},{'receding_light_frequency_ratio':ratio},
              {'launch_work':work,'turn_impulse':2*p}][i]
        for k,v in vals.items():yield name(L,p,m),k,v,.01
