"""Plot the matched fixture difference on the frozen quiet readouts."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt


def signed(case):
    return [(F(row[4])-F(row[5]))/2 for row in
            (case["observations"][mark]["ports"]["left"] for mark in case["order"][:4])]


def plot(predictions, score, output):
    mpl.rcParams.update({"svg.hashsalt":"LAW-0073","svg.fonttype":"none","font.size":10})
    a,b = [signed(predictions["cases"][tag]) for tag in score["pairs"][0]["members"]]
    marks = [1,2,3,4]
    fig,(left,right)=plt.subplots(1,2,figsize=(8.4,3.8),layout="constrained")
    left.plot(marks,[float(x*1000) for x in a],"o-",color="#205e83",label="Fixture A")
    left.plot(marks,[float(x*1000) for x in b],"s--",color="#9c4c27",label="Fixture B")
    right.plot(marks,[float((x-y)*10**6) for x,y in zip(a,b,strict=True)],"o-",color="#275d50")
    for ax,title,units in [(left,"Signed left-port signal","Angle (mrad)"),
                           (right,"Difference at matched static response","A − B (μrad)")]:
        ax.set(title=title,xticks=marks,xlabel="Witness event",ylabel=units)
        ax.axhline(0,color="#9ca4a9",lw=0.8)
        ax.axvspan(1.5,4.2,color="#edf2f5",zorder=0)
        ax.grid(axis="y",color="#e1e6ea",lw=0.65)
        ax.set_axisbelow(True)
    left.legend(loc="best",fontsize=8.5)
    right.text(0.99,0.97,"Shaded events have zero input",ha="right",va="top",
               transform=right.transAxes,color="#4a5560",fontsize=8.5)
    fig.savefig(output,metadata={"Date":None})
    plt.close(fig)
    output.write_text("\n".join(line.rstrip() for line in output.read_text().splitlines())+"\n")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("predictions",type=Path)
    parser.add_argument("score",type=Path)
    parser.add_argument("figure",type=Path)
    args=parser.parse_args()
    plot(json.loads(args.predictions.read_text()),json.loads(args.score.read_text()),args.figure)
