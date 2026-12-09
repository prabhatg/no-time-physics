from common import *
from scipy.integrate import quad
RULES=[('finite_arm','instantaneous')]*5
def run(i,rule):
    # Linear TT wave normal to planar equal arms. H is the projected strain.
    # Use complex unit-amplitude phasors and integrate the photon history.
    for w,L,phi,pol in product((.15,1.35),(1.,2.3),(0.,.8),(0.,.39)):
        def resp(start,arm,length):
            proj=math.cos(2*(arm-pol))
            if rule=='observe':return .5*proj*quad(lambda s:math.cos(w*(start+s)+phi),0,2*length,epsabs=1e-13)[0]
            if rule=='instantaneous':return length*proj*math.cos(w*start+phi)
            return .5*proj*(math.sin(w*(start+2*length)+phi)-math.sin(w*start+phi))/w
        x=resp(0.,0,L);y=resp(0.,math.pi/2,L);diag=resp(0.,math.pi/4,L)
        vals=[{'roundtrip_phase_per_strain':.81*x},{'pulse_pair_interval_shift':resp(.37,0,L)-x},
              {'differential_radar_per_strain':(x-y)/2},{'diagonal_arm_per_strain':diag/2},
              {'unequal_arm_residual':x-resp(0,0,L*.67)/.67}][i]
        yield from yield_values(name(w,L,phi,pol),vals)
