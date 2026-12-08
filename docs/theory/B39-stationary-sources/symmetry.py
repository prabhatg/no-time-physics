"""Post-primary check at the previously identified strongest triple-calibrated bins."""
import argparse
import itertools
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import qr
from envelopes import constraints, detector, extremum, read, readouts, write


def main(experiment, dest):
    cal=read(experiment/"short-records.json")
    triple=read(experiment/"three-record.json")
    plan=read(experiment/"plan.json")
    rec=cal["home_returns"]
    det=detector(cal,plan["deadline_half_slots"])
    summaries, certs=[],[]
    for route,n in plan["blind_launch_commands"].items():
        # These two settings were selected from the primary broad-class LP.
        t={4:43,5:47}[n]
        words=list(itertools.product((0,1),repeat=n))
        early=triple[route]["earliest_probability"]
        A,_=constraints(words,rec,early)
        additions=[]
        for i,w in enumerate(words):
            for other in (w[::-1],tuple(1-x for x in w)):
                a=np.zeros(len(words))
                a[i]+=1; a[words.index(other)]-=1
                additions.append(a)
        A=np.vstack((A,additions))
        _,R,ix=qr(A.T,mode="economic",pivoting=True)
        subset=A[ix[:np.count_nonzero(abs(R.diagonal())>1e-11)]]
        h,z=readouts(words,rec["1"],det,t,plan["bin_width"])
        extrema=[]
        for sign,side in ((1,"low"),(-1,"high")):
            obs,x,mass,res=extremum(z[:,1].imag,A,subset,h,plan["eligibility"],sign)
            p={w:Fraction(float(v)).limit_denominator(5000000) for w,v in zip(words,x)}
            assert sum(p.values())==1 and min(p.values())>=0
            for w in words:
                assert p[w]==p[w[::-1]]==p[tuple(1-x for x in w)]
            for ctx in itertools.product((0,1),repeat=n-1):
                assert sum(p[(j,)+ctx] for j in (0,1))==sum(p[ctx+(j,)] for j in (0,1))
            # Under stationary, balanced, label-symmetric laws the registered
            # extra scalar and pair law determine the ordered triple distribution.
            p00=Fraction(str(rec["2"][0]["frequency"]))
            p01=(1-2*p00)/2
            e=Fraction(str(early))
            for key in itertools.product((0,1),repeat=3):
                intended=e if len(set(key))==1 else p01-(p00-e) if key[0]==key[2] else p00-e
                assert sum(v for w,v in p.items() if w[:3]==key)==intended
            px=np.array([float(p[w]) for w in words])
            denom=px@h
            assert denom>=plan["eligibility"]
            val=px@z[:,1].imag/denom
            assert abs(val-obs)<2e-10
            extrema.append((val,denom))
            for w,v in p.items():
                certs.append(dict(route=route,side=side,word="".join(map(str,w)),
                                  numerator=v.numerator,denominator=v.denominator))
        summaries.append(dict(route=route,end=t*plan["bin_width"],clock="B",axis="y",
                              low=extrema[0][0],high=extrema[1][0],half_width=(extrema[1][0]-extrema[0][0])/2,
                              low_home_mass=extrema[0][1],high_home_mass=extrema[1][1]))
    dest.mkdir(parents=True,exist_ok=True)
    write(dest/"symmetric.csv",summaries)
    write(dest/"exact-word-certificates.csv",certs)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("experiment",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    main(args.experiment,args.output)
