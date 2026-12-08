from loops import Loop, crossing_bounds, hit, weyl_check
from record import checks, plot, write

rows=[]
for k in (.48,.72):
    ref, color = Loop("U1",k,6), Loop("SU3",k,6)
    fine_ref, fine_color = Loop("U1",k,9), Loop("SU3",k,9)
    for target in (.96,.90,.84):
        bound = crossing_bounds(ref,target)[0]
        s = hit(ref,target,bound)
        observed_s = hit(ref,target,bound,direct=True)
        sf = hit(fine_ref,target,crossing_bounds(fine_ref,target)[0])
        predicted, observed = color.vacuum(s), color.direct(observed_s)
        rows.append(dict(K=k, reference_reading=target, coordinate=s, predicted=predicted,
                         observed=observed, rival=ref.vacuum(s), rival_error=abs(observed-target),
                         solver_error=abs(predicted-observed), cutoff_error=abs(fine_color.vacuum(sf)-predicted)))
write("observations.csv",rows)
maxval = lambda key:max(row[key] for row in rows)
zero = max(abs(Loop(group,0,6).direct(2.4)-1) for group in ("U1","SU3"))
weyl = weyl_check()
checks([("simulated reading",maxval("solver_error"),"<1e-8",maxval("solver_error")<1e-8),
        ("cutoff",maxval("cutoff_error"),"<1e-6",maxval("cutoff_error")<1e-6),
        ("held-out rival discrimination",maxval("rival_error"),">0.005",maxval("rival_error")>.005),
        ("zero coupling",zero,"<1e-10",zero<1e-10),("Weyl quadrature",weyl,"<1e-10",weyl<1e-10)])
chosen=[r for r in rows if r["K"]==.72]
plot([r["reference_reading"] for r in chosen],{"SU(3) gauge loop":[r["observed"] for r in chosen],
     "Abelian rival":[r["rival"] for r in chosen]},"U(1) vacuum population, first falling branch",
     "Color-loop vacuum population (K = 0.72)")
