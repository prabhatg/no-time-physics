"""Apparatus constants, inherited calibration records and common source preparation."""
import csv
import gzip
import io
import os
import sys
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
import numpy as np
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"inherited"))
from G93_packet import mode
N=4096
MAX_RANGE=768
X=np.arange(-N//2,N//2)
EMISSIONS=(0,40,80)
PACKETS=(("A4_w16","A",4,16,1),("B4_w16","B",4,16,1),("A4_w9","A",4,9,1),
         ("B6_w24","B",6,24,1),("Bminus4_w16","B",4,16,-1))

def read(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt") as f:
        return list(csv.DictReader(f))

def save(path,rows):
    def put(f):
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".15g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
    if path.suffix==".gz":
        with path.open("wb") as raw,gzip.GzipFile(fileobj=raw,filename="",mode="wb",mtime=0) as z,io.TextIOWrapper(z,encoding="utf-8",newline="") as f:
            put(f)
    else:
        with path.open("w",newline="") as f: put(f)

def ring_step(stage,count):
    # Twelve G92 affine advances per material/null front, with a four-stage A ring.
    for _ in range(12):
        stage=(stage+1)%4
        if stage==0:
            count+=1
    return stage,count

def scale():
    a=[r for r in read(ROOT/"inherited/G92_standards.csv") if r["material"]=="A"]
    rates=[(int(r["returned"])-int(r["emitted"]))/float(r["standard_length"]) for r in a]
    assert len(rates)==2 and rates[0]==rates[1]
    return rates[0]

def prepare(packet):
    label,material,vcode,width,sign=packet
    cal=next(r for r in read(ROOT/"inherited/T28_calibration.csv") if r["material"]==material)
    gid=f'M{1 if material=="A" else 2}_s1_v{vcode}'
    g93=next(r for r in read(ROOT/"inherited/G93_predictions.csv") if r["case"]==gid)
    broad=next(r for r in read(ROOT/"inherited/G93_packets.csv") if r["case"]==gid and float(r["width_coefficient"])==48)
    c,s=float(cal["cos"]),float(cal["sin"])
    k=sign*float(g93["k"])
    _,pol=mode(np.arctan2(s,c),k)
    x0=160
    envelope=np.where((X%2==0)&(abs(X-x0)<=6*width),np.exp(-(X-x0)**2/(4.*width**2)+1j*k*X),0)
    envelope/=np.linalg.norm(envelope)
    return pol[:,None]*envelope[None,:],c,s,k,sign*float(g93["v"]),sign*float(broad["v_measured"])

def stats(ticks,prob,emitted_tick,delay_ticks,c_a):
    prob=np.asarray(prob)
    ranges=(np.asarray(ticks)-emitted_tick-delay_ticks)/c_a
    m=prob.sum()
    if m<1e-14:
        return m,np.nan,np.nan
    mean=np.dot(prob,ranges)/m
    variance=np.dot(prob,(ranges-mean)**2)/m
    return m,mean,np.sqrt(variance)
