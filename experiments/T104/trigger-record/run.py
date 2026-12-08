"""Trace-decreasing first-hit clock instrument; all matrices use column states."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.special import roots_legendre

ROOT = Path(__file__).resolve().parent
CFG = json.loads((ROOT / "inputs.json").read_text())
A, B = CFG["gaps"]
ENERGIES = np.array([0, A, B, A+B])
STOP = CFG["stop"]
INITIAL = np.eye(STOP+1)[:, 0]


def rates(state, energy, chi):
    up = (CFG["initial_charged"] - state) / CFG["battery_cells"]
    down = 1.0 - up if state > 0 else 0.0
    if state == STOP-1:
        up *= np.exp(-chi * energy)
    return up, down


def coherence_generator(q, r, chi):
    gen = np.zeros((STOP+1, STOP+1), dtype=complex)
    for j in range(STOP):
        uq, dq = rates(j,q,chi)
        ur, dr = rates(j,r,chi)
        gen[j,j] = -(uq+ur+dq+dr)/2 - 1j*CFG["relative_rate"]*(q-r)
        gen[j+1,j] = np.sqrt(uq*ur)
        if j:
            gen[j-1,j] = np.sqrt(dq*dr)
    # The final row accumulates the hit coherence. Once hit, the recorded
    # quadratures are frozen at the event; the remaining transient blocks tick.
    return gen


def coupled(chi, D):
    rho = np.zeros((4,4),complex)
    nohit,ode_error = 0.,0.
    for i, q in enumerate(ENERGIES):
        for j,r in enumerate(ENERGIES):
            g = coherence_generator(q,r,chi)
            x = expm(g * D) @ INITIAL
            sol = solve_ivp(lambda t,v:g@v,(0,D),INITIAL.astype(complex),
                            rtol=3e-11,atol=3e-13,method="DOP853")
            assert sol.success
            ode_error = max(ode_error, np.max(abs(x-sol.y[:,-1])))
            rho[i,j] = x[-1]/4
            if i==j: nohit += float(x[:-1].real.sum())/4
    return rho, nohit, ode_error


def independent_sampler(D):
    """Use dark density only, then sample a free phase; no clock-shifted generator."""
    qdark = coherence_generator(0.,0.,0.)[:-1,:-1].real
    nodes,weights = roots_legendre(64)
    times = (1+nodes)*D/2
    last_rate = rates(STOP-1,0.,0.)[0]
    rho = np.zeros((4,4), complex)
    for t,w in zip(times, weights):
        dark_density = last_rate*(expm(t*qdark)@INITIAL[:-1])[-1]
        clock = np.exp(-1j*CFG["relative_rate"]*ENERGIES*t)/2
        rho += w*(D/2)*dark_density*np.outer(clock,clock.conj())
    return rho


def fringes(rho):
    p = np.trace(rho).real
    return (2*(rho[1,0]+rho[3,2])/p, 2*(rho[2,0]+rho[3,1])/p,
            2*rho[2,1]/(rho[1,1]+rho[2,2]).real)


def main(out):
    rows=[]
    for D in CFG["deadlines"]:
        null = independent_sampler(D)
        for chi in CFG["chi"]:
            rho,nohit,ode_error = coupled(chi,D)
            p = float(np.trace(rho).real)
            assert abs(p+nohit-1.)<1e-10 and np.linalg.eigvalsh(rho)[0]>-1e-11
            yields = 4*np.diag(rho).real
            span=float(np.ptp(yields))
            b_shift=float((rho[2,2]+rho[3,3]).real/p-.5)
            discrepancy=float(np.max(abs(rho-null)))
            assert ode_error<1e-9
            if chi==0: assert discrepancy<1e-10
            test=(D==CFG["primary_deadline"] and chi==CFG["primary_chi"])
            row=dict(deadline=D,chi=chi,hit_per_start=p,nohit_per_start=nohit,
                     passive_hit=float(np.trace(null).real),yield_span=span,
                     B_shift=b_shift,matrix_error_against_dark_sampler=discrepancy,
                     ode_residual=ode_error,primary=int(test),
                     primary_pass=int(span>.01 and abs(b_shift)>.005) if test else "")
            for label,y in zip(("00","10","01","11"),yields): row["p_"+label]=y
            for label,v,dark in zip(("A","B","exchange"),fringes(rho),fringes(null)):
                row[label+"_real"]=v.real
                row[label+"_imag"]=v.imag
                row[label+"_conditional_error"]=abs(v-dark)
            rows.append(row)
    with Path(out).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__=="__main__":
    main(sys.argv[1])
