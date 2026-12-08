import argparse,cmath,math
from pathlib import Path
from model import ROOT,ANGLES,GAUGES,chi,read,save,splitter,transport


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    c,s=splitter()
    base=c**4+s**4;scale=2*c*c*s*s
    probs=[transport([.5],"base",d)[2] for d in ANGLES.values()]
    u=complex(*[(p-base)/scale for p in probs])
    k=cmath.phase(u)/.5
    save(out/"material_calibration.csv",[dict(charge_units=1,flux=.5,p_cos=probs[0],p_sin=probs[1],kappa=k,c=c,s=s)])
    records=[]
    for r in read(ROOT/"cases.csv"):
        flux=list(map(float,r["cells"].split()));w=len(flux);f=sum(flux)
        for g in GAUGES:
            for name,delta in ANGLES.items():
                def p(phase):return base+scale*math.cos(phase-delta)
                records.append(dict(case=r["case"],gauge=g,analyzer=name,flux=f,
                    bright=p(k*f),dark=1-p(k*f),unsigned_rival=p(k*abs(f)),open_rival=p(k*(f+chi(w,1,g)))))
    save(out/"forecast.csv",records)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=ROOT)
    main(parser.parse_args().out)
