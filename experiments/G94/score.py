"""Read raw source records, then test the independently frozen spectral forecast."""
import argparse
from collections import defaultdict
from pathlib import Path
import hashlib
import numpy as np
from common import MAX_RANGE,PACKETS,EMISSIONS,read,save,stats,scale
from direct import trial


def draw(measured,velocities,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"G94","svg.fonttype":"none"})
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10.3,4.15),layout="constrained")
    for case,color in (("A4_w16","#a1472b"),("B4_w16","#26557c"),("Bminus4_w16","#237258")):
        rr=[r for r in measured if r["case"]==case and r["control"]=="normal"]
        ax.errorbar([r["u"] for r in rr],[r["mean"] for r in rr],
                    yerr=[r["sd"] for r in rr],label=case,fmt="o-",capsize=3,color=color)
    ax.set(xlabel="Emission (matter fronts)",ylabel="Radar range (tiles), mean ± one SD")
    ax.legend(fontsize=8)
    for i,r in enumerate(velocities):
        bx.plot([r["v_centroid"],r["v_radar"]],[i,i],c="0.6")
        bx.scatter([r["v_centroid"]],[i],marker="o",facecolors="none",edgecolors="#26557c",
                   label="Free packet centroid" if i==0 else "")
        bx.scatter([r["v_radar"]],[i],marker="x",c="#a1472b",label="Radar from source echoes" if i==0 else "")
    bx.set(yticks=range(len(velocities)),yticklabels=[r["case"] for r in velocities],
           xlabel="Velocity / null speed")
    bx.legend(loc="upper left",fontsize=8)
    fig.savefig(out/"G94.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock,out):
    for line in (lock/"lock.sha256").read_text().splitlines():
        h,name=line.split()
        assert hashlib.sha256((lock/name).read_bytes()).hexdigest()==h
    ref=read(lock/"badge_standard.csv")[0]
    c_a=scale()
    delay=float(ref["source_receive"])-float(ref["source_emit"])-c_a*float(ref["reference_tiles"])
    efficiencies=float(ref["detected"])
    bins=defaultdict(dict)
    for r in read(lock/"forecast_bins.csv.gz"):
        bins[r["case"],int(r["u"])][int(r["return_tick"])]=float(r["mass"])
    frows={(r["case"],int(r["u"])):r for r in read(lock/"forecast.csv")}
    measured,sources,crossings,checks,vel=[],[],[],[],[]
    def ck(tag,kind,value,op,limit):
        ok=value<limit if op=="<" else value>limit
        checks.append(dict(case=tag,test=kind,value=value,relation=op,limit=limit,passed=int(ok)))
    for packet in PACKETS:
        label=packet[0]
        options=[(u,"normal",.75,2) for u in EMISSIONS]
        if packet==PACKETS[0]:
            options.extend(((40,"dark",0.,2),(40,"dwell_plus4",.75,6)))
        for u,control,eta,lat in options:
            sim=trial(packet,u,eta,lat)
            t0=sim["emitted"]
            recorded=sim["received"]
            # The source reads its own stamps only; the hidden hit site is not passed into range estimation.
            times=sorted(recorded)
            mass,mean,sd=stats(times,[recorded[t] for t in times],t0,delay,c_a)
            late=sim["still"]
            behind=1-sim["ahead"]
            eligible=sim["ahead"]-late
            tag=f"{label}/{u}/{control}"
            r=frows[label,u]
            row=dict(case=label,u=u,control=control,emitted=t0,accepted=mass,no_record=sim["unmarked"],
                mean=mean,sd=sd,behind_at_emit=behind,ahead_at_cutoff=late,
                missed_badge=(1-eta)*eligible,free_centroid_v=sim["centroid_speed"],
                G93_plane_group_v=float(r["G93_plane_group_v"]),G93_broad_measured_v=float(r["G93_broad_measured_v"]))
            measured.append(row)
            # Include even the zero-probability bins in the public record.
            observed_ticks=set(range(t0+6+3*lat,t0+6*MAX_RANGE+3*lat+1,6))|set(times)
            for t in sorted(observed_ticks):
                sources.append(dict(case=label,u=u,control=control,emitted_tick=t0,
                                    return_tick=t,mass=recorded.get(t,0.)))
            for site,n,inc,occ,p in sim["local"]:
                crossings.append(dict(case=label,u=u,control=control,front=n,site=site,
                                      incident=inc,free_site_occupancy=occ,marked=p))
            ck(tag,"probability_closure",abs(mass+sim["unmarked"]-1),"<",1e-9)
            ck(tag,"free_crossing_identity",abs(sum(x[2] for x in sim["local"])-eligible),"<",1e-9)
            ck(tag,"miss_partition_error",abs(sim["unmarked"]-(late+behind+(1-eta)*eligible)),"<",1e-9)
            if control=="normal":
                expected=bins[label,u]
                errors=[abs(recorded.get(t,0)-expected.get(t,0)) for t in set(recorded)|set(expected)]
                ck(tag,"largest_bin_error",max(errors),"<",1e-10)
                ck(tag,"sum_abs_bin_errors",sum(errors),"<",1e-8)
                ck(tag,"forecast_acceptance",abs(mass-float(r["mass"])),"<",1e-9)
                ck(tag,"forecast_mean_error",abs(mean-float(r["range_mean"])),"<",1e-7)
                ck(tag,"forecast_sd_error",abs(sd-float(r["range_sd"])),"<",1e-7)
                ck(tag,"spectral_free_flux_identity",float(r["free_flux_error"]),"<",1e-9)
            elif control=="dark":
                ck(tag,"zero_dark_records",mass,"<",1e-15)
            else:
                baseline=next(x for x in measured if x["case"]==label and x["u"]==u and x["control"]=="normal")
                ck(tag,"dwell_bias_error",abs((mean-baseline["mean"])-2),"<",1e-9)
                ck(tag,"dwell_acceptance_error",abs(mass-baseline["accepted"]),"<",1e-9)
    for packet in PACKETS:
        rr=[r for r in measured if r["case"]==packet[0] and r["control"]=="normal"]
        early,late=rr[0],rr[-1]
        # Convert source-register increments back to fronts using independent neighbor calibration.
        sep=(late["emitted"]-early["emitted"])/(c_a/2)
        d=(late["mean"]-early["mean"])/sep
        v=d/(1+d)
        vel.append(dict(case=packet[0],v_radar=v,v_centroid=early["free_centroid_v"],
             v_plane=early["G93_plane_group_v"],v_G93_broad=early["G93_broad_measured_v"],
             slope=d,width_change=late["sd"]-early["sd"]))
        if packet[0]=="B6_w24": ck(packet[0],"positive_radar_velocity",v,">",0)
        if packet[0]=="Bminus4_w16": ck(packet[0],"negative_radar_velocity",v,"<",0)
    ck("rival","largest_unnormalized_occupancy_mass",max(float(r["rival_mass"]) for r in frows.values()),">",1)
    ck("normal","positive_width",max(r["sd"] for r in measured if r["control"]=="normal"),">",3)
    for name,data in (("source_echo_bins.csv.gz",sources),("site_crossings.csv.gz",crossings),
                      ("measured.csv",measured),("velocities.csv",vel),("checks.csv",checks)):
        save(out/name,data)
    draw(measured,vel,out)
    if not all(c["passed"] for c in checks):
        raise RuntimeError("A preregistered check failed; see checks.csv")


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--lock",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True);score(args.lock,args.out)
