"""Continuous-time finite-battery first-passage counter, with column probabilities."""
import csv
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/"inputs/fixture.json").read_text())
GATE=CFG["p_gate"]
plt.rcParams.update({"svg.hashsalt":"physics-b29","svg.fonttype":"none"})


def rates(x, replenished=False):
    up=(CFG["B"]-(0 if replenished else x))/CFG["M"]
    return up, (1-up if x else 0.)


def generator(n, overlap=1., replenished=False):
    gen=np.zeros((n+1,n+1))
    for x in range(n):
        up,down=rates(x,replenished)
        gen[x,x]=-up-down
        gen[x+1,x]=up*overlap
        if x:
            gen[x-1,x]=down*overlap
    return gen


def distribution(n,d,replenished=False):
    return expm(d*generator(n,replenished=replenished))[:,0]


def save(rows):
    with (ROOT/'observations.csv').open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def plot(x,curves,xlabel,ylabel,title):
    fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
    for i,(label,y) in enumerate(curves.items()):
        ax.plot(x,y,label=label,linestyle=('-', '--',':','-.')[i%4],marker=('o','s','+','^')[i%4])
    ax.axhline(0,color='.7',lw=.6)
    ax.set(xlabel=xlabel,ylabel=ylabel,title=title)
    ax.legend(frameon=False)
    ax.grid(alpha=.15)
    fig.savefig(ROOT/'figure.svg',metadata={'Date':None})
    plt.close(fig)


def require(condition,label):
    if not condition:
        raise ArithmeticError('Frozen criterion failed: '+label)
