from loops import Loop, crossing_bounds, hit, weyl_check
from record import checks, plot, write
from scipy.optimize import brentq

rows=[]
for k in (.60,.75):
    ref, color = Loop("U1",k,6), Loop("SU3",k,6)
    rf, cf = Loop("U1",k,9), Loop("SU3",k,9)
    target=.94
    roots=[hit(ref,target,b) for b in crossing_bounds(ref,target)]
    if len(roots)!=2:
        raise ValueError("Missing registered branch")
    previous_action = {sign:s for sign,s in zip((-1,+1),roots)}
    for i,s in enumerate(roots):
        observed_s=hit(ref,target,crossing_bounds(ref,target)[i],direct=True)
        observed=color.direct(observed_s)
        previous=ref.direct(observed_s-.01)
        signed=1 if target>previous else -1
        predicted=color.vacuum(previous_action[signed])
        fine=hit(rf,target,crossing_bounds(rf,target)[i])
        left,right=crossing_bounds(ref,target)[i]
        scaled=brentq(lambda t:ref.vacuum(2*t)-target,left/2,right/2)
        scale_error=max(abs(color.vacuum(2*scaled)-observed), abs(ref.vacuum(2*(scaled-.005))-previous))
        rows.append(dict(K=k,branch=("falling","rising")[i],coordinate=s,reference_reading=target,
                         preceding_reading=previous,slope_sign=signed,color_observed=observed,
                         single_prediction=color.vacuum(roots[0]),two_record_prediction=predicted,
                         single_error=abs(observed-color.vacuum(roots[0])),
                         solver_error=abs(predicted-observed),cutoff_error=abs(cf.vacuum(fine)-predicted),
                         scale_error=scale_error))
write("observations.csv",rows)
maxval=lambda key:max(row[key] for row in rows)
weyl=weyl_check()
checks([("one-reading ambiguity",maxval("single_error"),">0.01",maxval("single_error")>.01),
        ("two-record prediction",maxval("solver_error"),"<1e-8",maxval("solver_error")<1e-8),
        ("cutoff",maxval("cutoff_error"),"<1e-5",maxval("cutoff_error")<1e-5),
        ("common action scale",maxval("scale_error"),"<1e-10",maxval("scale_error")<1e-10),
        ("Weyl quadrature",weyl,"<1e-10",weyl<1e-10)])
plot(["falling","rising"],{f"K = {k:.2f}":[r["color_observed"] for r in rows if r["K"]==k] for k in (.60,.75)},
     "First two crossings of U(1) population 0.94","Simultaneous SU(3) vacuum population")
