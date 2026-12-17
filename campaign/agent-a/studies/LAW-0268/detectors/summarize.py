"""Summarize existing ledger only, without rerunning the lattice."""
from pathlib import Path
import re
from sys import argv

def values(line):
    return [float(n) for n in re.sub(r" \+/- [^\]]*\]","",line.replace("[","")).split()[1:]]

def summarize(log):
    print("| Run | e | Modes | MHz | Peak | Band | h_c | ASD | Noise |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for i,line in enumerate(log):
        if '_e_common' not in line:continue
        label=line.split('_')[0]
        e,_,_,_,_,band=values(line)
        lo,hi,n,*_=values(log[i+1])
        f,o,h,s,noise,_=values(log[i+2])
        print(f"| {label} | {e:g} | {n:g} | {f/1e6:.1f} | {o:.3g} | {band:.3g} | {h:.3g} | {s:.3g} | {noise:.3g} |")
if __name__=='__main__':summarize(Path(argv[1]).read_text().splitlines())
