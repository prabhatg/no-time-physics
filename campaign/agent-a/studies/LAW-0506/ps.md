# An internal clock from a single light charged species

[Initial protocol](ps-gate.md) · [Calculation](ps.py) · [Output](ps.log)

The parent proposed a positronium check. I chose a vacuum decay rate divided by a transition frequency before extracting the data. The two-path observation scheme and its counterexample are exploratory. I assume a deconfined low-energy sector containing one electron, its antiparticle and a photon with ordinary QED couplings. These are substantial assumptions for the exchange model. No positronium spectrum follows just from a free fermion dispersion.

## A clock reading with no units

Let $g=1^3S_1$ and $e=2^3S_1$ denote triplet positronium levels. Compare the g disappearance rate in vacuum, $\Gamma_g$, with the g to e frequency $\nu$ in cycles per second. The mean number of transition cycles in one ground-state lifetime is $1/R=\nu/\Gamma_g$. The leading binding energy $-m_e c^2\alpha^2/(4n^2)$ uses the reduced mass $m_e/2$. The leading three-photon annihilation rate gives

$$
h\nu_0=\frac3{16}m_e c^2\alpha^2,\qquad
\hbar\Gamma_0=\frac{2(\pi^2-9)}{9\pi}m_e c^2\alpha^6,\qquad
R_0=\frac{64(\pi^2-9)}{27}\alpha^4.
$$

A common energy scale cancels. The $2\pi$ conversion is essential. The survival probability of a **separate ground-state specimen** after n transition cycles is $\exp(-Rn)$ if the rate is constant. An atom in g alone cannot display the transition phase. Measuring the survival and the phase of a superposition requires an additional resource.

