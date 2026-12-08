"""Microscopic stochastic elastic collisions and independent one-point moment transfer."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
P = json.loads((ROOT/"inputs.json").read_text())
R = P["replicas"]


def triplets(n, detector=False):
    sites = np.arange(n)
    rings = np.stack([sites,(sites+1)%n,(sites+2)%n],axis=1)
    return np.vstack([rings,[P["sensor_site"],n,n+1]]) if detector else rings


def rotate(a,b,c,theta):
    center = (a+b+c)/3
    cosine, sine = np.cos(theta), np.sin(theta)/np.sqrt(3.)
    # Rodrigues about the fixed (1,1,1) axis; the angle is a fixed input per event.
    return (center+cosine*(a-center)+sine*(c-b),
            center+cosine*(b-center)+sine*(a-c),
            center+cosine*(c-center)+sine*(b-a))


def simulate(velocity, triples, seed, snapshots, off=False):
    rng = np.random.Generator(np.random.PCG64(seed))
    agent = np.arange(R)
    state = np.tile(velocity,(R,1))
    saved = {}
    max_local = np.zeros(2)
    for count in range(1,max(snapshots)+1):
        choice = rng.integers(len(triples),size=R)
        theta = rng.uniform(-np.pi,np.pi,size=R)
        if off:
            theta[choice==len(triples)-1]=0.
        i,j,k = triples[choice].T
        a,b,c = state[agent,i],state[agent,j],state[agent,k]
        h,l,s = rotate(a,b,c,theta)
        if off:
            # Implement the detector-off choice as the identity, exactly.
            skip = choice==len(triples)-1
            h[skip],l[skip],s[skip] = a[skip],b[skip],c[skip]
        max_local = np.maximum(max_local,[max(abs(a+b+c-(h+l+s))),
                             0.5*max(abs(a*a+b*b+c*c-(h*h+l*l+s*s)))])
        state[agent,i],state[agent,j],state[agent,k] = h,l,s
        if count in snapshots:
            saved[count] = state.copy()
    return saved,max_local


def statistics(values):
    return float(np.mean(values)), float(np.std(values,ddof=1)/np.sqrt(len(values)))


def matrix_oracle(nsites,trip,off):
    m = np.eye(nsites)
    equalize = np.full((3,3),1/3)-np.eye(3)
    for n, tri in enumerate(trip):
        if not off or n != len(trip)-1:
            m[np.ix_(tri,tri)] += equalize/len(trip)
    return m


def main(out):
    raw, scores, modes, sensors = {},[],[],[]

    def check(key,value,lo,hi):
        scores.append([key,value,lo,hi,"PASS" if lo <= value <= hi else "FAIL"])

    def match(key,mean,se,oracle):
        if se < 1e-14:
            check(key+"_exact",abs(mean-oracle),0,1e-11)
        else:
            check(key+"_z",(mean-oracle)/se,-P["max_z"],P["max_z"])

    def conservation(name,initial,state,local):
        err_p = np.max(abs(state.sum(axis=1)-initial.sum()))
        err_e = .5*np.max(abs((state**2).sum(axis=1)-(initial**2).sum()))
        for label,error in zip(("sum_p","sum_e","event_p","event_e"),(err_p,err_e,*local)):
            check(name+"_"+label,error,0,P["max_conservation_error"])

    a,b,c = 1.,-2.,4.
    ang = 2*np.pi*np.arange(48)/48
    rotated = np.array(rotate(a,b,c,ang))
    check("quadrature_first_moment",max(abs(rotated.mean(axis=1)-(a+b+c)/3)),0,1e-11)
    check("quadrature_second_moment",max(abs((rotated**2).mean(axis=1)/2-(a*a+b*b+c*c)/6)),0,1e-11)
    check("quadrature_total_momentum",np.max(abs(rotated.sum(axis=0)-(a+b+c))),0,1e-11)
    check("quadrature_total_energy",np.max(abs((rotated**2).sum(axis=0)-(a*a+b*b+c*c)))/2,0,1e-11)
    for n in P["sizes"]:
        theta = 2*np.pi*np.arange(n)/n
        initial = np.cos(theta)
        m = round(P["scaled_exposure"]*n**3/(8*np.pi**2))
        states,local = simulate(initial,triplets(n), P["hydro_seed"]+n,[m])
        state = states[m]
        conservation(f"hydro_{n}",initial,state,local)
        for h,field,base in ((1,state,initial),(2,state**2/2,initial**2/2)):
            basis = np.cos(h*theta)
            measured = (field @ basis)/(base @ basis)
            raw[f"hydro_N{n}_h{h}"] = measured
            mean,se = statistics(measured)
            q = 2*np.pi*h/n
            u = m/n
            lam = 1-(3-(1+2*np.cos(q))**2/3)/n
            exact = lam**m
            cont = np.exp(-2*q*q*u)
            diffusion = -np.log(mean)/(q*q*u)
            tau = -u/np.log(mean)
            modes.append([n,h,m,u,mean,se,exact,cont,diffusion,tau])
            match(f"hydro_{n}_{h}",mean,se,exact)
    mi,mx = [r for r in modes if r[1]==1 and r[0] in (16,64)]
    z = np.log(mx[-1]/mi[-1])/np.log(4)
    zse = np.hypot(*[r[5]/abs(r[4]*np.log(r[4])) for r in (mi,mx)])/np.log(4)
    check("momentum_exponent",z,P["min_diffusion_z"],P["max_diffusion_z"])
    held=next(r for r in modes if r[0]==64 and r[1]==2)
    forecast=np.exp(-mi[-2]*(2*np.pi*2/64)**2*held[3])
    check("momentum_calibration_to_energy_error",abs(held[4]-forecast),0,P["clock_cross_threshold"])

    n = P["sensor_n"]
    trip = triplets(n,True)
    times=P["sensor_steps"]
    columns=("pd","ed","pring","ering")
    outcomes={}
    for prep in ("positive","negative","loaded"):
        initial=np.zeros(n+2)
        if prep=="loaded":
            initial[-2:]=[1.,-1.]
        else:
            initial[0]=P["positive_impulse"]*(1 if prep=="positive" else -1)
        for off in (False,True):
            tag=f"{prep}_{'off' if off else 'active'}"
            full,local = simulate(initial,trip,P["sensor_seed"],times,off)
            operator=matrix_oracle(n+2,trip,off)
            for t,state in full.items():
                moment=np.linalg.matrix_power(operator,t) @ np.stack([initial,initial**2/2],axis=1)
                oracle=(*moment[n:].sum(axis=0),*moment[:n].sum(axis=0))
                records=np.column_stack([state[:,n:].sum(axis=1),(state[:,n:]**2).sum(axis=1)/2,
                                         state[:,:n].sum(axis=1),(state[:,:n]**2).sum(axis=1)/2])
                raw[f"{tag}_{t}"]=records
                outcomes[(tag,t)]=records
                conservation(f"{tag}_{t}",initial,state,local)
                for label,col,pred in zip(columns,records.T,oracle):
                    mean,se=statistics(col)
                    match(f"{tag}_{t}_{label}",mean,se,pred)
                    sensors.append([tag,t,label,mean,se,pred])
    for t in times:
        a=outcomes["positive_active",t]
        b=outcomes["negative_active",t]
        check(f"sign_momentum_pair_{t}",max(abs(a[:,0]+b[:,0])),0,1e-11)
        check(f"sign_energy_pair_{t}",max(abs(a[:,1]-b[:,1])),0,1e-11)
        mix=(a+b)/2
        # Matching signs are paired; estimate uncertainty across independent seeds/replicas.
        for label,col,idx in zip(columns,mix.T,range(4)):
            plus=next(r[-1] for r in sensors if r[:3]==["positive_active",t,label])
            minus=next(r[-1] for r in sensors if r[:3]==["negative_active",t,label])
            mean,se=statistics(col)
            sensors.append(["mixture_active",t,label,mean,se,(plus+minus)/2])
        check(f"mixture_zero_signed_momentum_{t}",abs(mix[:,0].mean()),0,1e-11)
        check(f"mixture_positive_energy_{t}",float(mix[:,1].mean()>0),1,1)
    t=max(times)
    fraction=(outcomes["positive_off",t][:,3]-outcomes["positive_active",t][:,3]).mean()/2
    check("active_detector_ring_depletion",fraction,P["min_bath_energy_depletion"],1)
    check("loaded_detector_return_to_ring",outcomes["loaded_active",t][:,3].mean(),P["min_returned_detector_energy"],1)
    np.savez_compressed(out/"trajectory_records.npz",**raw)
    for filename,header,data in (
        ("modes.csv",("sites","harmonic","attempts","sweeps","ratio","mc_se","exact","continuum","D","tau_sweeps"),modes),
        ("sensor.csv",("case","attempts","observable","mean","mc_se","matrix_prediction"),sensors),
        ("transfer.csv",("z_momentum","z_mc_se","D_momentum_16","held_energy_ratio","predicted_energy_ratio"),[(z,zse,mi[-2],held[4],forecast)]),
        ("checks.csv",("check","measured","low","high","verdict"),scores)):
        with (out/filename).open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(header)
            w.writerows(data)


if __name__ == "__main__":
    args=argparse.ArgumentParser()
    args.add_argument("--out",default=ROOT,type=Path)
    main(args.parse_args().out)
