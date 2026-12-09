from common import *
RULES=[('invariant','no_dilation'),('invariant','speed_average'),('invariant','euclidean'),('invariant','no_dilation'),('invariant','no_dilation')]
def run(i,rule):
    if i==4:
        beta=.338
        yield 'Li7-storage-ring','boost_identity',math.sqrt(1-beta**2) if rule=='no_dilation' else 1.,2.3e-9
        return
    for beta,L,wait in product((0.,.31,.72),(1.2,2.),(.0,.9)):
        # Two pulses emitted at the same clock: stationary dwell then coast
        # to a fixed lab beacon; outbound leg velocity v, return -v.
        if beta:coast=2*L/beta
        else:coast=2*L
        gamma=1/math.sqrt(1-beta**2)
        lab=coast+wait
        if rule=='observe':
            # Minkowski norm of each piece; compute photon frequency from
            # the contraction of its wavevector with the observer's velocity.
            proper=math.sqrt(coast**2-(beta*coast)**2)+wait
            shifted=(1-beta)*gamma
        else:
            proper=coast/gamma+wait
            if rule=='no_dilation':proper=lab
            elif rule=='speed_average':proper=lab*math.sqrt(1-(beta*coast/lab)**2)
            shifted=(1-beta)*(1 if rule=='no_dilation' else gamma)
        vals=[{'home_minus_traveler':lab-proper},{'phase_cycles':proper*.81/(2*math.pi)},
              {'radar_length_in_coasting_frame':L if rule=='euclidean' else L/gamma},
              {'outbound_frequency_ratio':shifted}][i]
        yield from yield_values(name(beta,L,wait),vals)
