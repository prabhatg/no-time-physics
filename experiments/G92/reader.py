"""Blind paired-end reader. Receives local scale standards and A's endpoint stamps only."""
from fractions import Fraction as F


def fit(standards):
    out={}
    for x in standards:
        c=F(int(x["returned"])-int(x["emitted"]),1)/F(x["standard_length"])
        k=x["material"]
        if int(x["nonce"])==1:
            out[k]=c
        else:
            assert c==out[k]
    return out


def forecast(standards,receipts):
    scale=fit(standards)
    rows=[]
    for r in receipts:
        elapsed=int(r["returned"])-int(r["emitted"])
        length=F(elapsed)/scale["A"]
        delta=length*scale["B"]
        rival=(length+1)*scale["B"]/2
        rows.append(dict(case=r["case"],nonce=r["nonce"],length_from_A=length,
            predicted_delta_B=delta,predicted_B_return=int(r["planned_B_emit"])+delta,
            rival_delta_B=rival,rival_B_return=int(r["planned_B_emit"])+rival))
    return rows
