import json
from pathlib import Path
from core import dp,rates,write,observations,fit
import instrument as ins
p=json.loads(Path("held.json").read_text())
meas=(p["theta"],p["q"],p["radius"])
pred=fit(observations()[0])
out=[]
for n,case in ins.CASES:
    def run(parameters,law,size):
        theta,q,d=parameters
        v,g=ins.build(n,theta,case,cut=size)
        return ins.decode(sum(w*dp(v,g,r) for w,r in rates(q,d,law)),n,case)
    memo={(phase,law,size):run(params,law,size) for phase,params in (("truth",meas),("forecast",pred)) for law in ("symmetric","skew") for size in (6,8,10)}
    for src in ("symmetric","skew"):
        for prog in ("symmetric","skew"):
            for key in ins.NAMES:
                v=[memo["truth",src,c][key] for c in (6,8,10)]
                err=[abs(memo["forecast",prog,c][key]-t) for c,t in zip((6,8,10),v)]
                out.append((n,case,src,prog,key,abs(v[1]-v[2]),*err,*(int(e<=.01) for e in err)))
write("refinement.csv",["contacts","setting","source","forecast","reading","held_j3p5_to_4p5","error_j2p5","error_j3p5","error_j4p5","pass_j2p5","pass_j3p5","pass_j4p5"],out)
