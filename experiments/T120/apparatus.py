"""Independent evaluator. Static Poisson solve and raw synthetic instrument records."""
import math
import numpy as np
from scipy.linalg import solve_banded, eigh_tridiagonal
from scipy.integrate import solve_ivp
from common import PAR, EXP, WORLDS, channels, write_csv
import json

TRUTH = json.load(open("device.json"))["source_coupling"]


def sourced_field(sheets, cells):
    dx = 1/cells
    nodes = np.linspace(0,1,cells+1)
    rhs = np.zeros(cells-1)
    for pos, strength in sheets:
        idx = round(pos*cells)
        assert abs(idx/cells-pos)<1e-13
        rhs[idx-1] += 4*strength*dx
    bands = np.tile([[-1.0],[2.0],[-1.0]], (1,cells-1))
    return nodes, TRUTH*np.r_[0.,solve_banded((1,1),bands,rhs),0.]


def measure(world, sheets, cells, channel):
    nodes, h = sourced_field(sheets, cells)
    dx = 1/cells
    # Node values and cell midpoint interpolation of the solved field.
    lapse = np.exp(-h)
    spatial = np.exp(h) if world == "metric" else np.ones_like(h)
    hm = (h[1:]+h[:-1])/2
    nm = np.exp(-hm)
    bm = np.exp(hm) if world == "metric" else np.ones_like(hm)
    records = []

    if EXP.startswith("T"):
        # Finite-volume stiffness from midpoint face flux, node-lumped inertia.
        massive = EXP == "T121"
        speed = 1.0 if massive else PAR["wave_speed"]
        mass = PAR["scalar_mass"] if massive else 0.0
        flux = speed**2*nm/bm/dx**2
        inertia = (spatial/lapse)[1:-1]
        diagonal = (flux[1:]+flux[:-1] + mass**2*(lapse*spatial)[1:-1])/inertia
        neighbor = -flux[1:-1]/np.sqrt(inertia[1:]*inertia[:-1])
        om = np.sqrt(eigh_tridiagonal(diagonal,neighbor,select="i",select_range=(0,1),
                                      eigvals_only=True, lapack_driver="stebz"))
        for j,value in enumerate(om):
            records.append(("angular_frequency", float(j+1), float(value)))
        return float(om[1]-om[0] if massive else om[0]), records

    if EXP == "G183":
        medium = np.exp(hm) if world == "photon_medium" else np.ones_like(hm)
        dt = dx*bm*medium/nm
        cumulative = np.r_[0,np.cumsum(dt)]
        for i in range(0,cells+1,cells//16):
            records.append(("outbound_crossing",nodes[i],cumulative[i]))
            records.append(("inbound_crossing",nodes[i],2*cumulative[-1]-cumulative[i]))
        return float(2*cumulative[-1]), records

    def interpolate(x):
        return float(np.interp(x, nodes, h))

    if EXP == "G184":
        # Walk a stress-free calibrated material segment against the corridor.
        # s is stick arclength; record every complete placement and the last
        # fractional-placement tick at the far wall.
        pitch = PAR["rod_pitch"]
        vernier = PAR["rod_subdivisions"]
        def wall(s,y):
            return y[0]-1
        wall.terminal = True
        wall.direction = 1
        def advance(s,y):
            b = math.exp(interpolate(y[0])) if world == "metric" else 1.
            return [1/b]
        sol = solve_ivp(advance,(0,2),[0.],rtol=2e-11,atol=1e-12,
                        events=wall,dense_output=True,max_step=0.015)
        s = sol.t_events[0][0]
        ticks = round(s/pitch*vernier)
        for j in range(ticks//vernier+1):
            records.append(("full_stick_at_x",float(j),float(sol.sol(j*pitch)[0])))
        records.append(("vernier_ticks_at_wall",1.,float(ticks)))
        return float(ticks*pitch/vernier), records

    # Hamiltonian H=N sqrt(1+p^2/B^2), for unit rest mass. Integrate the
    # canonical momentum and boundary time from local forces in spatial order.
    e = float(channel[1:])
    state = [math.sqrt(e*e-1),0.]
    def hamilton(x, y, dh):
        p = y[0]
        hh = interpolate(x)
        n = math.exp(-hh)
        b = math.exp(hh) if world == "metric" else 1.
        w = math.sqrt(1+(p/b)**2)
        speed = n*p/(b*b*w)
        force = dh*n*w + (dh*n*(p/b)**2/w if world == "metric" else 0.)
        return [force/speed,1/speed]
    edges = sorted([0.,1.]+[a for a,_ in sheets])
    for a,b in zip(edges,edges[1:]):
        dh = (interpolate(b)-interpolate(a))/(b-a)
        sol = solve_ivp(lambda x,y: hamilton(x,y,dh),(a,b),state,rtol=1e-11,
                        atol=2e-13,method="DOP853",dense_output=True,max_step=0.04)
        if not sol.success:
            raise ArithmeticError(sol.message)
        for x in np.linspace(a,b,5):
            p,t = sol.sol(x)
            hh = interpolate(x)
            bs = math.exp(hh) if world=="metric" else 1.
            records.extend([("canonical_momentum",x,p),("crossing_readout",x,t),
                            ("H_minus_launch_energy",x,math.exp(-hh)*math.sqrt(1+(p/bs)**2)-e)])
        state = sol.y[:,-1]
    return float(state[1]),records


def run():
    data, raw = [], []
    for cells in PAR["source_grids"]:
        for world in WORLDS:
            for channel in channels():
                baseline, _ = measure(world,[],cells,channel)
                for name,sheets in PAR["cases"].items():
                    reading, events = measure(world,sheets,cells,channel)
                    data.append(dict(case=name,world=world,channel=channel,cells=cells,
                                     reading=reading,flat_reading=baseline,ratio=reading/baseline))
                    for event,index,val in events:
                        raw.append(dict(case=name,world=world,channel=channel,cells=cells,
                                        record=event,coordinate_or_index=float(index),value=float(val)))
    write_csv("instrument.csv",list(data[0]),data)
    write_csv("raw.csv",list(raw[0]),raw)


if __name__ == "__main__":
    run()
