"""Ballistic ray crossings and local partial exchange on a periodic line."""
import csv
import itertools
import math
import random
from fractions import Fraction as F
from pathlib import Path

import numpy as np


def census():
    """The caller sees only binary reflection/transmission counts from the short apparatus."""
    rows = []
    with Path("short-contact.csv").open() as handle:
        for row in csv.DictReader(handle):
            rows.append((int(row["launches"]), int(row["reflections"])))
    return sum(r for n,r in rows) / sum(n for n,r in rows)


def geometry(layout, end, gates=False):
    """Build exact crossing times from ballistic rays in supplied lab coordinates."""
    L = F(layout["length"])
    x = list(map(F, layout["positions"]))
    v = list(map(F, layout["velocities"]))
    events = []
    for i, a in enumerate(x):
        partners = range(i + 1, len(x))
        for j in partners:
            if v[i] == v[j]:
                continue
            lo, hi = sorted(((a-x[j])/L, (a-x[j]+(v[i]-v[j])*end)/L))
            for k in range(math.ceil(lo), math.floor(hi)+1):
                t = (k*L - a + x[j]) / (v[i]-v[j])
                if 0 < t <= end:
                    events.append((t, "collision", i, j))
        if gates:
            lo, hi = sorted((a/L, (a + v[i]*end)/L))
            for k in range(math.ceil(lo), math.floor(hi)+1):
                t = (k * L - a) / v[i]
                if 0 < t <= end:
                    events.append((t, "gate", i, i))
    # A detector at a multi-particle contact would need a new ordering rule.
    for t, same in itertools.groupby(sorted(events), lambda e:e[0]):
        used = set()
        for _, _, i, j in same:
            if used.intersection({i,j}):
                raise ValueError(f"Co-located simultaneous events at {t}")
            used.update((i,j))
    events.append((F(end), "end", -1, -1))
    priority = {"collision":0,"gate":1,"end":2}
    events.sort(key=lambda e:(e[0],priority[e[1]],e[2]))
    return np.array(list(map(float,v))), events


FREQ = np.array([0., .31, .67, 1.34, .36, 1.03])


def clock_fields(m):
    return [m[1], .65*m[2]+.35*m[3], .65*m[4]+.35*m[5]]


def forward(v, events, p, proper=True):
    """Number and phase-weighted mass on each ray. An absorbing local gate records all moments."""
    mass = np.zeros((len(v),len(FREQ)),complex)
    mass[0] = 1
    rates = np.sqrt(1-v*v) if proper else np.ones(len(v))
    previous = 0
    outputs = {}
    for t, kind, i, j in events:
        mass *= np.exp(1j*float(t-previous)*rates[:,None]*FREQ)
        previous = t
        if kind == "collision":
            left, right = mass[i].copy(), mass[j].copy()
            mass[i] = (1-p)*left+p*right
            mass[j] = (1-p)*right+p*left
        elif kind == "gate":
            outputs[f"{t}@{i}"] = mass[i].copy()
            mass[i] = 0
        else:
            outputs["end"] = mass.sum(axis=0)
    return outputs


def backward(v, events, p, key):
    """Compute a chosen readout by propagating its terminal observable backwards."""
    value = np.zeros((len(v),len(FREQ)),complex)
    rates = np.sqrt(1-v*v)
    for n in range(len(events)-1,-1,-1):
        t, kind, i,j = events[n]
        if kind == "end":
            if key == "end":
                value[:] = 1
        elif kind == "gate":
            value[i] = float(key == f"{t}@{i}")
        else:
            # Build the transition operator independently, then act on future readout values.
            K = np.eye(len(v))
            K[i,i] = K[j,j] = 1-p
            K[i,j] = K[j,i] = p
            value = K @ value
        dt = float(t - (events[n-1][0] if n else 0))
        value *= np.exp(1j*rates[:,None]*FREQ*dt)
    return value[0]


def finite_trajectories(v, events, probs, seed, size):
    """Independent pathwise check. Each launched tag has one permanent contact type."""
    rng = np.random.Generator(np.random.PCG64(seed))
    probs = np.array(probs)
    p = probs[rng.integers(len(probs), size=size)]
    ray = np.zeros(size,int)
    tau = np.zeros(size)
    alive = np.ones(size,bool)
    prior = 0
    out = {}
    for t,kind,i,j in events:
        tau[alive] += float(t-prior)*np.sqrt(1-v[ray[alive]]**2)
        prior = t
        if kind == "collision":
            exchange = alive & ((ray==i)|(ray==j)) & (rng.random(size)<p)
            ray[exchange] = i+j-ray[exchange]
        else:
            subset = alive & (ray==i) if kind=="gate" else alive.copy()
            val = np.exp(1j*tau[subset,None]*FREQ)
            key = f"{t}@{i}" if kind=="gate" else "end"
            out[key] = val.sum(axis=0)/size
            alive[subset] = False
    return out


def one_label(v, events, p):
    mass = np.eye(len(v))[0]
    for _,kind,i,j in events:
        if kind == "collision":
            a,b=mass[i],mass[j]
            mass[i],mass[j]=(1-p)*a+p*b,p*a+(1-p)*b
    return mass


def mask_law(v, events, p, hot):
    """Many-body joint law for distinguishable internal heat labels."""
    initial = sum(1<<i for i in hot)
    distribution = {initial: 1.}
    checkpoints = []
    for t,kind,i,j in events:
        if kind == "collision":
            following = {}
            for bits,weight in distribution.items():
                new = bits ^ ((1<<i)|(1<<j)) if ((bits>>i)^(bits>>j))&1 else bits
                following[bits] = following.get(bits,0)+(1-p)*weight
                following[new] = following.get(new,0)+p*weight
            distribution = following
        checkpoints.append((t,kind,distribution.copy()))
    return distribution, checkpoints


def write_csv(path, keys, rows):
    with open(path,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(keys)
        for row in rows:
            w.writerow([format(x,".13g") if isinstance(x,(float,np.floating)) else x for x in row])
