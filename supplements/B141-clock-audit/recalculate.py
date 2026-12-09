"""T379 case-4 high-precision audit. Python 3 and mpmath 1.3.0."""
import json
from mpmath import mp


def phase_rate(theta, speed, steps):
    # The branch action S(v) = omega(k)-v*k satisfies S'(v) = -k(v), S(0) = theta.
    def momentum(u):
        return mp.asin(mp.tan(theta)*u/mp.sqrt(1-u*u))
    action = theta - mp.quad(momentum, [0, speed])
    # Independently extremize omega(k)-v*k without using this inverse group-velocity expression.
    def omega(k):
        return mp.acos(mp.cos(theta)*mp.cos(k))
    k = mp.findroot(lambda x: mp.diff(omega,x)-speed,(mp.mpf('0'),mp.mpf('1')))
    from_dispersion = omega(k) - speed*k
    assert abs(from_dispersion-action)<mp.mpf('1e-75')
    return dict(k_rad_per_cell=k, rest_exposure_rad=2*steps*theta,
                reunion_phase_rad=2*steps*action, dimensionless_rate=action/theta)


def solve():
    mp.dps=90
    v=mp.mpf(3)/5
    steps=40
    small=phase_rate(mp.mpf(1)/4,v,steps)
    large=phase_rate(mp.mpf(4)/5,v,steps)
    # The comparator is the companion T378 ideal translating mirror clock.
    # A unit rest gap contracts by sqrt(1-v²); outbound and inbound closing speeds differ.
    gap=mp.sqrt(1-v*v)
    period=gap/(1-v)+gap/(1+v)
    optical=2/period
    diff=large['dimensionless_rate']-small['dimensionless_rate']
    def print64(value):
        return mp.nstr(value,64,strip_zeros=False)
    return {
        'decimal_significant_figures':64, 'internal_decimal_digits':mp.dps,
        'updates_per_leg':steps, 'speed_cells_per_update':'3/5',
        'turning_position_cells':24,'reunion_position_cells':0,
        'theta_1_over_4': {k:print64(x) for k,x in small.items()},
        'theta_4_over_5': {k:print64(x) for k,x in large.items()},
        'optical_dimensionless_rate':print64(optical),
        'signed_large_minus_small_rate':print64(diff),
        'minimum_common_rate_worst_error':print64(abs(diff)/2),
        'minimax_common_rate':print64((large['dimensionless_rate']+small['dimensionless_rate'])/2),
        'signed_large_minus_optical_rate':print64(large['dimensionless_rate']-optical),
    }


if __name__=='__main__':
    print(json.dumps(solve(),indent=2))
