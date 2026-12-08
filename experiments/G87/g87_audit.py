"""Independent receiver, resource and stationary-field audit for G87."""
import csv
from pathlib import Path

import numpy as np

from g86_model import LATCH, PITCH, PTS

GATE = 91
READY_X = 9.15
CAPTURE_X = 10.15
SUPPORT = 100.0
GRAVITY = 0.001


def write_rows(path, rows):
    with open(path, 'w', newline='') as stream:
        out = csv.DictWriter(stream, fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)


def energy_density(a, potential, kappa, ack_enabled, commit_enabled):
    """Assign real expectation values to sites, with half of a bond at either end."""
    n, channels, slots, ack_states = a.shape
    assert channels == PTS and ack_states == 3 and slots >= 3
    sites = np.arange(-360, n - 360)
    gate = int(np.flatnonzero(sites == GATE)[0])
    probability = np.abs(a)**2
    norm = probability.sum(axis=(1, 2, 3))
    ack_p = probability.sum(axis=(0, 1, 2))
    token_p = probability.sum(axis=(0, 1, 3))

    # The register swap on a spatial hop acts on the last axis. The rest of
    # the spatial hopping remains diagonal in all internal labels.
    half_hop = -np.einsum('xita,xita->x', a[:-1].conj(), a[1:]).real
    if ack_enabled:
        right_permuted = np.take(a[gate + 1], [1, 0, 2], axis=-1)
        half_hop[gate] = -np.vdot(a[gate], right_permuted).real
    gate_exchange = 2 * half_hop[gate]
    carrier = 3 * norm
    carrier[:-1] += half_hop
    carrier[1:] += half_hop
    carrier += np.einsum('xita,xij,xjta->x', a.conj(), potential, a).real

    contact = (sites >= 48) & (sites <= 56)
    if commit_enabled:
        local = np.einsum('xia,xia->x', a[contact, 2:, 0].conj(), a[contact, 2:, 1])
        carrier[contact] += 2 * LATCH * local.real
    # G86 moving token and its internal exchange; the q=0<->1 hop above
    # requires contact with the carrier, the remaining token hops do not.
    token = .20 * token_p[1:]
    half_token_hop = .32 * np.einsum('xita,xita->t', a[:, :, 1:-1].conj(), a[:, :, 2:]).real
    token[:-1] += half_token_hop
    token[1:] += half_token_hop

    half_ack_hop = kappa * np.vdot(a[..., 1], a[..., 2]).real
    ack_source = .15 * ack_p[0]
    ack_stored = .05 * (ack_p[1] + ack_p[2])
    ack_hop_local = .10 * ack_p[1]
    ack_hop_remote = .10 * ack_p[2]
    where = np.r_[PITCH * sites, 5.2, 5.2 + 4 * np.arange(1, slots) / (slots-1), READY_X, CAPTURE_X]
    energy = np.r_[carrier, .30 * token_p[0] + .10 * token_p[1:].sum(), token,
                   ack_source + ack_stored + ack_hop_local + half_ack_hop,
                   ack_hop_remote + half_ack_hop]
    account = dict(p_ready=ack_p[0], p_emitted=ack_p[1], p_captured=ack_p[2],
                   ack_source=ack_source, ack_record=ack_stored, ack_local_token=ack_hop_local,
                   ack_captured_token=ack_hop_remote, receiver_exchange=2*half_ack_hop,
                   gate_bond=gate_exchange)
    return where, energy, account


def stationary_tide(x, energy, head):
    """Paired axial sources at transverse y=2, signed ∂²U/∂y²."""
    x = np.asarray(x, dtype=np.longdouble)
    energy = np.asarray(energy, dtype=np.longdouble)
    y = np.longdouble(head - 2)
    radial_squared = y*y + x*x
    exact = 2*GRAVITY * np.dot(energy, (2*y*y - x*x) / radial_squared**2.5)

    def potential(shift):
        return 2*GRAVITY * np.dot(energy, 1/np.sqrt(x*x + (y+shift)**2))

    def curvature(h):
        return (potential(h) + potential(-h) - 2*potential(0)) / h**2

    h = np.longdouble('.02')
    finite_diff = (4*curvature(h)-curvature(2*h))/3
    assert abs(exact - finite_diff) < 2e-11
    return float(exact), float(finite_diff)


