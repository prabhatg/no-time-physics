"""Compare two marked dwell mixtures with two independently calibrated standards."""
import cmath
from readout import CFG, dwell, plot, require, save
import numpy as np


def quadrature(ticks, increment):
    state = np.array([1.,1.], dtype=complex) / np.sqrt(2.)
    step = np.diag([1., cmath.exp(1j*increment)])
    for _ in range(ticks):
        state = step @ state
    xplus = abs(np.vdot(np.array([1.,1.])/np.sqrt(2.), state))**2
    yplus = abs(np.vdot(np.array([1.,1j])/np.sqrt(2.), state))**2
    return complex(2*xplus-1, 2*yplus-1)


def run():
    rows, records = [], {}
    for center in CFG["centers"]:
        for fixture in ("P","Q","point"):
            law = dwell(center,fixture)
            for material in ("A","B"):
                omega = CFG["phase_"+material]
                obs = sum(p*quadrature(k,omega) for k,p in law)
                pred = sum(p*cmath.exp(1j*k*omega) for k,p in law)
                records[center,material,fixture] = obs
                rows.append(dict(center=center,law=fixture,material=material,
                    mean_ticks=sum(k*p for k,p in law),return_yield=CFG["p_return"],
                    x=obs.real,y=obs.imag,visibility=abs(obs),
                    x_bright_mass_per_launch=CFG["p_return"]*(1+obs.real)/2,
                    predicted_x=pred.real,predicted_y=pred.imag,
                    analytical_residual=abs(obs-pred),
                    mean_only_visibility=1.))
    save(rows)
    diffs = {s: [abs(records[k,s,"P"]-records[k,s,"Q"]) for k in CFG["centers"]]
             for s in ("A","B")}
    angles = np.linspace(-np.pi, np.pi, 121)
    fringe = {}
    for material in ("A","B"):
        for fixture in ("P","Q"):
            z = records[20,material,fixture]
            fringe[f"{material}, {fixture}"] = [(1+(z*cmath.exp(-1j*angle)).real)/2 for angle in angles]
    plot(angles,fringe,"Analyzer phase (radians)","Bright probability per return",
         "Matched material A fringes conceal opposite material B shifts")
    require(max(r["analytical_residual"] for r in rows)<1e-12,"gate vs characteristic function")
    require(max(diffs["A"])<1e-12 and diffs["B"][1]>.25,"matched A and separated B")
    require(all(abs(r["visibility"]-1)<1e-12 for r in rows if r["law"]=="point"),"zero spread")


if __name__ == "__main__":
    run()
