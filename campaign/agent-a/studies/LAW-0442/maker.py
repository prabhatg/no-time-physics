"""After unblinding, run python maker.py PSD.npy [blind.npy] [truth.json].

The supplied PSD is one-sided, in strain^2/Hz. The two arrays have axes
(H1, L1) and frequency 0:0.25:350 Hz. No window or lines are injected.
The first output prepends a case axis and uses continuum Fourier units.
"""
from pathlib import Path
import argparse
import json
import numpy as np
import lal
import lalsimulation as lalsim
from scipy.integrate import quad
from scipy.optimize import brentq

SEED = 3522904713489
DF = 0.25
F = np.arange(1401) * DF
# Two source configurations. Keep all source and antenna parameters fixed
# across strengths within each configuration. Noise draws are independent.
SOURCES = [
    (29.5, 0.8, 0.1, 300., (0.79, 0.64), (0.36, 3.21), (9831, 9803)),
    (31.0, 1.0, 0.0, 400., (0.72, 0.69), (2.62, 5.89), (9857, 9831)),
]

def effective_path(dl):
    scale = lal.C_SI / 67400.
    def inv_h(z):
        return 1 / np.sqrt(0.315 * (1 + z)**3 + 0.685)
    z = brentq(lambda t: scale * (1+t) * quad(inv_h, 0, t)[0] - dl, 0, 1)
    return scale * quad(lambda u: np.sqrt(1 + u) * inv_h(u), 0, z)[0]

def clean(src, strength):
    mc, q, chi, dl, gains, phases, ticks = src
    m1 = mc * (1 + q)**0.2 / q**0.6
    m2 = m1 * q
    hp, _ = lalsim.SimInspiralChooseFDWaveform(
        m1 * lal.MSUN_SI, m2 * lal.MSUN_SI, 0., 0., chi, 0., 0., chi,
        dl * 1e6 * lal.PC_SI, 0., 0., 0., 0., 0., DF, 20., 512., 30.,
        lal.CreateDict(), lalsim.IMRPhenomD)
    assert hp.f0 == 0 and hp.deltaF == DF
    X = 0.05759231578366124 * effective_path(dl) / 400 * (F / 100)**1.5
    signal = hp.data.data[:F.size] * np.exp((-1 + 1j) * strength * X)
    times = np.array(ticks) / 4096
    assert np.all(np.abs(times - 2.4) < 0.02) and abs(np.diff(times)[0]) < 0.010
    ant = np.array(gains) * np.exp(1j * np.array(phases))
    return ant[:, None] * signal * np.exp(-2j * np.pi * times[:, None] * F)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('psd', type=Path)
    p.add_argument('output', type=Path, nargs='?', default=Path('blind.npy'))
    p.add_argument('truth', type=Path, nargs='?', default=Path('truth.json'))
    args = p.parse_args()
    psd = np.load(args.psd, allow_pickle=False)
    assert psd.shape == (2, 1401) and np.isfinite(psd).all() and (psd>=0).all()
    sigma = np.sqrt(psd / (4 * DF))
    rng = np.random.default_rng(SEED)
    labels = [(i, a) for i in range(len(SOURCES)) for a in (0, 1, 4)]
    trials = []
    cases = []
    for row, index in enumerate(rng.permutation(len(labels))):
        i, a = labels[index]
        sig = clean(SOURCES[i], a)
        noise = sigma * (rng.normal(size=psd.shape) + 1j * rng.normal(size=psd.shape))
        noise[:, 0] = 0
        trials.append(sig + noise)
        cases.append(dict(index_zero_based=row, source_index=i, multiplier=a))
    arr = np.array(trials, dtype='<c16')
    assert arr.shape == (6, 2, 1401) and np.isfinite(arr).all()
    np.save(args.output, arr, allow_pickle=False)
    args.truth.write_text(json.dumps(dict(seed=SEED, cases=cases), indent=2) + '\n')

if __name__ == '__main__':
    main()
