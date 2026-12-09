"""Relativistic exchange at a finite stationary recoil target on each encounter."""
import math

TITLE = "Reunion clocks and a light signal after finite-target recoil"
MODEL = """In the guide rest frame the excited carrier starts at site 1 with outward momentum 1.1. Each event uses the shared occupation exchange. In mass units the incoming carrier and target masses are 1+0.75c and 2+0.75n. The post-contact masses follow the outgoing occupations, so their sum is conserved. A stationary target takes a finite signed momentum in a local collinear two-body collision. Select the outgoing carrier forward in the center-of-momentum frame. At a turn an ideal guide then reflects only the carrier at unchanged energy, taking its reversal impulse. A conveyor collects the recoiling target and supplies a stationary target with the retained local occupation for the next visit. This externally operated guide preserves occupancy memory and removes target recoil energy. The scattering probabilities, guide routing, target replacement, flat Minkowski metric, c=1, initial momentum and unit rod spacing are supplied. Motion energy and the shared reader's token budget are separate ledgers.

A co-moving standard integrates dτ=m/|p| on each unit leg. A second material standard advances 0.7(1+0.18k) radians per proper unit when the outgoing carrier occupancy is k. The empty-occupation calibration fixes its rate at 0.7. The transfer residual is the unwrapped phase difference from 0.7τ. The home standard integrates lab duration E/|p|. A beacon at the first arrival at the furthest visited mark sends light straight to home at speed one (launch counts as a visit). Measure reunion lab time minus that photon's home arrival time. The calorimeter collects kinetic energy of every departing target in the guide rest frame. Without an exchange the forward solution leaves the target at rest. For a passive clock on equal empty legs the rate residual vanishes. The forecast boosts an on-shell two-body final state back to the lab. A separate evaluator composes center-of-mass and relative rapidities and uses the invariant leg interval. Both enforce the target's energy and momentum ledger. These auxiliary probes use prescribed masses, metric, clock rates and guide, and do not generate the route or derive Lorentz symmetry."""
STUDIES = [
    ("Proper duration with finite recoil targets", "proper time", "Do the paid records fix the sum of moving-clock intervals once momentum persists between encounters?"),
    ("Home minus moving clock duration", "time", "Can the recorded local history predict the reunion deficit within 0.01 time units?"),
    ("Occupied-carrier phase excess", "radians", "Does the empty-occupation clock rate transfer unchanged to held mixtures of occupied and empty legs?"),
    ("Collected target recoil energy", "energy", "Can the reader recover the energy carried off by the finite targets?"),
    ("Lead time of light from the furthest mark", "time", "Can the recorder predict how much earlier the first furthest-mark signal reaches home than the carrier?"),
]


def scatter(momentum, incoming, target, outgoing, final_target, mode):
    energy = math.hypot(incoming, momentum)
    total = energy + target
    invariant = incoming**2 + target**2 + 2 * energy * target
    center_energy = math.sqrt(invariant)
    if mode:
        frame = math.atanh(momentum / total)
        relative = math.acosh(max(1.0, (invariant + outgoing**2 - final_target**2)
                                  / (2 * center_energy * outgoing)))
        after = outgoing * math.sinh(frame + relative)
    else:
        rel_momentum = math.sqrt(max(0.0, (invariant - (outgoing + final_target)**2)
                                    * (invariant - (outgoing - final_target)**2))) / (2 * center_energy)
        after = (total * rel_momentum + momentum * math.hypot(outgoing, rel_momentum)) / center_energy
    target_p = momentum - after
    recoil = target_p**2 / (math.hypot(final_target, target_p) + final_target)
    assert abs(math.hypot(outgoing, after) + final_target + recoil - total) < 1e-10
    return after, recoil


def readings(events, width, mode):
    momentum = 1.1
    lab = proper = phase_excess = collected = 0.0
    furthest = 1
    signal_arrival = 1.0
    for _, arrival, carrier, cell, after, _, _, _ in events:
        m = 1.0 + 0.75 * after
        target_final = 2.0 + 0.75 * (carrier + cell - after)
        momentum, recoil = scatter(momentum, 1.0 + 0.75 * carrier, 2.0 + 0.75 * cell,
                                   m, target_final, mode)
        collected += recoil
        dt = math.hypot(momentum, m) / momentum
        tau = math.sqrt((dt - 1) * (dt + 1)) if mode else m / momentum
        proper += tau
        lab += dt
        phase_excess += 0.7 * 0.18 * after * tau
        if arrival > furthest:
            furthest = arrival
            signal_arrival = lab + arrival
    return proper, lab - proper, phase_excess, collected, lab - signal_arrival
