"""Measure exclusion transport from microscopic, mass-conserving bond events."""
import argparse
import csv
import heapq
import itertools
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
P = json.loads((ROOT / "inputs.json").read_text())
R = P["replicas"]


def propose(states, rng, steps):
    rows = np.arange(len(states))
    proposals = np.zeros(len(states), dtype=int)
    active = np.zeros_like(proposals)
    for _ in range(steps):
        left = rng.integers(states.shape[1], size=len(states))
        right = (left + 1) % states.shape[1]
        a, b = states[rows,left], states[rows,right]
        seen = left == 0
        proposals += seen
        active += seen & (a != b)
        states[rows,left], states[rows,right] = b, a
    return proposals, active


def mode(n, h, k):
    sites = np.arange(n)
    basis = np.cos(2*np.pi*h*(sites-(k-1)/2)/n)
    return basis / basis[:k].sum()


def stats(values):
    return float(np.mean(values)), float(np.std(values,ddof=1) / np.sqrt(len(values)))


def spectral(n, h, m):
    multiplier = 1 - 4*np.sin(np.pi*h/n)**2 / n
    return multiplier**m, np.exp(-4*np.pi**2*h**2 * m/n**3)


def stochastic_modes(raw):
    modes = []
    rng = np.random.Generator(np.random.PCG64(P["generator_seed"]))
    for n in P["lengths"]:
        k = int(n * P["initial_fill_fraction"])
        m = round(P["scaled_exposure"]*n**3/(4*np.pi**2))
        states = np.zeros((R,n), dtype=np.int8)
        states[:,:k] = 1
        propose(states,rng,m)
        raw[f"final_states_{n}"] = states
        for h in P["modes"]:
            draws = states @ mode(n,h,k)
            mean, se = stats(draws)
            lattice, continuum = spectral(n,h,m)
            tau = -m/n/np.log(mean)
            diff = 1 / (tau*(2*np.pi*h/n)**2)
            modes.append((n,k,h,m,m/n,mean,se,lattice,continuum,diff,tau))
    return modes


