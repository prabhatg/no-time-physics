"""Plot certified errors as a fraction of the frozen tolerances."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def plot(score,output):
    mpl.rcParams.update({"svg.hashsalt":"LAW-0075","svg.fonttype":"none","font.size":10})
    fig,panels=plt.subplots(1,2,figsize=(8.0,3.6),layout="constrained",sharey=True)
    for ax,key,tolerance,title,color in zip(
        panels,("boundary","spectrum"),(F(1,500),F(1,1000)),
        ("Boundary fixtures","Folded-band points"),("#255e81","#3a7562"),strict=True
    ):
        vals=sorted(float(100*F(row["upper_error"])/tolerance) for row in score[key].values())
        ax.bar(range(1,len(vals)+1),vals,color=color,width=.72)
        ax.axhline(100,color="#9a492a",ls="--",lw=1)
        ax.set(ylim=(0,109),title=title,xlabel="Issued cases, sorted by error")
        ax.grid(axis="y",color="#e2e6e8",lw=.6)
        ax.set_axisbelow(True)
    panels[0].set_ylabel("Certified error (% of frozen tolerance)")
    panels[1].text(.98,.96,"Frozen threshold",ha="right",va="top",transform=panels[1].transAxes,fontsize=8)
    fig.savefig(output,metadata={"Date":None})
    plt.close(fig)
    output.write_text("\n".join(line.rstrip() for line in output.read_text().splitlines())+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("score",type=Path)
    p.add_argument("figure",type=Path)
    a=p.parse_args()
    plot(json.loads(a.score.read_text()),a.figure)
