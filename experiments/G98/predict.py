"""Closed-form staggered vacuum modes, independent of the scored curl stencil."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def write(out, name, records):
    with (out / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0], lineterminator="\n")
        writer.writeheader()
        for row in records:
            writer.writerow({k: format(float(v), ".15g") if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def modal(conf, case, n):
    size = conf["N"]
    k = 2 * np.pi * np.fft.fftfreq(size)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    lam = conf["courant"]
    omega = 2*np.arcsin(lam*np.sqrt(np.sin(kx/2)**2+np.sin(ky/2)**2))
    sign = {"plus": 1, "minus": -1, "defect": 1, "blank": 0}[case]
    seed = sign*np.exp(-1j*(conf["source_x"]*kx+conf["source_y"]*ky))
    b = seed*np.cos((n-.5)*omega)/np.cos(.5*omega)
    sum_factor = np.full_like(kx, n, dtype=float)
    np.divide(np.sin(n*omega), np.sin(omega), out=sum_factor, where=(omega!=0))
    ex = lam*(1-np.exp(-1j*ky))*seed*sum_factor
    ey = -lam*(1-np.exp(-1j*kx))*seed*sum_factor
    if case == "defect":
        g = conf["gradient_amplitude"]*np.exp(-1j*(conf["gradient_x"]*kx+conf["gradient_y"]*ky))
        ex += (np.exp(1j*kx)-1)*g
        ey += (np.exp(1j*ky)-1)*g
    return [np.fft.ifft2(z).real for z in (b,ex,ey)]


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    c = json.loads((HERE/"inputs.json").read_text())
    # The pickup bench is a supplied instrument model, not a derived material.
    calibrations = [dict(applied_flux=v, raw=.125+1.25*v) for v in (-1.,0.,1.)]
    offset=calibrations[1]["raw"]
    gain=(calibrations[2]["raw"]-calibrations[0]["raw"])/2
    write(out, "calibration.csv", [dict(**r, fit_offset=offset, fit_gain=gain) for r in calibrations])
    pred = []
    for case in ("blank","plus","minus","defect"):
        for n in range(c["steps"]+1):
            b,ex,ey=modal(c, case, n)
            for x,y in c["holdout_probes"]:
                pred.append(dict(case=case,n=n,x=x,y=y,B=b[x,y],Ex=ex[x,y],Ey=ey[x,y]))
    write(out, "forecast.csv", pred)
    edges=[]
    for label,case,n,x,y in c["samples"]:
        b,ex,ey=modal(c,case,n)
        bnext=modal(c,case,n+1)[0]
        edges.append(dict(sample=label,case=case,n=n,x=x,y=y,
                          flux=b[x,y]*c["h"]**2,E_bottom=ex[x,y],E_right=ey[x+1,y],
                          E_top=ex[x,y+1],E_left=ey[x,y],flux_next=bnext[x,y]*c["h"]**2))
    write(out,"edge_forecast.csv",edges)
    pred=[]
    p,q=c["refinement_mode"]
    continuum_k=2*np.pi*np.hypot(p,q)/c["refinement_width"]
    for size in c["refinement_N"]:
        dt=c["courant"]*c["refinement_width"]/(size*c["c"])
        om=2*np.arcsin(c["courant"]*np.hypot(np.sin(np.pi*p/size),np.sin(np.pi*q/size)))
        pred.append(dict(N=size,dt=dt,angular_frequency_per_front=om,phase_speed_ratio=om/(dt*continuum_k*c["c"])))
    write(out, "dispersion_forecast.csv", pred)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    main(p.parse_args().out)