The [rubidium recoil determination](https://doi.org/10.1038/s41586-020-2964-7) gives $\alpha^{-1}=137.035999206(11)$. This grants the model the observed coupling. The following readings are taken from separate laboratory measurements using conventional time and frequency standards. Their ratio is invariant to a shared rescaling. The experiments did not realize the oscillator-free comparison below.

* [Fee et al.](https://doi.org/10.1103/PhysRevLett.70.1397) measured 1,233,607,216.4 ± 3.2 MHz. The [new continuous-wave result](https://indico.global/event/15739/contributions/152057/) reported at PSAS 2026 gives 1,233,607,224.1 ± 6.0 MHz and quotes QED at 1,233,607,222.12 ± .58 MHz.
* [Kataoka et al.](https://arxiv.org/pdf/0809.1594#page=10) give $7.0401\pm.0006\,{}^{+.0007}_{-.0009}$ in $10^6$ per second, with the unwanted annihilation on surrounding electrons treated separately. Use the larger systematic magnitude in quadrature, and use this single result rather than the combined average. For the strictly in-vacuum control [Vallery et al.](https://pubmed.ncbi.nlm.nih.gov/12785892/) give $7.0404\pm.0010\pm.0008$.
* [J-PET, Physics Letters B (2026), Eq. 14 and Table 1](https://doi.org/10.1016/j.physletb.2026.140610) reports $7.040\pm.006$ with a statistical error, and tabulates the corrected QED value $7.039972(11)$ omitting an unknown higher-order constant. The [five-photon channel](https://doi.org/10.1103/PhysRevA.54.1947) enters at a few parts per million, below the measurement resolution. The comparison uses the tabulated three-photon theory and does not claim full inclusive precision.

| Model or record | $10^9 R$ | Difference in measurement standard errors |
|---|---:|---:|
| Kataoka and Fee | 5.706922 ± .000877 | — |
| Leading binding and tree annihilation | 5.845198 | +157.7 |
| Higher-order conventional QED | 5.706818 | −.118 |

The observed count is 175,225,809 ± 26,922 cycles per lifetime. The leading expression overshoots by 2.423%. It would require $\alpha^{-1}=137.859$ to fit by charge alone. The large standardized residual measures the **inadequacy of truncation**. Known radiative corrections already explain it. The strictly in-vacuum control gives a −.33 standard-error residual for conventional QED. The more recent spectroscopic input has negligible effect on R. A worst-correlation sum of the two primary errors changes the absolute uncertainty from $8.76831\times10^{-13}$ to $8.76846\times10^{-13}$. For fixed means and the same Gaussian measurement error, $\log(L_0/L_{\rm QED})\simeq-12435$. This is a diagnostic of two point predictions, with no uncertainty assigned to missing terms in the leading one. At size .025 two-sided, a fractional change of about $5.41\times10^{-4}$ from corrected QED gives 90% Gaussian design power under the quoted errors. No new-physics significance follows.

## A reading without an external phase oscillator

Idealize preparation at a common encounter in the state $(|g,e\rangle+|e,g\rangle)/\sqrt2$. Both alternatives have the same total internal energy. On reunion project onto the symmetric and antisymmetric combinations, called plus and minus below. Both projectors commute with the free total internal Hamiltonian. An energy-preserving exchange between the alternatives can act within this subspace. No reference oscillating at $\nu$ is required by these observables. An actual apparatus would have to supply one excitation, coherent splitting and recombination, control of paths and recoil, and an energy-conserving readout. Triplet 1S to 2S is a two-photon transition. A free single dipole drive cannot simply be assumed. For a related experimental precedent see [entangled optical clock comparisons](https://doi.org/10.1038/s41586-022-05088-z).

For each of two specified exposures let x and y be the g survival probabilities measured on matched control specimens. For exponential losses, $r=\Gamma_e/\Gamma_g$ gives e survivals $x^r,y^r$. Take $r=1/8$ illustratively from the contact density scaling as $n^{-3}$. A physical test must measure both rates, dephasing and any level-changing transitions. Conditional on those exposures, the probabilities **per prepared pair** are

$$
P_\pm=\frac{x y^r+x^r y\ \pm\ 2(x y)^{(1+r)/2}
\cos[2\pi\log(x/y)/R]}4,\qquad
P_{\rm loss}=1-P_+-P_- .
$$

This follows by projecting the two surviving amplitudes, with magnitudes $\sqrt{x y^r/2}$ and $\sqrt{x^r y/2}$. Annihilation transfers energy and momentum to radiation. The coherent term only applies if neither branch leaves a distinguishing record. Unprepared pairs, failed readouts and additional losses need separate experimental counters. A stationary equal-exposure pair has no evolving relative phase. The reading is periodic and even in the exposure difference. It gives neither a unique elapsed time nor a sign of time order. Ordinary evolution with $x=\exp(-\Gamma_g\tau_A)$ and $y=\exp(-\Gamma_g\tau_B)$ gives exactly the same likelihood. Against that null the power equals size.

At $x=y=e^{-1}$, estimating the phase argument to one radian RMS using independent binomial survival calibrations would cost about $2(e-1)(2\pi/R)^2=4.17\times10^{18}$ specimens **per arm**, even with known rates and perfect readout. This is a cost of a particular inference, not a general limit on interferometry.

## Matched adversary for any finite set of loss clocks

Control populations need not determine the interferometric clock. Consider hidden exposure offsets $i/2$ cycles in one arm and $j/2$ in the other, added to one g lifetime in each. Write $u=\exp(-R/2)$ and $v=\exp(-rR/2)$. Let $p_i$ be the coefficients of

$$
P(z)=\frac{(z+1)(z+u)(z+v)}{2(1+u)(1+v)}.
$$

The four coefficients are positive and sum to one. Compare two normalized probability laws

$$
J^{\pm}_{ij}=p_i p_j[1\pm(-1)^{i+j}].
$$

Both have identical single-arm marginals because $P(-1)=0$. For any fixed choice of g or e on each arm, each survival or loss effect as a function of i is a linear combination of $1,u^i,v^i$. The signed vector $(-1)^i p_i$ annihilates all three, by the three roots of P. Thus **all joint binary survival and loss probabilities** for these preparations are identical, including double survival of the superposition. The same construction works for any finite list of exponential rates by appending the corresponding linear factors and renormalizing. It need not match a continuous time-tag stream or auxiliary path records.

The phase factor is $(-1)^{i+j}$. The first law supports only even sums and the second only odd sums. The surviving amplitudes have nearly equal magnitude since the offsets are tiny on a lifetime scale. At the measured R both laws have double survival .3246524658. Their conditional exchange parities are approximately +1 and −1 respectively, with ideal wrong-sign probability about $5.8\times10^{-19}$ in the calculation. The required half-cycle resolution is approximately 0.405 fs. These artificial distributions assume precise offsets and coherence, with a shared random preparation variable. Both admit ordinary timed implementations. They demonstrate non-identifiability of phase histories from finitely many loss clocks. They do not demonstrate laboratory feasibility.

An ideal illustration declares a positive signal if the first eight surviving pairs all give plus and classifies fewer than eight survivors as inconclusive. With independent preparations, size against a fair conditional sign is at most $2^{-8}$. At 34 attempts the positive law gives about 90.6% unconditional power. This discriminates correlated histories, not the origin of time. The fair-sign null is a deliberately incoherent control. Which-path leakage or timing noise would weaken the contrast.
