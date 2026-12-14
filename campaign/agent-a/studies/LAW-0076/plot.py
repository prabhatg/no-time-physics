"""Plot maximum certified errors against the frozen limits."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def plot(main,follow,out):
    mpl.rcParams.update({"svg.hashsalt":"LAW-0076","svg.fonttype":"none","font.size":10})
    labels=["Boundary response","Bulk half-traces","Relative covariance","Full covariance",
            "Two-time covariance","Unequal-time commutator"]
    entries=[(main["max_boundary_error"],F(1,500)),(main["max_half_trace_error"],F(1,1000)),
             (main["max_projected_covariance_error"],F(1,500)),(main["max_full_covariance_error"],F(1,180)),
             (follow["max_sym_upper"],F(1,500)),(follow["max_comm_upper"],F(1,125))]
    fig,ax=plt.subplots(figsize=(7.1,3.7),layout="constrained")
    ax.barh(labels,[100*float(F(v)/tol) for v,tol in entries],color=["#2b6381"]*4+["#407765"]*2)
    ax.axvline(100,color="#a14c29",ls="--",lw=1)
    ax.set(xlim=(0,107),xlabel="Maximum certified error (% of frozen tolerance)",
           title="Stationary preparation matches response and fluctuations")
    ax.invert_yaxis()
    ax.grid(axis="x",color="#e2e6e8",lw=.6)
    ax.set_axisbelow(True)
    fig.savefig(out,metadata={"Date":None})
    plt.close(fig)
    out.write_text("\n".join(line.rstrip() for line in out.read_text().splitlines())+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("score",type=Path)
    p.add_argument("correlation",type=Path)
    p.add_argument("figure",type=Path)
    a=p.parse_args()
    plot(json.loads(a.score.read_text())["summary"],json.loads(a.correlation.read_text())["summary"],a.figure)
