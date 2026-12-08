"""Portable precision, CSV output and deterministic static figures."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def save_table(path, rows):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (format(v,'.13g') if isinstance(v,(float,np.floating)) else v)
                             for k,v in row.items()})

def axes():
    plt.rcParams.update({'svg.hashsalt':'physics-B26','svg.fonttype':'none','font.size':10})
    return plt.subplots(figsize=(7.5,4.4),layout='constrained')

def finish(fig,ax,title,xlabel,ylabel):
    ax.set_title(title,loc='left',fontweight='bold')
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis='y',alpha=.2)
    handles,_=ax.get_legend_handles_labels()
    if handles:
        ax.legend(frameon=False, fontsize=9)
    fig.savefig('figure.svg', metadata={'Date':None})
    plt.close(fig)
