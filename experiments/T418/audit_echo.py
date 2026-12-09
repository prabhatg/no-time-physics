"""Post-score audit at 60 decimal digits. No imports from the forecast/evaluator."""
from decimal import Decimal as D, getcontext
import csv
import json
from pathlib import Path

getcontext().prec = 60


def number(x):
    return D.from_float(x) if isinstance(x, float) else D(x)


def primitives(p):
    def F(t):
        return t.ln() if p == 1 else t**(1-p)/(1-p)

    def inv(x):
        return x.exp() if p == 1 else ((1-p)*x)**(1/(1-p))

    return F, inv


def crossing(c, axis, pair):
    start=number(c["epochs"][0])
    p=number(c["exponents"][axis])
    F,inv=primitives(p)
    length=number(c["separations"][axis] if pair else c["arm"])
    t=start
    for _ in range(c["laps"]):
        if c["mount"]=="supported":
            # Physical span on the specified simultaneous hypersurface is constant.
            lo,hi=t,t+4
            for _ in range(190):
                mid=(lo+hi)/2
                if F(mid)-F(t) < length*(start/mid)**p:
                    lo=mid
                else:
                    hi=mid
            ref=(lo+hi)/2
            arm=length*(start/ref)**p
        else:
            arm=length
            ref=inv(F(t)+arm)
        t=inv(F(ref)+arm)
    return ref,t,arm*ref**p


def main():
    design=json.loads(Path("design.json").read_text())
    paired=design["key"]=="matched"
    rows=[]
    with open("scores.csv") as f:
        for c,r in zip(design["cases"],csv.DictReader(f),strict=True):
            if r["status"]!="returned":
                rows.append(dict(case=r["case"],status=r["status"]))
                continue
            axis=c["axis"]
            start=number(c["epochs"][0])
            ref,t,span=crossing(c,axis,paired)
            details=dict()
            if paired:
                ref2,t2,span2=crossing(c,(axis+1)%3,True)
                expected=span-span2
                details=dict(arrival_gap=str(t-t2),first_span=str(span),second_span=str(span2),
                             minimax_span_error=str(abs(expected)/2))
            elif design["key"]=="atomticks":
                expected=number(c["atomic_hz"])*(t-start-2*c["laps"]*number(c["arm"]))
            else:
                expected=D(c["laps"])-(t-start)/(2*number(c["arm"]))
            rows.append(dict(case=r["case"],status=r["status"],reading=str(expected),
                       forecast_minus_decimal=str(D(r["candidate"])-expected),
                       integrated_minus_decimal=str(D(r["measured"])-expected),**details))
    print(json.dumps(rows,indent=2))

if __name__ == "__main__":
    main()
