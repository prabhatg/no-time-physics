"""Clock, frequency, and pencil-beam tests in a homogeneous anisotropic background."""
import math
from numpy.polynomial.legendre import leggauss

TITLE = "A moving clock and a narrow light beam through anisotropic expansion"
MODEL = """Use a hypothetical 3+1 axisymmetric Bianchi I metric ds²=-dt²+A²dx²+B²(dy²+dz²), c=1, emitter t=0 with A=B=1. Piecewise constant directional Hubble rates are externally imposed. A contact of incoming occupation n and swap s selects slab duration 0.48+0.11s in cosmic proper time, Hx=0.14+0.24n and Hy=Hz=0.14-0.12n in inverse time. Match A,B and the photon covariant momenta continuously at interfaces. The mean expansion rate remains 0.14 at every contact. Calibrate empty isotropic slabs and the occupied response with these fixed rates. A geodesic test clock of unit rest mass with conserved x momentum p=0.8 accumulates dτ=dt/sqrt(1+p²/A²). T318 scores τ minus comoving time. For comoving emission and reception the two axial redshifts are A_obs-1 and B_obs-1; T319 takes their signed difference. G380 and G381 measure the axial and transverse coordinate ranges from radial null geodesics; they are also physical separations on the normalized emission slice. G382 measures the angular diameter distance of a transverse emission-frame rod observed along x from a comoving receiver. A small observed angle changes the transverse conserved-momentum ratio by B_obs/A_obs times that angle. Its transverse emission displacement per unit angle is (B_obs/A_obs) times the integral of A/B² dt. Numerically propagate the linearized angular variation independently along optical rays and integrate the moving clock and null equations with eight-point Gauss quadrature; compare slab antiderivatives. In an empty isotropic history the signed redshift difference vanishes and the two ranges and angular distance coincide. With occupied slabs their splitting tests the scalar-expansion approximation. The interval units, lapse, momenta, shear conversion, continuous geometry and geometric-optics propagation are stipulated. There is no evolved anisotropic stress, Einstein-equation fit, opacity, sound-horizon calibration or new cosmological observation."""

STUDIES = [
    ("Moving-clock deficit through anisotropic expansion", "cosmic time", "Can a funded record predict a massive geodesic clock's lag relative to comoving proper time?"),
    ("Directional redshift difference at matched endpoints", "redshift", "Can the record predict the signed axial-minus-transverse frequency-standard redshift?"),
    ("Axial null range on the emission slice", "length", "Does the accessible exchange record determine the axial photon range through changing shear?"),
    ("Transverse null range on the emission slice", "length", "Can it also determine the independent transverse ray's range at the same cosmic endpoints?"),
    ("Apparent size distance of a transverse emission rod", "length", "Can the record resolve the axial pencil-beam angular distance when shear changes the relation to radial range?"),
]

POINTS, WEIGHTS = (tuple(float(i) for i in seq) for seq in leggauss(8))


def exponential_integral(rate, duration):
    if rate == 0.0:
        return duration
    return math.expm1(rate*duration)/rate


def readings(events, width, mode):
    axial = transverse = 1.0
    clock = cosmic = radial = lateral = angular = 0.0
    momentum = 0.8
    for _, _, _, occupied, _, swap, _, _ in events:
        dt = 0.48 + 0.11*swap
        hx, hy = 0.14 + 0.24*occupied, 0.14 - 0.12*occupied
        next_axial = axial*math.exp(hx*dt)
        next_transverse = transverse*math.exp(hy*dt)
        if mode == 0:
            clock += (math.asinh(next_axial/momentum)-math.asinh(axial/momentum))/hx
            radial += exponential_integral(-hx, dt)/axial
            lateral += exponential_integral(-hy, dt)/transverse
            angular += axial/transverse**2 * exponential_integral(hx-2.0*hy, dt)
        else:
            for point, weight in zip(POINTS, WEIGHTS):
                elapsed = dt*(point+1.0)/2.0
                step = weight*dt/2.0
                a = axial*math.exp(hx*elapsed)
                b = transverse*math.exp(hy*elapsed)
                clock += step/math.hypot(1.0, momentum/a)
                # Photon four-momentum: dt/dlambda=1/a, dx/dlambda=1/a².
                energy = 1.0/a
                radial += step*(1.0/a**2)/energy
                lateral += step/b
                # Linear transverse ray displacement per unit transverse covariant momentum.
                angular += step*(1.0/b**2)/energy
        cosmic += dt
        axial, transverse = next_axial, next_transverse
    if mode == 0:
        contrast = axial - transverse
    else:
        axial_frequency = 1.0/axial
        transverse_frequency = 1.0/transverse
        contrast = 1.0/axial_frequency - 1.0/transverse_frequency
    return clock-cosmic, contrast, radial, lateral, angular*transverse/axial
