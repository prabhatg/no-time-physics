#!/usr/bin/env python3
"""PROBE-0035 · prototype (not frozen, not scored): exact evolution of a spin-s clock in a field of fixed magnitude whose
direction traces a closed loop, with an echo that removes the dynamical phase.
Echo: run the loop forward, apply a pi rotation about x (m -> -m), run the loop reversed, apply the pi rotation again.
The dynamical phase of the top state cancels; the geometric phase adds: total relative phase between |+s> and |-s>
expected from charge x holonomy: 2 * (2 s) * Omega ... computed below and compared with the exact evolution."""
import numpy as np, json, sys

def spin_ops(s):
    m = np.arange(s, -s - 1, -1); d = len(m)
    Sz = np.diag(m).astype(complex); Sp = np.zeros((d, d), complex)
    for i in range(1, d): Sp[i - 1, i] = np.sqrt(s * (s + 1) - m[i] * (m[i] + 1))
    return (Sp + Sp.T.conj()) / 2, (Sp - Sp.T.conj()) / 2j, Sz

def U_step(S, n, w, dt):
    H = w * (n[0] * S[0] + n[1] * S[1] + n[2] * S[2]); e, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * e * dt)) @ v.conj().T

def run_path(S, path, w, T, steps):
    U = np.eye(S[0].shape[0], dtype=complex); dt = T / steps
    for k in range(steps):
        U = U_step(S, path((k + 0.5) / steps), w, dt) @ U
    return U

def circle(theta, winding=1):
    return lambda u: np.array([np.sin(theta) * np.cos(2 * np.pi * winding * u), np.sin(theta) * np.sin(2 * np.pi * winding * u), np.cos(theta)])

def solid_angle(path, n=20000):
    # solid angle enclosed (signed, about +z) for a loop on the unit sphere, from the area formula on the sphere
    u = np.linspace(0, 1, n + 1); p = np.array([path(x) for x in u]); phi = np.unwrap(np.arctan2(p[:, 1], p[:, 0]))
    return float(np.sum((1 - p[:-1, 2]) * np.diff(phi)))

def echo_phase(s, path, w, T, steps):
    S = spin_ops(s); d = 2 * int(round(2 * s)) // 2 + 1; d = S[0].shape[0]
    # start along the loop's starting direction: rotate so that |+s> along n(0); use n(0) = loop start
    n0 = path(0.0); Rx = np.linalg.matrix_power(np.eye(d), 1)
    # eigenbasis of n0.S
    e, v = np.linalg.eigh(n0[0] * S[0] + n0[1] * S[1] + n0[2] * S[2]); top, bot = v[:, -1], v[:, 0]
    flip = run_path(S, lambda u: n0, 0.0, 1.0, 1)  # identity placeholder
    # pi rotation about an axis perpendicular to n0 swaps top and bottom (up to phase); use exact rotation
    perp = np.cross(n0, [0.3, 0.5, 0.8]); perp /= np.linalg.norm(perp)
    R = U_step(S, perp, np.pi, 1.0)
    fwd = run_path(S, path, w, T, steps); rev = run_path(S, lambda u: path(1 - u), w, T, steps)
    U = R @ rev @ R @ fwd
    psi0 = (top + bot) / np.sqrt(2); psi = U @ psi0
    a, b = np.vdot(top, psi), np.vdot(bot, psi)
    # relative phase of the two components, referenced to the same sequence with a degenerate (zero solid angle) loop
    return np.angle(a * np.conj(b)), abs(a) ** 2 + abs(b) ** 2

if __name__ == "__main__":
    out = []
    for s in (0.5, 1.0, 1.5):
        for theta in (0.4, 0.9, 1.4):
            p = circle(theta); Om = solid_angle(p)
            ph, keep = echo_phase(s, p, w=200.0, T=1.0, steps=4000)
            ref, _ = echo_phase(s, circle(1e-9), w=200.0, T=1.0, steps=400)
            out.append(dict(s=s, theta=theta, Omega=Om, phase=float(np.angle(np.exp(1j * (ph - ref)))), kept=float(keep),
                            predicted_C=float(np.angle(np.exp(1j * (2 * 2 * s * Om))))))
    for o in out: print(o)
