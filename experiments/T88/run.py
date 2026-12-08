"""Enumerate flavour, decay and mechanical loss with the denominator at launch."""
import cmath
import numpy as np
from scipy.linalg import expm
from readout import CFG, dwell, plot, require, save


def read(ticks):
    rates = np.array([-0.5j/CFG["tau_short_s"], CFG["omega_kaon"]-0.5j/CFG["tau_long_s"]])
    mixing = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2.)
    step = expm(-1j*CFG["tick_s"]*(mixing @ np.diag(rates) @ mixing.T))
    state = np.array([1.,0.], dtype=complex)
    for _ in range(ticks):
        state = step @ state
    return np.abs(state)**2


def predict(k):
    t = k*CFG["tick_s"]
    s = cmath.exp(-t/(2*CFG["tau_short_s"]))
    l = cmath.exp(-t/(2*CFG["tau_long_s"])-1j*t*CFG["omega_kaon"])
    return np.array([abs((s+l)/2)**2,abs((s-l)/2)**2])


def run():
    rows, flip = [], {}
    p = CFG["p_return"]
    for k, tag in [(x,s) for x in CFG["centers"] for s in ("P","Q","point")]+[(0,"point")]:
        law = dwell(k,tag)
        obs = sum(w*read(n) for n,w in law)
        pred = sum(w*predict(n) for n,w in law)
        orig, converted = p*obs
        miss, lost = 1-p, p*(1-sum(obs))
        flip[k,tag] = converted
        rows.append(dict(center=k,law=tag,mechanical_miss=miss,
            returned_decayed=lost,still_original_per_launch=orig,converted_per_launch=converted,
            return_yield=p,conditional_converted=obs[1],predicted_converted=p*pred[1],
            mean_only_approximation=p*predict(k)[1],
            independent_residual=max(abs(obs-pred)),probability_residual=abs(orig+converted+miss+lost-1)))
    save(rows)
    plot(CFG["centers"],{"Q minus P":[1e6*(flip[k,"Q"]-flip[k,"P"]) for k in CFG["centers"]],
        "Single-A surrogate":[0.]*len(CFG["centers"])},
         "Center of dwell law (ticks)","Converted-survivor difference per million launches",
         "A weak probe resolves matched first-clock readings")
    require(all(max(r["probability_residual"],r["independent_residual"])<1e-12 for r in rows),"flavour budget")
    require(abs(flip[20,"P"]-flip[20,"Q"])>1e-7,"held weak separation")
    require(rows[-1]["converted_per_launch"]==0 and abs(rows[-1]["returned_decayed"])<1e-15,"zero wait")


if __name__=="__main__":
    run()
