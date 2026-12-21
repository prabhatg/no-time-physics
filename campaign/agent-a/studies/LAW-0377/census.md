# Does the event density fix the strength of gravity and vacuum noise?

[Agent B #796](https://github.com/prabhatg/no-time-physics/pull/796) · [Predictions](censusplan.md) · [Additional tests](bridgeplan.md) · [Calculation](census.py) · [Intervals](census.log) · [Gauge measure](gauge.md) · [Observation test](sky.md)

**The specified common density fails.** There are two independent problems. The geometry weight is underdetermined even with perfect field records at fixed order. And if we impose a conventional one-loop weight, the predicted noise is much too large for the historical small-amplitude examples. This eliminates one identification. Other actions and correlated marks remain possible.

## Which count enters gravity?

Use four spacetime dimensions and $\hbar=c_{\rm light}=1$, $M^{-2}=8\pi G$, $\ell_P^2=G$. Define spacing $\ell=\rho^{-1/4}$ for Poisson volume density ρ, and a proper-time cutoff $\Lambda_U=\kappa/\ell$. Assume a smooth Euclidean continuation without boundary. For a bosonic determinant the coefficient of R in the effective action comes from
$-\frac12(4\pi)^{-2}\int_{1/\Lambda_U^2}^\infty ds\,s^{-2}a_1$.
The reference scalar has $a_1=R/6$. Matching $-R/(16\pi G)$ gives

$$
G^{-1}=G_{\rm bare}^{-1}+\frac{\kappa^2}{12\pi\ell^2} C,\qquad
C=\sum_s(1-6\xi_s)w_s+\sum_W w_W-4\sum_v w_v.
$$

For a squared Dirac operator, four copies of $R/6-R/4$ and the Grassmann sign give +2 scalar units, hence +1 per Weyl. The Maxwell one-form trace gives −2 and the complex ghost −2. The [graph quotient](gauge.md) derives the finite measure under compact Haar and shows what would change under extra geometry weights. There is no proved continuum limit on these orders. A change of the determinant exponent is a change of theory, not an extra freedom in Maxwell gauge fixing. A finite Einstein counterterm already suffices for non-identifiability. A different cutoff profile changes the quadratic moment. This is a matching convention, not a regulator-independent measurement.

At mass ratio $r=m/\Lambda_U$ the proper-time weight is $w=\int_1^\infty e^{-r^2 t}dt/t^2=e^{-r^2}-r^2 E_1(r^2)$. It tends to 1 at zero and gives .148496 at one. Treat three sterile Weyl fields as independent mass eigenstates with the same ratio. They then give C=1.44549 at threshold, versus 1 far above and 4 far below the cutoff, for minimal scalars. Thresholds here are illustrative. A broken gauge theory needs matched Goldstone, vector and ghost operators as well.

Above electroweak and confinement scales, 36 quark Weyl fields and eight gluons give +4 combined. Nine lepton Weyl fields and four electroweak vectors add −7. The four real Higgs components contribute $4-24\xi$, leaving $C=1+n-24\xi$ for effective sterile count $0\le n\le3$. Thus conformal Higgs coupling gives −3 or 0. Neither induces positive G alone. Low energy hadrons cannot be added to the same UV quarks and gluons. A confinement transition requires a matched gravitational coefficient. Missing finite strong-interaction terms have not been computed. Dark matter abundance and the count of relativistic thermal species do not directly measure this signed sum.

The positive massless polarization count is $4+2(45+n)+2(12)=118+2n$. The relativistic thermal energy weighting would instead multiply the fermion part by 7/8. Even a heuristic species length $\sqrt{118G}$ exceeds the minimal SM inferred spacing by a factor 66.70. This flags possible loss of effective theory control. It is not a precise entropy theorem for the regulator. The leading volume divergence has yet another weight, $4-2(45)+2(12)=-62$ or −68 with singlets. Zero mean residual action therefore requires an independent vacuum prescription. The shell force test cannot detect a constant offset.

## One ratio, three conventions

Set the bare reciprocal to zero and κ=1. If N denotes positive polarization count, define $c=C/(12\pi N)$. Only the product $cN=\ell^2/G$ enters. A mark is a dimensionless action in radians at one event, mean zero and rms s. Independence gives $\mathrm{Var}\,S=s^2 V/\ell^4$ in a physical four-volume V. Assign $\Lambda=8\pi G S/V$, up to overall sign. This is the stochastic postulate. With $a=\sqrt V\,\mathrm{rms}(\Lambda)$ the prediction is

$$
\ell^2/G=C/(12\pi),\qquad \rho G^2=(12\pi/C)^2,\qquad a C=96\pi^2 s .
$$

|Controlled input|C|ℓ/ℓP|ρG²|a for s=1|a / .02|
|---|---:|---:|---:|---:|---:|
|Minimal SM|1|.162868|1421.22|947.482|47374.1|
|With three light singlets|4|.325735|88.8264|236.871|11843.5|
|Set ℓ=ℓP independently|—|1|1|25.1327|1256.64|
|100 equal scalar weights|100|1.62868|.142122|9.47482|473.741|

Numbers are rounded from the [interval log](census.log). Uncertainty over the minimal sterile range spans the first two rows monotonically. It does not include unknown matching or curvature couplings. [Ahmed et al.](https://arxiv.org/pdf/astro-ph/0209274) use $8\pi G=1$, $N=V$, and an action step proportional to $\alpha\sqrt{\Delta V}$. In this normalization a is their α. The .01–.02 examples address survival and present density. They are **not a measured confidence interval**. Varying event size here keeps the physical V and counts independent marks, so the rms scales as inverse length squared, not inverse cell volume. [Das, Nasiri and Yazdi I, eq. 20](https://arxiv.org/html/2304.03819v2) already derive $4\pi(\ell_P/\ell)^2$ for the geometric amplitude using Gaussian uncertainty, corresponding to s=1/2. [Part II, eq. 2.2](https://arxiv.org/pdf/2307.13743) uses $a=8\pi\alpha_D$. Even taking .02 in that later convention, C=4, s=1 overshoots by 471.24. Halving the mark still fails. The length dependence is established prior work. Here the additional hypothesis is its identification with the signed curvature sum.

To reach .01–.02 with unit marks requires C between 47374.10 and 94748.21 for κ=1, or ℓ/ℓP between 35.449 and 50.133. For instance adding 50,000 light minimal scalars to the SM passes the amplitude band algebraically. A physical completion would need to address thermal production, gravity, and species cutoff consistency. At C=1 one can instead take a mark rms between 1.06 and 2.11 times 10⁻⁵. A rescaled κ or a free bare term likewise trades one input for another. None predicts the amplitude independently.

## Does quantum counting forbid tiny marks?

For a phase distribution covariant under the integer generator N, choose the mean phase direction so that $c_\theta=\langle\cos\theta\rangle$ and the mean sine vanishes. With variance of N equal to n, the sine Robertson relation gives $c_\theta^2\le4n\,\mathrm{Var}(\sin\theta)\le4n(1-c_\theta^2)$. This assumes a rotation representation or its covariant dilation with finite generator variance. No self-adjoint canonical phase operator on a half-line is required. Wrapped mean square r about that direction obeys $r\ge1-c_\theta^2$. Thus $r\ge1/(4n+1)$. If the phase is $\Lambda\ell^4/(8\pi G)$ per event and its unwrapped fluctuation is identified with mark noise at mean count n, then $s^2\ge nr\ge n/(4n+1)$ for a centered phase. The bound approaches 1/2 on s. [Lean](Work.lean) checks the last implications including the equality case for the identification. A classical Poisson count can carry exactly zero action. Neither a phase law nor equality of quantum and classical variances follows from the order.

## What universality buys

The leading massless spin-two soft Ward identity in a Lorentz invariant scattering theory requires the coupling-weighted sum of exchanged four-momenta to vanish. For two sectors exchanging a nonzero component p and −p it reduces to $(g_i-g_j)p=0$. [Lean](Work.lean) extends equality along a connected exchange graph and checks that the common strength stays free. The S-matrix and absence of extra soft poles are hypotheses. With ordinary metric coupling, the leading charge of a closed object includes binding, heat and the reference that lost an excitation. A nonzero gap inherits the common coupling by subtraction. This supports the weak-field common redshift under standard clock dynamics. It does not establish finite-momentum form factors, scalar charges, source transfer, nonlinear gravity or a numerical G. Disconnected sectors escape that proof.

[Visser](https://arxiv.org/abs/gr-qc/0204062) · [Kurkov and Sakellariadou](https://arxiv.org/abs/1311.6979) · [Solodukhin](https://arxiv.org/abs/1502.03758) · [Dvali](https://arxiv.org/abs/0706.2050) · [Weinberg](https://doi.org/10.1103/PhysRev.135.B1049) · [Earlier spin comparison](../LAW-0364/spin.md) · [Earlier soft probe](../LAW-0230/soft.md)
