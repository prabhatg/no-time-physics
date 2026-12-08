# T60 · How much of a local excitation occupies a zero mode?

On 21 sites, changing the hopping ratio from 0.55 to 1 to 1.35 changed the zero-mode spectral weight at the left endpoint from 0.697501 to 0.090909 to 0.001118. The energy stayed zero to numerical precision.

## What was tested

Prepare the left endpoint of a 2M+1-site bipartite chain and spectrally select the zero-energy component. Vary dimerization r=a/b. Zero-mode amplitudes on even sites follow (−r)^j. Its endpoint spectral weight is the reciprocal of sum(r^(2j), j=0..M). A uniform zero mode on the occupied sublattice predicts 1/(M+1) for every r.

The separate forecast and simulated instrument agreed on 9 of 9 frozen cases within 1e-10 probability. The maximum absolute error was 1.78e-15. The largest rival discrepancy was 0.606592 on case 7, where the instrument read 0.697501 and the competing rule gave 0.0909091. These are deterministic model comparisons. This is spectral weight, not survival probability at arbitrary time. Open ends, chiral symmetry and spectral resolution are assumed.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
