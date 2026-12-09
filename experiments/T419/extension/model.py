"""T419 extension. Finite round-trip clock, rearmed by local atomic phase."""
import math


def endpoint_analytic(emission, arm, p):
    # Two conformal legs of identical comoving span on the same principal axis.
    if p == 1:
        return emission * math.exp(2 * arm)
    return (emission**(1-p) + 2*(1-p)*arm)**(1/(1-p))


def endpoint_integrated(emission, arm, p, panels):
    # Integrate each leg dx/dt=t^(-p) from its real starting time.
    def leg(start):
        def distance(t):
            h=(t-start)/panels
            return h*sum((start+(i+.5)*h)**(-p) for i in range(panels))
        lo,hi=start,start+1
        while distance(hi) < arm:
            hi=start+2*(hi-start)
        for _ in range(46):
            mid=(lo+hi)/2
            if distance(mid)<arm: lo=mid
            else: hi=mid
        return (lo+hi)/2
    return leg(leg(emission))


def read(c, config, numerical=0):
    f=config["calibration"]["atom_cycles"]/config["calibration"]["rest_interval"]
    actual=immediate=1.
    history=[]
    dwell=c["dwell_cycles"]/f
    for j in range(c["laps"]):
        emission=actual
        def bounce(t):
            if numerical:
                return endpoint_integrated(t,c["arm"],c["p"],numerical)
            return endpoint_analytic(t,c["arm"],c["p"])
        immediate=bounce(immediate)
        actual=bounce(actual)
        history.append(dict(emission=emission,returned=actual,atomic_phase_at_return=f*(actual-1)))
        if j+1<c["laps"]:
            actual+=dwell
    return actual-immediate, (c["laps"]-1)*dwell, actual, history
