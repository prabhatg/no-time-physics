# Does a clock spectrum predict motion on a second instrument?

[Model](model.md) · [Flight code and data](flight.py) · [Output](flight.log) · [Separate mass and force audit](mass.md)

## A direct spatial reading

Here distances are imaged **micrometres** in a semiconductor wire. [Wertz et al., Fig. 1, p. 2](https://arxiv.org/pdf/1210.1079#page=2) measured polariton packet trajectories after expulsion from a pumped reservoir. The authors set the kinetic energy to approximately 1.5 meV for panels b–d. They assign 1.8 μm/ps to the +3 meV trace in the text. The figure's six visible green markers in panel e do not include a clear positive-detuning point. I take all six, plus that text value. The green centers and axis ticks are in the script from a 1224 × 1584 page image. The figure's dashed line is a visual guide and supplies no observations. I do not also score nominal −10 and 0 meV traces as extra independent data. The article refers to [the earlier sample description](https://arxiv.org/pdf/1004.4084#page=3), reporting a 15 meV Rabi splitting. I use this scale conditionally. The paper does not supply individual kinetic energies and covariances for all the plotted points. The common energy and common bare photon curvature are assumptions.

## Fixed-energy propagation

Put X=0, let d be the detuning at rest, and add bare kinetic energy $t=P^2/(2m_C)$ to the mobile mode. Treat the material mode as flat. Write $E(d)$ for the lower root and $p(d)=E'(d)$. Solve $E(d+t)-E(d)=K$ for K=1.5 meV. The packet speed is $p(d+t)\sqrt{2t/m_C}$. Small-K extrapolation would instead use $\sqrt{2K p(d)/m_C}$. At finite K for Q, writing $x=-E(d)$ gives $t=K(2x+d-K)/(x-K)$ when $0<K<x$. Check this against 70 bisections. The same scalar inversion for the finite event model uses the branch in [the theory](model.md). The two near-zero markers give 2.38 μm/ps for calibration of one speed scale in each model. No other measured speed fixes a parameter. All models here are retrospective checks, with the finite event rule introduced in follow-up.

| Detuning, meV | Read speed | Q low energy | Q finite energy | Finite event | H shape only |
|---:|---:|---:|---:|---:|---:|
| −14.46 | 4.293 | 3.098 | 3.660 | 3.350 | 4.303 |
| −7.03 | 3.493 | 2.841 | 3.214 | 2.983 | 3.137 |
| −3.05 | 3.000 | 2.606 | 2.790 | 2.666 | 2.660 |
| −3.05 | 2.693 | 2.606 | 2.790 | 2.666 | 2.660 |
| ≈0 | 2.507, 2.253 | 2.380 | 2.380 | 2.380 | 2.380 |
| +3, text | 1.800 | 2.134 | 1.944 | 2.094 | 2.176 |
| RMS on five transfer points | | .653 | .333 | .520 | .278 |

**Why the last column is deceptive.** It freely renormalizes the heavy-material, parabolic approximation to H by its zero-detuning speed. At equal mixing it would require $m_X$ at most $4K/v_0^2$, about $1.86\times10^{-4}m_e$. With the independent conservative scale $m_X\ge.01m_e$, the speed would be at most .325 μm/ps near resonance under this parabolic assumption, and at most .588 anywhere in the table. H's shape can look good after discarding the physical scale it was supposed to predict. The [low-momentum mass](mass.md) is the better test. No unique extension of H to large momentum follows from a single curvature.

Finite-energy Q misses the fastest observation by .634 μm/ps. At each of 6, 7.5 and 9 meV for g, K=1, 1.5 and 2 meV, vary the calibration by ±.054 μm/ps and the plotted detuning by ±.37 meV (about two pixels). At the most negative point Q spans 3.20–4.61 on this grid, the event variant 3.01–3.95, versus 4.29 observed. These are sampled sensitivities. They are not confidence bands. The ±.054 stress does not cover the physical spread of the two calibration markers. The +3 datum stays fixed in detuning. The missing dispersion, preparation and fit uncertainties preclude significance, odds or achieved power. Repeating a fixed calibration at the most negative point would need about .084 μm/ps combined standard error for 90% Gaussian design power at .05/3 between the two nominal finite predictions. A direct gap measurement with resonant splitting 15 meV and detuning +15 meV would need at most .330 meV error to distinguish 20 from 21.213 meV at the same power, including calibration uncertainty. This is the preferred test.

## Why a measured expansion can differ from a velocity

[An organic-cavity experiment, Fig. 2 and accompanying text](https://doi.org/10.1002/advs.202105569) gives fitted expansion velocities .12 ± .01, .36 ± .10, .55 ± .04 and .65 ± .20 μm/ps across four mirror designs with comparable splittings near 120 meV. The ratio of endpoint means is 5.42 while the predicted branch gradients changed little. The endpoint difference is 2.65 working errors if independent, with no full covariance. Their broadband excitation, coherence loss and localized populations make this a distinct observable. [Pump–probe simulations](https://arxiv.org/abs/2504.15501) show how a slow rms signal can coexist with a faster peak. [A later perovskite experiment, Fig. 4](https://arxiv.org/pdf/2512.23955#page=8) explicitly rescales calculated velocities by .1 for display. Its spots expand in the presence of disorder, interactions and relaxation. The test here must track the same mode and distinguish a packet center, a peak, rms expansion and a first arrival. None of these experiments derives its camera clock or microscope scale from the excitations.
