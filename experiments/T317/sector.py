"""Static relativistic shell snapshots driven by a conserved occupation pattern."""
import math
from functools import lru_cache
from scipy.integrate import quad

TITLE = "A compact shell changes internal clock and radar readings at fixed exterior mass"
MODEL = """Each post-contact specimen and outgoing carrier prepare a separate static spherical thin-shell witness. Set c=G=1, shell ADM mass M=0.8, home areal radius h=2, and exterior mirror radius b=9+width. Convert the excitation centroid of the sites and the carrier at the departure point to shell radius R=5+centroid in calibrated length units. This transducer and its radial scale are supplied. All excitation is placed in this one shell. The centroid sets radius, while the ADM mass stays fixed. In 3+1 dimensions with signature (-+++), use Schwarzschild outside, f(r)=1-2M/r, and flat space inside with lapse sqrt(f(R)) relative to the time coordinate normalized at infinity. The angular metric is r² dΩ² and the lapse is continuous at R. Junction stresses and static supports are prescribed; the series of complete measurements on independent snapshots is compared to vacuum or the initial shell. No motion of the shell during a pulse is modeled. Each snapshot permits one unit of asymptotic coordinate-time exposure for the clock reading and an independent full two-way radial echo (its duration is not limited by that exposure). T315 sums the home proper-time shifts relative to flat space. T316 averages the fractional received-frequency shift of an internal emitter seen at b over the snapshots. T317 sums home-proper echo delays relative to the flat round trip. G378 sums the excess of the proper radial distance h to b on the static slices. G379 sums the change, relative to the initial shell, in the exterior clock's vacuum-subtracted shift; Birkhoff shielding predicts zero at fixed ADM mass. The echo includes the negative home-clock lapse factor as well as positive exterior coordinate delay. Signed shifts are retained. Analytic antiderivatives are checked against independent quadrature split at the shell; the exterior control uses fixed ADM mass in one calculation and the conserved inventory in the other. Removing M yields zero shifts. The exact static spherical solution, junction, meter, mass scale, asymptotic clock, preparation and support are model inputs. This is a hypothetical compact-source timing experiment with no astrophysical data fit or dynamical gravitational radiation."""

STUDIES = [
    ("Home clock deficit inside a gravitating shell", "geometric time", "Do the paid records predict the signed inside-clock shift accumulated against a vacuum reference?"),
    ("Clock-frequency shift across the shell", "fractional frequency", "Can the reader recover the internal-to-external frequency ratio when the shell radius changes?"),
    ("Proper echo delay on the shell interior clock", "geometric time", "Can the return record resolve the two-way proper echo after both optical delay and home clock redshift?"),
    ("Proper length across the boundary of a compact shell", "geometric length", "Can the record resolve the excess spatial length on the independently prescribed static slice?"),
    ("Exterior clock response to shell redistribution", "geometric time", "Does the fixed-mass exterior retain its vacuum-subtracted clock shift as the shell moves?"),
]

MASS = 0.8
HOME = 2.0


@lru_cache(None)
def snapshot(width, radius, mode):
    outer = 9.0 + width
    lapse = math.sqrt(1.0 - 2.0 * MASS / radius)
    outer_lapse = math.sqrt(1.0 - 2.0 * MASS / outer)
    if mode == 0:
        boundary = 2.0 * MASS
        optical = outer - radius + boundary * math.log((outer-boundary)/(radius-boundary))
        def primitive(r):
            return math.sqrt(r*(r-boundary)) + boundary * math.acosh(math.sqrt(r/boundary))
        proper = primitive(outer) - primitive(radius)
    else:
        optical = quad(lambda r: 1.0/(1.0 - 2.0*MASS/r), radius, outer, epsabs=1e-12)[0]
        proper = quad(lambda r: 1.0/math.sqrt(1.0 - 2.0*MASS/r), radius, outer, epsabs=1e-12)[0]
    # Light crosses the flat interior at dr/dt=lapse; the home clock measures lapse*dt.
    echo_shift = 2.0*lapse*((radius-HOME)/lapse + optical) - 2.0*(outer-HOME)
    return lapse-1.0, lapse/outer_lapse-1.0, echo_shift, proper-(outer-radius)


def readings(events, width, mode):
    totals = [0.0] * 5
    initial_inventory = events[0][6].bit_count() + events[0][2]
    for departure, _, _, _, carrier, _, _, mask in events:
        inventory = mask.bit_count() + carrier
        assert inventory == initial_inventory
        if mode == 0:
            moment = sum(j*((mask >> j) & 1) for j in range(1, width+1)) + departure*carrier
        else:
            sites = [j for j in range(1, width+1) if mask & (1 << j)]
            moment = sum(sites + [departure]*carrier)
        radius = 5.0 + moment/inventory
        for i, v in enumerate(snapshot(width, radius, mode)):
            totals[i] += v
        exterior_mass = MASS if mode == 0 else MASS * (inventory/initial_inventory)
        outer = 9.0 + width
        totals[4] += math.sqrt(1.0-2.0*exterior_mass/outer)-math.sqrt(1.0-2.0*MASS/outer)
    totals[1] /= len(events)
    return tuple(totals)
