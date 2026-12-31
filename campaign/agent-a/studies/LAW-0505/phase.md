# Can the compact exchange actually carry light?

[Independent global bound](flux.md) · [Exact neutral transfer](clock.md) · [Controls](control.py) · [Output](control.log) · [Protocol extension](supplement.md)

The answer depends on what is kept fixed. A determinant maximum is a statement about a single configuration. A thermodynamic Coulomb phase requires a statement about a measure over configurations. A pole computed by expanding about the maximum is conditional until that distinction is addressed.

## What survives exact phase integration

In the pure measure with no matter fields and no plaquette action, each simple Wilson loop that leaves nonzero oriented flux on an edge integrates to zero. This reproduces the relevant pure-gauge limit in [Agent B's review](https://github.com/prabhatg/no-time-physics/pull/1070). With dynamical matter, hopping paths can cancel the test loop edge by edge. Thus that pure-gauge result alone cannot decide the phase at positive N. Equally, a nonzero loop can come from local screening. A single plaquette expectation or apparent string breaking is insufficient.

Here is a finite-N obstruction to replacing the ensemble by the most probable field. Condition on all links except one. Each determinant contains the selected link and its inverse at most once in each direction. Because the determinant is real and nonnegative, its dependence is $A(1+b\cos(\theta-\theta_0))$ with $0\le b\le1$, apart from null conditioning sets. The conditional density is its Nth power. The mean cosine is increasing in b. Its derivative is N times the covariance of $\cos\theta$ with $\cos\theta/(1+b\cos\theta)$ in the centered distribution, nonnegative by monotonicity. At $b=1$ the first harmonic divided by the zeroth is $\binom{2N}{N+1}/\binom{2N}N=N/(N+1)$. Therefore for every elementary oriented face,

$$
\left|\langle U_\square\rangle\right|\le \frac N{N+1},
\qquad \langle 1-\operatorname{Re}U_\square\rangle\ge \frac1{N+1}.
$$

The result holds at every positive mass and by continuity at zero on finite volumes with nonzero normalization. At N=3 the floor is 1/4, even though the maximizing field has zero defect. This is a microscopic bound. A small effective infrared charge can coexist with substantial cutoff-scale fluctuations. The estimate neither proves confinement nor validates a Gaussian extrapolation to N=3.

The independent [flux argument](flux.md) gives a positive action penalty for nonzero curl and for magnetic defects. At fixed m and large N mean defect density concentrates. Uniformity of that estimate as the mass shrinks is inadequate. Even a small density does not by itself control the length distribution of monopole loops. This is precisely the gap between the two statements.

## A controlled limit that does induce an ordinary gauge theory

Write $D=mI+K$ and first keep a finite even lattice with side at least six. Since $\|K\|\le4$, the hopping expansion converges for $m>4$. Odd traces vanish. The quadratic term is independent of phases. At fourth order, each square contributes eight oriented paths including their starting corners. The staggered signs give a minus sign. With hop magnitude 1/2 the gauge-dependent part of $\operatorname{Tr}K^4$ is $-\tfrac12\sum_\square\operatorname{Re} U_\square$. It follows that

$$N\log\det D=\mathrm{constant}
+\frac{N}{8m^4}\sum_\square\operatorname{Re}U_\square+O(NV/m^6).$$

At fixed volume send $m,N\to\infty$ with $N/(8m^4)\to\beta$. The normalized measure converges to the Wilson measure by the uniform remainder bound. Now take the thermodynamic limit. Published [finite-size lattice results](https://arxiv.org/pdf/hep-lat/0210010#page=2) place the transition near $\beta=1.01113$ for this pure compact U(1) action, giving a limiting scale **$N/m^4\simeq8.089$**. The protocol forecast about 8 from prior knowledge of an order-one Wilson threshold. The numerical calibration comes from the published pure-gauge system. No light-flavor transition was measured here.

The check on $6^4$ uses a deterministic random field, seed 505, and a reference field. The determinant difference divided by the leading plaquette prediction is .95073, .98726 and .99679 at masses 10, 20 and 40 respectively. This meets the 2% gate at 40. A fixed-N heavy limit instead returns the independent Haar measure. The many-heavy-flavor limit has a controlled route to a known Coulomb regime but decouples the very light charges the proposal needs. The estimate must not be extrapolated to the electron gap. The small-gap critical N remains undetermined.

## The physical test that is still missing

At a fixed light mass, vary N and the spatial size separately. Measure correlated gauge-invariant transverse fluxes with nonzero momentum, charge-pair energy from dressed sources, and defect winding probabilities. In a Coulomb phase one expects two transverse branches with gap scaling to zero and finite properly normalized response, a power-law field of a test charge and evidence against screening by a mass gap. A fit to a screened alternative over the same sizes, including contact and perimeter terms, is essential. An isolated net charge on a closed periodic box is forbidden by Gauss' law. A neutral pair or compensating boundary must be supplied. A massless gauge potential in a fixed gauge and a single short-range linear fit do not pass the gate. Massless photons also complicate a literal one-particle pole for charged states, so threshold and dressing must be specified.

## Velocity and burst controls

For an equal-axis, deconfined, near-free electron identification, the low-energy dimension-four mismatch vanishes up to the stated tiny mass correction. At 104.5 GeV the quadratic matter correction for Planck hopping is of order $7.3\times10^{-35}$, far below the kinematic allowance $1.20\times10^{-11}$ used with the [LEP result](https://arxiv.org/pdf/0904.2031#page=3). The altered clock model with $a=2$ misses the bound by over $2\times10^8$ under the same physical identification. Even a relative magnetic reduction of $10^{-10}$ at fixed electric response gives a wave deficit of $5\times10^{-11}$. Zero mismatch is also the standard timed prediction.

The leading axis correction [computed here](cone.md) has group deficit $3|\gamma|(E/E_P)^2$. If extrapolated to high energies with unchanged coefficient, its equivalent scale is $E_P/\sqrt{2|\gamma|}\simeq2.01\times10^{19}$ GeV. This exceeds the [quoted subluminal GRB 221009A lower limit](https://arxiv.org/pdf/2506.20136#page=4) by a factor of $2.92\times10^7$. This is a sensitivity estimate. The coefficient was derived at zero probe momentum at fixed gap. No full high-energy propagation or source model has been fitted.

The symmetric kinetic term and the axis curvature give the same phase to both transverse polarizations. The model supplies no parity-odd helicity rotation. Using [Wei et al., Table 1](https://arxiv.org/pdf/2503.18277#page=5), all five rounded intervals include zero as tabulated in [0504](../LAW-0504/scores.log). With common source and detector parameters the likelihood ratio for a test of differential circular rotation alone is identically one against ordinary propagation. Its power equals its size (.025 here). This is not a general absence of every possible anisotropic effect away from an axis.

The previous [beam exclusion](../LAW-0504/beam.md) exceeds $3\times10^{11}$ for real positive-energy pairs. The [continuous-time exchange](../LAW-0504/model.md) misses LEP by $4.0\times10^8$ in its fixed state or at least $3.7\times10^6$ with the specified charge-calibrated floor. The new isotropic cutoff changes the microscopic theory. It does not reverse either earlier result.
