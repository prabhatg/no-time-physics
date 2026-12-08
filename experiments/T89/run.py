"""Enumerate a thermally noisy controlled write and a finite, energy-matched reset."""
from collections import defaultdict
from itertools import product
from math import exp, log
from readout import CFG, entropy, mutual_information, plot, probability, require, save


def measure(p,beta):
    q = 1/(1+exp(beta))
    written, post_memory, post_bath = [defaultdict(float) for _ in range(3)]
    work = heat = init_e = end_e = 0.
    for h,m,b in product(range(2),repeat=3):
        w = probability(h,p)*probability(m,q)*probability(b,q)
        v = m ^ h
        written[h,v] += w
        post_memory[h,b] += w
        post_bath[h,v] += w
        work += w*(v-m)
        heat += w*(v-b)
        init_e += w*(m+b)
        end_e += w*(b+v)
    hot = sum(w for (_,b),w in written.items() if b)
    blank = sum(w for (_,b),w in post_memory.items() if b)
    pred = q+p*(1-2*q)
    rel = sum(a*log(a/b) for a,b in ((pred,q),(1-pred,1-q)) if a)
    reduction = entropy(hot)-entropy(blank)
    return dict(p_return=p,beta_gap=beta,thermal_q=q,written_excitation=hot,blank_error=blank,
        work_on_bits=work,heat_into_bath=heat,entropy_drop_nats=reduction,
        beta_heat=beta*heat,finite_bath_excess_nats=beta*heat-reduction,bath_relative_entropy=rel,
        info_written_nats=mutual_information(written),info_after_memory_nats=mutual_information(post_memory),
        info_after_bath_nats=mutual_information(post_bath),population_residual=abs(hot-pred),
        energy_residual=abs(end_e-init_e-work)+abs(work-heat),
        entropy_residual=abs(beta*heat-reduction-rel))


def run():
    rows=[measure(p,b) for p in (0.,CFG["p_return"],.5) for b in (0.,1.,2.,4.)]
    save(rows)
    selected=[r for r in rows if r["p_return"]==CFG["p_return"]]
    plot([r["beta_gap"] for r in selected],{s:[r[k] for r in selected] for s,k in
        [("βQ","beta_heat"),("Memory entropy drop","entropy_drop_nats"),("Finite bath excess","finite_bath_excess_nats")]},
        "Inverse temperature × bit gap","Entropy (nats)","Reset transfers the herald correlation into one bath bit")
    require(all(max(r["energy_residual"],r["entropy_residual"],r["population_residual"],
        abs(r["info_after_memory_nats"]),abs(r["info_written_nats"]-r["info_after_bath_nats"]))<1e-12 for r in rows),"thermodynamic identity and correlations")
    require(all(abs(r["heat_into_bath"])<1e-12 for r in rows if r["beta_gap"]==0 or r["p_return"]==0),"dark and hot controls")
    held=selected[2]
    require(held["blank_error"]>.05 and held["heat_into_bath"]>0 and held["finite_bath_excess_nats"]>1e-4,"finite reset")


if __name__=="__main__":
    run()
