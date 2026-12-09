"""Floating-node electronic heat versus the full-channel rival. No digitized points."""
import itertools
import json
import math
from pathlib import Path

from scipy.constants import Boltzmann as KB, Planck as H, elementary_charge as E
from scipy.optimize import brentq
from scipy.special import digamma

BASE = 8.1
EC = 300.  # E_C / k_B, in mK
NOMINAL_PHONON = 3.9e-8
CHANNELS = {2:(1,1,0), 3:(1,1,1), 4:(1,1,2), 5:(1,2,2)}
X_PER_PT = 400.0 / (462.180 - 339.275)
P_PER_PT = 1.0 / (215.191 - 60.494)
SIGMA_NOISE = 5e-32  # A^2 / Hz; resolution benchmark, not per-point errors.
Y_DIGIT = 0.60 * P_PER_PT
X_DIGIT = 0.60 * X_PER_PT
CERT = ("floating", "independent")


def noise_scale(n):
    n1, n2, n3 = CHANNELS[n]
    gs = E**2 / H / (1/n2 + 1/(n1 + n3))
    return SIGMA_NOISE / (2 * gs * KB) * 1000  # mK


def crossover_i(argument):
    return .5 * (math.log(argument/(2*math.pi)) - math.pi/argument - digamma(argument/(2*math.pi)))


def power(model, n, hot, base=BASE, ec=EC, phonon=NOMINAL_PHONON):
    """Return femtowatts; all temperatures and ec/k_B in millikelvin."""
    hot_k, base_k, ec_k = hot*1e-3, base*1e-3, ec*1e-3
    one_channel = math.pi**2 * KB**2 /(6*H) * (hot_k**2 - base_k**2)
    electronic = n*one_channel
    if model == "floating":
        k = n*ec_k/math.pi
        electronic += k**2 * KB**2 / H * (crossover_i(k/base_k) - crossover_i(k/hot_k))
    elif model != "independent":
        raise ValueError(model)
    return (electronic + phonon*(hot_k**5.85 - base_k**5.85)) * 1e15


def invert(model,n,p):
    return brentq(lambda hot: power(model,n,hot) - p, BASE, 250.0)


def hot_from_x(x):
    return math.sqrt(BASE**2+x)


def envelope(model, n, x, gain_frac=.01):
    """Conservative per-coordinate intervals, sharing true calibration across the sample."""
    deltas = [math.sqrt(BASE**2 + (x + dx)) - BASE for dx in (-X_DIGIT, X_DIGIT)]
    bounds = []
    for i, sign in enumerate((-1.,1.)):
        # d = observed excess temperature; relative offset + readout-resolution benchmark.
        d = deltas[i]*(1+sign*gain_frac) + sign*3.5*noise_scale(n)
        base = BASE + sign*1.0
        # All model powers are increasing with base at fixed positive delta and with phonon amplitude;
        # the finite-charging power decreases with ec. Retain both ec endpoints.
        for ec in (250.,350.):
            q = power(model,n,base+d,base,ec,(1+sign)*NOMINAL_PHONON)
            bounds.append(q*(1+sign*.02) + sign*Y_DIGIT)
    return [min(bounds), max(bounds)]


def forecast_rows(x):
    rows = {}
    for n in CHANNELS:
        rows[n] = {model: {"P_fW": power(model,n,hot_from_x(x)), "P_range_fW":envelope(model,n,x)}
                   for model in CERT}
        rows[n]["Tomega_mK_at_P_0p15_fW"] = {model:invert(model,n,.15) for model in CERT}
    return rows


def main():
    prediction = {"format":"evaluated functions of the published abscissa; illustrative anchors",
                  "coordinates_mK2":[120,180,240],
                  "forecasts":{x:forecast_rows(x) for x in (120,180,240)},
                  "precautions":"Sensitivity intervals, not an experimental confidence distribution. See protocol."}
    Path("forecast.json").write_text(json.dumps(prediction, indent=2) + "\n")


if __name__ == "__main__":
    main()
