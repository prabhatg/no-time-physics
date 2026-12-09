from common import *
from scipy.integrate import quad
RULES=[('coupled','isolated')]*5
def run(i,rule):
    for c,g0 in product(list(schedules()),(0.,.48)):
        t=flight(c,rule=='observe')[0];g=0 if rule=='isolated' else g0
        if rule=='observe':
            def deriv(v,y):
                q,r,j,h,aa,ab,imp=y
                return [j,h,-q-g*(q-r),-r+g*(q-r),q,r,q-r]
            ini=[1.,0.,0.,0.,0.,0.,0.]
            q,r,j,h,aa,ab,imp=advance(deriv,t,ini)
            mid=advance(deriv,t/2,ini);echo=2*(mid[4]-mid[5])-imp
        else:
            w=math.sqrt(1+2*g);a=math.cos(t);b=math.cos(w*t)
            q=(a+b)/2;r=(a-b)/2;j=(-math.sin(t)-w*math.sin(w*t))/2
            h=(-math.sin(t)+w*math.sin(w*t))/2
            imp=math.sin(w*t)/w;aa=(math.sin(t)+imp)/2;ab=(math.sin(t)-imp)/2
            echo=2*math.sin(w*t/2)/w-imp
        phase=CHI*(aa-ab)
        vals=[{'local_clock_phase':.73*t+.22*aa,'remote_clock_phase':.51*t-.16*ab},
              {'electric_fringe_real':math.cos(phase),'electric_fringe_imag':math.sin(phase)},
              {'spin_echo_phase':CHI*echo},{'remote_energy':(r*r+h*h)/2,'coupler_energy':g*(q-r)**2/2},
              {'test_mass_impulse':imp}][i]
        for k,v in vals.items():yield name(*c,g0),k,v,.01

