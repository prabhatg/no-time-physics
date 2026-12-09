"""Simulate individual issued stops, two local rotations and positron emission.

This program uses apparatus settings only. It does not import the integrated
forecast, fitted standards or score tables.
"""
import csv
import json
from pathlib import Path

import numpy as np

OUTCOMES = ['before_write', 'before_read', 'before_gate', 'after_gate', 'below_energy',
            'missed_detector', 'backward', 'forward']


def positron_energy(rng, n):
    x_out = np.empty(n)
    pending = np.arange(n)
    while pending.size:
        x = rng.random(pending.size)
        accept = rng.random(pending.size) < x*x*(3-2*x)
        x_out[pending[accept]] = x[accept]
        pending = pending[~accept]
    return x_out


def positron_direction(rng, slope):
    out = np.empty(len(slope))
    pending = np.arange(len(slope))
    while pending.size:
        u = rng.uniform(-1, 1, pending.size)
        accept = 2*rng.random(pending.size) < 1 + slope[pending]*u
        out[pending[accept]] = u[accept]
        pending = pending[~accept]
    return out


def issue(cfg, case, seed):
    p = cfg['truth']
    n = cfg['issues_per_setting']
    rng = np.random.Generator(np.random.PCG64(seed))
    decay = rng.exponential(p['lifetime'], n)
    write = np.zeros(n, dtype=int)
    read = np.zeros(n, dtype=int)
    active1 = decay >= cfg['first_pulse']
    active2 = decay >= cfg['second_pulse']
    if case != 'no-pulse':
        write[active1] = rng.choice([-1, 1], size=active1.sum())
        if case == 'fresh':
            read[active2] = rng.choice([-1, 1], size=active2.sum())
        else:
            sign = rng.choice([-1, 1], size=active2.sum(), p=[1-p['fidelity'],p['fidelity']])
            read[active2] = write[active2] * sign * (-1 if case == 'inverted' else 1)
    outcome = np.zeros(n, dtype=int)
    outcome[active1] = 1
    outcome[active2] = 2
    gate = (decay >= cfg['gate_open']) & (decay < cfg['gate_close'])
    outcome[decay >= cfg['gate_close']] = 3
    rows = np.flatnonzero(gate)
    x = positron_energy(rng, len(rows))
    ok = x >= cfg['energy_cut']
    outcome[rows] = 4
    passed = rows[ok]
    energy = x[ok]
    # Independently sample a pure ±z spin from the calibrated beam mixture.
    initial_z = rng.choice([-1, 1], size=len(passed),
                           p=[(1-p['polarization'])/2, (1+p['polarization'])/2])
    x_after = initial_z*np.sin(write[passed]*p['angle1'])
    z_after = initial_z*np.cos(write[passed]*p['angle1'])
    theta = -read[passed]*p['angle2']
    z_final = -x_after*np.sin(theta) + z_after*np.cos(theta)
    # Sample parity-violating decay angle with its energy dependence.
    u = positron_direction(rng, z_final*(2*energy-1)/(3-2*energy))
    seen = rng.random(len(passed)) < p['efficiency']
    reverse = rng.random(len(passed)) < p['hemisphere_error']
    reported_forward = (u >= 0) ^ reverse
    outcome[passed] = 5
    outcome[passed[seen]] = 6 + reported_forward[seen].astype(int)
    numbers = np.bincount(((write+1)*3+read+1)*len(OUTCOMES)+outcome,
                          minlength=9*len(OUTCOMES)).reshape(3,3,-1)
    assert numbers.sum() == n
    return numbers


def main():
    cfg = json.loads(Path('settings.json').read_text())
    with open('raw-counts.csv','w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['case','written_sign','replayed_sign','outcome','issued_count'])
        for case,seed in zip(cfg['settings'],cfg['seeds'],strict=True):
            counts = issue(cfg,case,seed)
            for b in (-1,0,1):
                for s in (-1,0,1):
                    for k, name in enumerate(OUTCOMES):
                        w.writerow([case,b,s,name,int(counts[b+1,s+1,k])])


if __name__ == '__main__':
    main()