def clocks(raw):
    rng = np.random.Generator(np.random.PCG64(P["clock_seed"]))
    n, steps = P["clock_length"], P["clock_attempts"]
    clock = []
    for k in P["clock_particles"]:
        # Independent uniform subsets of size k within each replica.
        chosen = np.argsort(rng.random((R,n)),axis=1)[:, :k]
        states = np.zeros((R,n), dtype=np.int8)
        states[np.arange(R)[:,None], chosen] = 1
        prop, ticks = propose(states,rng,steps)
        raw[f"clock_{k}"] = np.column_stack([prop,ticks,states.sum(axis=1)])
        mean, se = stats(prop)
        active, ase = stats(ticks/(steps/n))
        f = 2*k*(n-k)/(n*(n-1))
        clock.append([n,k,steps,mean,se,active,ase,f])
    calibrated = next(r[5] for r in clock if r[1] == n//2)
    return [r+[r[5]/calibrated] for r in clock]


def exact_configuration_space():
    n,k,m = P["exact_length"], P["exact_particles"], P["exact_steps"]
    sector = [frozenset(c) for c in itertools.combinations(range(n),k)]
    indices = {s:i for i,s in enumerate(sector)}
    matrix = np.zeros((len(sector),len(sector)))
    for i,bits in enumerate(sector):
        for x in range(n):
            y = (x+1)%n
            target = bits ^ {x,y} if (x in bits) != (y in bits) else bits
            matrix[i,indices[target]] += 1/n
    probability = np.linalg.matrix_power(matrix,m)[indices[frozenset(range(k))]]
    rows = []
    for h in P["modes"]:
        basis = mode(n,h,k)
        measured = sum(w*sum(basis[list(s)]) for w,s in zip(probability,sector))
        rows.append([h,measured,spectral(n,h,m)[0]])
    return rows


def event_graph():
    n = P["graph_sites"]
    rng = np.random.Generator(np.random.PCG64(P["graph_seed"]))
    last = [-1]*n
    parents, bonds = [], []
    for edge in rng.integers(n,size=P["graph_events"]):
        x,y = int(edge), (int(edge)+1)%n
        p = sorted(set([last[x],last[y]]) - {-1})
        parents.append(p)
        bonds.append(x)
        last[x] = last[y] = len(bonds)-1
    dependents = [[] for _ in parents]
    for i, ps in enumerate(parents):
        for p in ps:
            dependents[p].append(i)

    def run(direction):
        ready = [direction*i for i,ps in enumerate(parents) if not ps]
        heapq.heapify(ready)
        degrees = list(map(len,parents))
        states = [int(i<n//4) for i in range(n)]
        order, ticks = [], [False]*len(bonds)
        while ready:
            i = direction*heapq.heappop(ready)
            order.append(i)
            x,y = bonds[i], (bonds[i]+1)%n
            ticks[i] = states[x] != states[y]
            states[x],states[y] = states[y],states[x]
            for d in dependents[i]:
                degrees[d] -= 1
                if degrees[d] == 0:
                    heapq.heappush(ready,direction*d)
        return order,ticks,states
    first,second = run(1), run(-1)
    return {"bonds":bonds,"parents":parents,"order_first":first[0],"order_second":second[0],
            "ticks_first":first[1],"ticks_second":second[1],
            "final_first":first[2],"final_second":second[2]}


def main(out):
    raw = {}
    modes, clock, full, graph = stochastic_modes(raw), clocks(raw), exact_configuration_space(), event_graph()
    np.savez_compressed(out/"trajectories.npz", **raw)
    (out/"graph.json").write_text(json.dumps(graph,separators=(",",":"))+"\n")
    table = []

    def check(name,value,low,high):
        table.append((name,value,low,high,"PASS" if low <= value <= high else "FAIL"))

    limit = P["sigma_limit"]
    tol = P["numerical_tolerance"]
    for n,k,h,m,u,mean,se,lattice,continuum,diff,tau in modes:
        check(f"N{n}_h{h}_MC_z", (mean-lattice)/se, -limit,limit)
        check(f"N{n}_h{h}_mass_error", float(max(abs(raw[f"final_states_{n}"].sum(axis=1)-k))),0,0)
    for h in P["modes"]:
        errors = [abs(row[7]-row[8]) for row in modes if row[2] == h]
        check(f"h{h}_ordered_continuum_errors",int(errors[0]>errors[1]>errors[2]),1,1)
    low,high = [r for r in modes if r[2]==1 and r[0] in (16,64)]
    ratio = np.log(high[0]/low[0])
    z = np.log(high[-1]/low[-1])/ratio
    z_se = np.hypot(*[r[6]/abs(r[5]*np.log(r[5])) for r in (low,high)])/ratio
    check("relaxation_dynamic_exponent",z,P["dynamic_exponent_min"],P["dynamic_exponent_max"])
    for h,measured,lattice in full:
        check(f"exact_h{h}_matrix_residual",abs(measured-lattice),0,tol)
    for n,k,steps,prop,se_prop,active,se,f,ratio_cal in clock:
        check(f"K{k}_mean_local_proposal_z",(prop-steps/n)/se_prop,-limit,limit)
        if k!=n:
            check(f"K{k}_mean_activity_z",(active-f)/se,-limit,limit)
        else:
            check("filled_sector_observed_successes",int(raw[f"clock_{k}"][:,1].sum()),0,0)
        check(f"K{k}_mass_error",int(max(abs(raw[f"clock_{k}"][:,2]-k))),0,0)
        if k in (1,4):
            check(f"K{k}_success_clock_ratio",ratio_cal,0,0.2 if k==1 else 0.6)
    for state,expected in (("11001100",0.5),("10101010",1.0)):
        rate = sum(a!=b for a,b in zip(state,state[1:]+state[:1]))/len(state)
        check("one_proposal_"+state,rate,expected,expected)
    check("graph_distinct_schedules",int(graph["order_first"]!=graph["order_second"]),1,1)
    check("graph_schedule_invariance",int(graph["ticks_first"]==graph["ticks_second"] and
          graph["final_first"]==graph["final_second"] and len(graph["order_first"])==len(graph["bonds"])),1,1)
    tables = [
        ("modes.csv", ("sites","particles","mode","proposals","sweeps","ratio","standard_error","discrete","continuum","D_estimate","tau_sweeps"),modes),
        ("clock.csv",("sites","particles","attempts","local_proposals_mean","local_proposals_se","local_activity_per_nominal_proposal","local_activity_se","exact_activity","relative_reading_after_half_fill_calibration"),clock),
        ("exact.csv",("mode","full_sector_matrix","one_body_spectrum"),full),
        ("exponent.csv",("z","delta_standard_error"),[(z,z_se)]),
        ("checks.csv",("test","measured","lower","upper","status"),table)]
    for name,header,data in tables:
        with (out/name).open("w",newline="") as stream:
            writer=csv.writer(stream,lineterminator="\n")
            writer.writerow(header)
            writer.writerows(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out",default=ROOT,type=Path)
    main(parser.parse_args().out)
