"""Render the registered refinement errors."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def plot(data, outfile):
    mpl.rcParams.update({"svg.hashsalt":"LAW-0074","svg.fonttype":"none","font.size":10})
    r=[1,2,4,8]
    boundary=[max(float(F(x["steps"][str(n)]["error_bound"][1])) for x in data["boundaries"].values()) for n in r]
    mode=[max(float(F(x["error_bounds"][str(n)][1])) for x in data["spectrum"].values()) for n in r]
    fig,ax=plt.subplots(figsize=(6.5,4),layout="constrained")
    ax.loglog(r,boundary,"o-",color="#245d7d",label="Boundary response")
    ax.loglog(r,mode,"s-",color="#a34f25",label="Modal half-trace")
    ax.loglog(r,[boundary[0]/(n*n) for n in r],ls=":",color="#677577",label="Inverse-square guide")
    ax.set(title="Local refinement reduces both errors",xlabel="Local substeps per reporting event",
           ylabel="Maximum absolute error (model units)",xticks=r,xticklabels=list(map(str,r)))
    ax.grid(which="both",lw=.5,color="#e2e7ea")
    ax.legend(fontsize=9)
    fig.savefig(outfile,metadata={"Date":None})
    plt.close(fig)
    outfile.write_text("\n".join(line.rstrip() for line in outfile.read_text().splitlines())+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("score",type=Path)
    p.add_argument("figure",type=Path)
    args=p.parse_args()
    plot(json.loads(args.score.read_text()),args.figure)
