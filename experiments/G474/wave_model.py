"""A piecewise constant trace-free tidal tensor in a Brinkmann plane wave."""
import math

GAIN = 0.36

def matrix(angle, strength):
    co, si = math.cos(2 * angle), math.sin(2 * angle)
    return strength * co, strength * si

def propagate(initial, profile, steps):
    x, y = initial
    state = (x, y, 0., 0., 0.)  # x,y,dx/du,dy/du, flat-frame t
    for ang, amp, width in profile:
        a, b = matrix(ang, GAIN * amp)
        def derivative(s):
            x, y, vx, vy, _ = s
            ax, ay = a * x + b * y, b * x - a * y
            return vx, vy, ax, ay, 1 + .5 * (vx*vx + vy*vy + x*ax + y*ay)
        h = width / steps
        def shift(s, d, h):
            return tuple(v+h*r for v, r in zip(s, d))
        for i in range(steps):
            d1 = derivative(state)
            d2 = derivative(shift(state, d1, h/2))
            d3 = derivative(shift(state, d2, h/2))
            d4 = derivative(shift(state, d3, h))
            state = tuple(z+h*(a+2*b+2*c+d)/6 for z,a,b,c,d in zip(state,d1,d2,d3,d4))
    return state

def transfer(initial, profile, gain):
    x, y = initial
    vx = vy = 0.
    u = 0.
    for angle, amp, width in profile:
        ca, sa = math.cos(angle), math.sin(angle)
        pos = [ca*x+sa*y, -sa*x+ca*y]
        vel = [ca*vx+sa*vy, -sa*vx+ca*vy]
        for j, k in enumerate((amp*gain, -amp*gain)):
            q = math.sqrt(abs(k))
            if k == 0:
                pos[j] += width * vel[j]
                continue
            C = (math.cosh if k > 0 else math.cos)(q*width)
            S = (math.sinh if k > 0 else math.sin)(q*width) / q
            p, v = pos[j], vel[j]
            pos[j], vel[j] = C*p+S*v, k*S*p+C*v
        x, y = ca*pos[0]-sa*pos[1], sa*pos[0]+ca*pos[1]
        vx, vy = ca*vel[0]-sa*vel[1], sa*vel[0]+ca*vel[1]
        u += width
    return x, y, vx, vy, u+.5*(x*vx+y*vy)

def reading(key, case, mode, steps):
    seq = case['pulses']
    if mode == 'rival' and key in ('oblique','coprop','wallclock','span','kick'):
        # Same measured plus response in the calibration frame, discard cross polarization.
        seq = [(0,amp*math.cos(2*ang),dur) for ang,amp,dur in seq]
    elif mode == 'rival':
        seq = sorted(seq, key=lambda e: e[0])
    def beam(initial):
        if mode == 'measured':
            return propagate(initial,seq,steps)
        return transfer(initial,seq,case['calibration']['differential_acceleration']/case['calibration']['baseline'])
    initial = case['marker']
    x,y,vx,vy,t = beam(initial)
    gam = 1+.5*(vx*vx+vy*vy)
    u = sum(d for a,b,d in seq)
    if key == 'oblique':
        return gam - .6*vx - .8*(gam-1) - 1
    if key == 'coprop':
        return gam-(gam-1)-1
    if key == 'wallclock':
        return 1/gam-1
    if key == 'span':
        return math.hypot(x,y)-math.hypot(*initial)
    if key == 'kick':
        return vy
    if key == 'sideband':
        return (gam-vx)-(gam+vx)
    if key == 'reuniongate':
        gate = 3.5
        assert t < gate
        return u + (gate-t)/gam - gate
    A, B = beam((1.,0.)),beam((0.,1.))
    if key == 'area':
        return A[0]*B[1] - A[1]*B[0] - 1
    if key == 'twist':
        return A[1]-B[0]
    return y + case['drift']*vy-initial[1]
