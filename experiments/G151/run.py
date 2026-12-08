"""Simulated quadrature observations of echoes at two calibrated speeds."""
from math import atan2, cos, sin
from readout import CFG, dwell, plot, require, save


def echo(length, speed, center, law, additional_wait=0.):
    x = y = 0.
    for ticks,weight in dwell(center,law):
        # Read the probabilities at the two positive analyzer ports.
        angle = CFG["phase_A"]*(2*length/speed + ticks + additional_wait)
        x += weight*(1+cos(angle))/2
        y += weight*(1+sin(angle))/2
    p = CFG["p_return"]
    return p*complex(2*x-1,2*y-1)


def measure(length,center,law,wait=0,purpose="common"):
    fast = echo(length,1.,center,law)
    slow = echo(length,.5,center,law,wait)
    ratio = slow/fast
    phase = atan2(ratio.imag,ratio.real)
    recovered = phase/(2*CFG["phase_A"]*(1/.5-1/1.))
    return dict(purpose=purpose,length=length,center=center,law=law,extra_slow_wait=wait,
        fast_x_per_launch=fast.real,fast_y_per_launch=fast.imag,slow_x_per_launch=slow.real,
        slow_y_per_launch=slow.imag,relative_phase_rad=phase,inferred_length=recovered,
        signed_error=recovered-length,fast_quadrature_magnitude=abs(fast))


def run():
    lengths=[0.,1.5,3.,4.25]
    rows=[measure(l,20,s) for s in ("P","Q","point") for l in lengths]
    rows += [measure(4.,18,"P",purpose="matched_fast"),
             measure(3.,20,"P",2.,purpose="probe_dependent_wait"),
             measure(9.,20,"P",purpose="outside_phase_range")]
    save(rows)
    common=[r for r in rows if r["purpose"]=="common"]
    require(all(abs(r["signed_error"])<1e-10 for r in common),"in-range error")
    held=next(r for r in common if r["law"]=="P" and r["length"]==3.)
    plot([0,1], {"L=3, dwell 20":[held["fast_x_per_launch"],held["slow_x_per_launch"]],
        "L=4, dwell 18":[rows[-3]["fast_x_per_launch"],rows[-3]["slow_x_per_launch"]],
        "L=3, biased slow probe":[rows[-2]["fast_x_per_launch"],rows[-2]["slow_x_per_launch"]]},
        "Probe setting (0 = fast, 1 = slow)","X quadrature per original launch",
        "A differential wait imitates the longer fixture at both settings")
    pair=rows[-3]
    require(abs(pair["inferred_length"]-held["inferred_length"]-1)<1e-10 and
        all(abs(pair[k]-held[k])<1e-12 for k in ("fast_x_per_launch","fast_y_per_launch")),"matched fast pair")
    require(abs(rows[-2]["signed_error"]-1)<1e-10 and abs(rows[-1]["signed_error"])>10,"wait and alias counterexamples")


if __name__=="__main__":
    run()
