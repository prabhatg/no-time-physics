"""PROBE-0035 · apparatus: exact evolution of a spin-s clock (2s+1 levels) under H = g B n(t).S with |n| = 1.
Sequence (Agent A's review, point 1): prepare (|+s> + |-s>)/sqrt2 along n(0); loop C in time T; pi rotation about an axis
perpendicular to n(0) (level swap); loop C reversed in time T; pi rotation again.  Read: phasor z = 2 a conj(b) with
a = <+s|psi>, b = <-s|psi>; survival |a|^2 + |b|^2; energy expectation at each leg boundary (drive work per leg).
The same sequence on the static path (n fixed at n(0)) gives the reference phasor that calibrates pulse phase.
world='true' is the physics; world='lab-mimic' replaces the reading's geometric part by a lab-axis projection phase
(Agent A's falsifiable mimic), simulated as a separate readout channel, for the rehearsal only."""
import math, numpy as np, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); from common import geometry as G

def spin_ops(s):
    m = np.arange(s, -s - 1, -1); d = len(m); Sp = np.zeros((d, d), complex)
    for i in range(1, d): Sp[i - 1, i] = math.sqrt(s * (s + 1) - m[i] * (m[i] + 1))
    return [(Sp + Sp.conj().T) / 2, (Sp - Sp.conj().T) / 2j, np.diag(m).astype(complex)]

def H(S, n, gB): return gB * (n[0] * S[0] + n[1] * S[1] + n[2] * S[2])

def step(S, n, gB, dt):
    e, v = np.linalg.eigh(H(S, n, gB)); return (v * np.exp(-1j * e * dt)) @ v.conj().T

def leg(S, p, gB, T, steps, psi):
    dt = T / steps
    for k in range(steps): psi = step(S, p((k + 0.5) / steps), gB, dt) @ psi
    return psi

def energy(S, n, gB, psi): return float(np.real(np.vdot(psi, H(S, n, gB) @ psi)))

def sequence(s, gB, p, T, steps):
    S = spin_ops(s); n0 = p(0.0); e, v = np.linalg.eigh(H(S, n0, 1.0)); top, bot = v[:, -1], v[:, 0]
    perp = np.cross(n0, [0.3, 0.5, 0.8]); perp = perp / np.linalg.norm(perp); R = step(S, perp, math.pi, 1.0)
    psi = (top + bot) / math.sqrt(2); E = [energy(S, n0, gB, psi)]
    psi = leg(S, p, gB, T, steps, psi); E.append(energy(S, p(1.0), gB, psi))
    psi = R @ psi; E.append(energy(S, p(1.0), gB, psi))
    psi = leg(S, lambda u: p(1 - u), gB, T, steps, psi); E.append(energy(S, n0, gB, psi))
    psi = R @ psi; E.append(energy(S, n0, gB, psi))
    a, b = np.vdot(top, psi), np.vdot(bot, psi)
    return 2 * a * np.conj(b), float(abs(a) ** 2 + abs(b) ** 2), E

def run(spec, world="true"):
    """spec: clock {s, g}, field B, loop, T, steps.  Returns the reading for traversal times T and 2T (convergence)."""
    s, gB = spec["clock"]["s"], spec["clock"]["g"] * spec["B"]; p = G.path(spec["loop"]); out = {}
    ref = sequence(s, gB, G.path({"kind": "static", "tilt": spec["loop"].get("tilt", 0.0)}), spec["T"], 50)[0]
    for tag, T, st in (("T", spec["T"], spec["steps"]), ("2T", 2 * spec["T"], 2 * spec["steps"])):
        z, surv, E = sequence(s, gB, p, T, st); z = z / ref * abs(ref)
        if world == "lab-mimic":   # replace the geometric part by a lab-referenced controller phase (rehearsal only)
            dm = 2 * s; z = z * np.exp(-1j * 2 * dm * (G.lab_projection_feature(p) - G.solid_angle_intrinsic(p)))
        out[tag] = dict(phase=float(np.angle(z)), contrast=float(abs(z)), survival=surv, energy_at_leg_boundaries=E,
                        work_per_leg=[E[i + 1] - E[i] for i in range(4)], net_work=E[-1] - E[0])
    return out