def audit_state(u, du, initial, potential, kappa, ack_enabled=True, commit_enabled=True):
    n = len(potential)
    props = (potential, kappa, ack_enabled, commit_enabled)
    u, du, initial = (np.asarray(v).reshape(n, PTS, -1, 3) for v in (u, du, initial))
    x, energy, account = energy_density(u, *props)
    _, initial_energy, _ = energy_density(initial, *props)
    # Every contribution is quadratic; this polarization is an exact first
    # derivative, not a time step of length one.
    _, plus, _ = energy_density(u+du, *props)
    _, minus, _ = energy_density(u-du, *props)
    dip = np.dot(x, energy - initial_energy)
    support_p = -.5 * np.dot(x, plus - minus)
    displacement = -dip/SUPPORT
    kinetic = support_p**2 / (2*SUPPORT)
    # Bare mass is constant across the reachable internal states. du=-iHu.
    hamiltonian_energy = np.vdot(u, 1j*du).real
    closure = energy.sum() - (3.45 + hamiltonian_energy)
    assert abs(np.vdot(u,u)-1) < 1e-9
    assert abs(closure) < 1e-8 and abs(energy.sum()-initial_energy.sum()) < 1e-8
    assert abs(dip + SUPPORT * displacement) < 1e-10
    assert abs(sum(account[k] for k in ('ack_source','ack_record','ack_local_token','ack_captured_token'))-.15)<1e-10
    record = dict(**account, nonsupport_energy=energy.sum(), assigned_minus_quantum=closure,
                  nonsupport_dipole_change=dip, support_displacement=displacement,
                  support_momentum=support_p, support_kinetic=kinetic, support_rest=SUPPORT-kinetic,
                  residual_dipole=dip+SUPPORT*displacement)
    # Finite spare initially occupied by a fresh ready quantum; the old
    # reduced state and all correlations are transferred rather than erased.
    record.update(reset_fresh_bare_inventory=.15, reset_active_final_ready=1.,
                  reset_relocated_token_moment=.10*(CAPTURE_X-READY_X)*account['p_captured'],
                  reset_spare_loaded=account['p_emitted']+account['p_captured'],
                  reset_command_work=-account['receiver_exchange'] - (account['gate_bond'] if ack_enabled else 0.))
    x_full = np.r_[x, displacement]
    mass_full = np.r_[energy, SUPPORT]
    heads = [dict(head=head, tide=vals[0], finite_difference=vals[1]) for head in (-24, 24)
             for vals in [stationary_tide(x_full, mass_full, head)]]
    return record, heads


def write_audit(cases, destination='.'):
    """Cases are name, u, du, initial, potential, kappa and gate options."""
    records, heads = [], []
    for case in cases:
        options = dict(case)
        name = options.pop('name')
        rec, points = audit_state(**options)
        records.append(dict(name=name, **rec))
        heads.extend(dict(name=name, **point) for point in points)
    # Reference is explicitly the disabled case, independent of row order.
    ref_name = next(c['name'] for c in cases if not c.get('ack_enabled',True))
    reference = {h['head']:h for h in heads if h['name']==ref_name}
    for h in heads:
        ref = reference[h['head']]
        h['shift_vs_disabled'] = h['tide'] - ref['tide']
        h['fd_shift_vs_disabled'] = h['finite_difference'] - ref['finite_difference']
    write_rows(Path(destination)/'ack_ledger.csv', records)
    write_rows(Path(destination)/'ack_heads.csv', heads)
    return records, heads
