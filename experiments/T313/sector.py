"""Cyclically driven two-state calorimeter with finite relaxation per contact."""
from functools import lru_cache
from math import exp, log1p, log
import numpy as np
from scipy.linalg import expm

TITLE = "Work, heat and relaxation of a driven two-level thermometer"
MODEL = (
    "A passive two-level thermometer starts in Gibbs equilibrium with gap g0=0.60 "
    "in energy units and one bath at inverse temperature beta=1.30. Before each local coupling "
    "its externally controlled gap jumps to g=0.60+1.15n from the incoming site's occupation n. "
    "At fixed gap it relaxes toward f=1/(1+exp(beta*g)) for integrated rate "
    "k=0.35+0.55s, with s the swap flag. Rates up and down are k*f and k*(1-f) per contact "
    "exposure. A final isolated quench restores g0; the final population is read before further "
    "bath relaxation. Work into the probe is the sum of occupied-state gap jumps, including "
    "the final quench. Heat into the probe is the sum of g times the occupation change during "
    "each relaxation. Temperature, gaps, detailed balance, rate exposures, equilibrium preparation, "
    "quench work and a passive probe with external work source are prescribed. The underlying specimen "
    "conserves its own excitation; it encodes the gap schedule and supplies no measured heat. "
    "The observed heat, work and final excitation are conditional expectations over stochastic "
    "thermometer histories given each guide history. Entropy production is the final minus initial "
    "binary population entropy minus beta times mean absorbed heat. The fifth channel tests "
    "the cyclic Jarzynski residual <exp(-beta W)>-1, evaluated with exponential weights on the "
    "thermometer histories, including both boundary quenches. The free-energy difference is zero. "
    "Uniform empty exposures leave the Gibbs population unchanged, and a nontrivial cycle can "
    "dissipate despite the exponential-work identity. Forecasts use scalar exact relaxation and "
    "its two-state weighted update; verification uses exponentiated Markov generators and diagonal "
    "quench matrices. All log quantities use natural logarithms. No microphysical time constant "
    "or physical bath temperature is derived from the carrier."
)
STUDIES = [
    ("Excitation probability of the returned thermometer", "probability",
     "Does occupation count alone predict the population after finite relaxation?"),
    ("Mean work supplied in the closed gap cycle", "energy",
     "Can count-equivalent cycles end with different mean work?"),
    ("Heat absorbed from the bath over the route", "energy",
     "Does a paid local record resolve bath heat and close the mean first-law ledger?"),
    ("Irreversible entropy produced over a route", "nats",
     "Can the count-only record predict entropy production, including the final population entropy?"),
    ("Cyclic exponential-work identity", "dimensionless residual",
     "Does the exponentially weighted work average equal one on each prescribed route?"),
]
BETA = 1.30
BASE = .60

@lru_cache(maxsize=4)
def kernel(n, swap):
    gap = BASE + 1.15*n
    f = 1/(1+exp(BETA*gap))
    up = (.35+.55*swap)*f
    down = (.35+.55*swap)*(1-f)
    return expm(np.array([[-up, down], [up, -down]]))


def entropy(p):
    return -p*log(p)-(1-p)*log1p(-p)


@lru_cache(maxsize=8192)
def cycle(profile, mode):
    initial = 1/(1+exp(BETA*BASE))
    p = initial
    weighted = np.array([1-p,p])
    old = BASE
    work = heat = 0.
    for n, swap in profile:
        gap = BASE + 1.15*n
        jump = gap-old
        work += p*jump
        factor = exp(-BETA*jump)
        if mode:
            mat = kernel(n, swap)
            next_p = (mat @ np.array([1-p,p]))[1]
            weighted = mat @ (np.diag([1.,factor]) @ weighted)
        else:
            f = 1/(1+exp(BETA*gap))
            retained = exp(-(.35+.55*swap))
            next_p = f + (p-f)*retained
            w0, w1 = weighted
            w1 *= factor
            total = w0+w1
            excited = f*total + (w1-f*total)*retained
            weighted = np.array([total-excited, excited])
        heat += gap*(next_p-p)
        p = next_p
        old = gap
    work += p*(BASE-old)
    exponential_work = weighted[0]+weighted[1]*exp(-BETA*(BASE-old))
    production = entropy(p)-entropy(initial)-BETA*heat
    assert abs(BASE*(p-initial)-work-heat)<1e-10
    assert production >= -1e-10
    return tuple(map(float, (p,work,heat,production,exponential_work-1)))


def readings(events, width, mode):
    return cycle(tuple((e[3],e[5]) for e in events), mode)
