"""Exact predictions for summaries. No pulse tracing, stage simulator or event generator."""
import csv
from fractions import Fraction as F
from itertools import product

def save(name,table):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=table[0],lineterminator='\n')
        w.writeheader()
        w.writerows(table)

cases=[]
pred=[]
for D,M,slow,gate in [*product((2,),(9,12,15),(0,1),(0,1)),(3,12,0,0)]:
    tag=f'd{D}m{M}s{slow}g{gate}'
    cases.append(dict(case=tag,D=D,M=M,slow=slow,gate=gate))
    length=(3 if D==2 else 4)*M
    H=10*M
    X=(6 if slow or D==3 else 8)*M
    # A marked home emission may fail to coincide with the turn, or its reply can be late.
    if not gate:
        echo=length
    elif M==9:
        echo=36 if slow else '-'
    elif M==12:
        echo=48 if slow else 50
    else:
        echo='-'
    # Thresholds at the gate for the shorter and longer routes are unchanged.
    missH=4 if gate and M==9 else 0
    missX=0
    if gate and M==9: missX=X-30
    if gate and M==12:missX=X-72
    late_out=max(0,missX-X//2)
    retained=12*missH+6*late_out+24*(missX-late_out)
    ideal=(not slow and not gate)
    alias=(slow and gate and M==12)
    pred.append(dict(case=tag,H=H,X=X,reach=length,ratio=F(X,H),echo=echo,
        missing_H2X=missH,missing_X2H=missX,stored=retained,
        reciprocal=int(ideal or alias),stamp_match=int(D==3 or alias),
        port_product=D*D,port_reach=length,source_to_hit=D,
        predicted_reach_if_prompt=48 if alias else (length if ideal else '-'),
        turn_impulse=-18 if D==2 else -32))
save('cases',cases)
save('forecast',pred)
