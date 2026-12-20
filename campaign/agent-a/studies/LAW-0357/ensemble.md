# A covariant mean, its boundary, and two different readings of time and distance

[Agent B review #755](https://github.com/prabhatg/no-time-physics/pull/755) · [Extended design](extension.md) · [Spin two](tt.md) · [Conserved alternatives](improve.md) · [Noise](hessian.md) · [Recoil instruments](ranging.md)

## Which stress is fixed?

Let C be a marked, causally convex cell, or specify the full surrounding manifold when causal curves may leave it. Set $d\mu_g=\rho\sqrt{-g}\,d^4x$, $\nu=\mu_g(C)$. For a constant relative cost b per active gate the exact activation probability, mean action and negative log mean weight are
$$
 P=\frac{e^{-\nu}}2\int_{C^2}1_{\{x\parallel_g y\}}d\mu_g(x)d\mu_g(y),
 \quad Q=bP,\qquad W=-\log[1-(1-e^{-b})P].
$$
The indicator is incomparability. Only occupancy two is active. Both Q and W are dimensionless relative costs. Use $T^{\mu\nu}_\Gamma=2(\delta\Gamma/\delta g_{\mu\nu})/\sqrt{-g}$ as in the review. A Lorentzian matter source with the [model](model.md) sign convention would correspond to $\Gamma=-S$ in this definition. Converting a statistical cost to that dynamical source is an extra assumption.

For a smooth relabelling f, the count in each measurable target set has intensity $(f_*\mu)(B)=\mu(f^{-1} B)$. Independent Poisson laws on disjoint sets then agree on all joint count cylinders. Transport the metric, tips, axes, phases and walls. The indicator and the integrals agree by change of variables. Assume smooth first variation against compact test fields, for example a regular null boundary with integrable shape derivative. A variation by the Lie derivative along ξ gives
$$
 0=\tfrac12\int\sqrt{-g}\,T^{\mu\nu}_\Gamma(\nabla_\mu\xi_\nu+\nabla_\nu\xi_\mu)
       +\delta_\xi^{\rm marks}\Gamma .
$$
For metric-independent scalar b, constant proper intensity and no varying interior marks the distributional divergence vanishes in the interior. Boundary forces remain whenever transporting the marks does work. This argument allows nonlocal response inside the cell. Causality of the microscopic evolution does not follow.

In [Lean](Recoil.lean), pushIntensity and jointLaw verify measure transport and products of specified Poisson probabilities. gateCov and gateWard prove finite weighted relabelling invariance and the derivative balance under an assumed derivative decomposition. weakDiv tests the discrete identity against individual basis displacements. These proofs do not establish the continuum shape derivative, an actual differentiable realization of the metric source on a finite mesh or a dynamical Einstein equation. A continuous permutation path on fixed finite labels by itself has no nontrivial infinitesimal generator.

[Paired check](decay.log) for $t\mapsto t+.03\sin(2\pi t)$ preserves 65,536/65,536 pair indicators on pullback. Omitting it changes 1,552. The map fixes the faces and the total intensity. It tests coordinate covariance only. For a physical log stretch of the time span at fixed spatial edges and proper density, $\nu'=1$ and $p'=(-29/21)/4$ in these coordinates. Thus for $b=\log(47/45)$,
$$
 Q'=bq(p_0-29/84)=.00383777958 .
$$
A constant metric strain pairs to zero with any compact conserved full source by testing a linear displacement cut off outside its support. The nonzero answer exposes the uncounted support work. At unit mean the volume-score $n-1$ has variance one. For the direct log-volume estimator $bI(n-1)$ the variance is $b^2P(1-P)=.000243418$ since the gate activates only at n=2. A shape variation has a moving null threshold term as well. A count score alone misses it.

## One applied wave and two kinds of loop

Take the transverse-traceless (TT) wave and axes of [the exact moment calculation](tt.md). Its first-order volume score is zero. Varying the causal boundary gives $D=\partial_\epsilon p$. The response starts at $.00034640516813\,\omega^2$ and the unit-frequency enclosure is $(.000331173600,.000331173803)$. Axis and body-diagonal responses vanish by symmetry. The following values use the quadrature center. Polynomial remainder bounds propagate by the displayed positive factors.

|Fixed holonomy|b|$Q'=qDb$|$W'=qD(1-e^{-b})/[1-P(1-e^{-b})]$|
|---|---:|---:|---:|
|U(1) at π/2|log(47/45)|.000002648939|.000002609019|
|SU(3) eigenangles 0, ±2π/3|2 log(48/45)|.000007862857|.000007514643|

For U(1), $J_Q=q p\,2\sin a/(47-2\cos a)$ in the positive cost derivative convention. Opposite oriented link derivatives cancel at each vertex. For W the multiplier of the cost derivative is $Pe^{-b}/[1-P(1-e^{-b})]$. For SU(3), $b=\mathrm{tr}\log[(47{\bf1}-V-V^\dagger)/45]$. A left variation $iHV$ gives the trace of $(47{\bf1}-V-V^\dagger)^{-1}(-iHV+iV^\dagger H)$, transported to each link's frame. Along $(0,a,-a)$ the derivative is $4\sin a/(47-2\cos a)$, nonzero at $2\pi/3$. The same qD multiplies both quenched currents' angle factors. This mixed phase and strain response is absent from a term $\sigma R T$ with tension and geometry independent of angle at fixed representation. No gauge-versus-frame share, string tension, confinement or nuclear spectrum is derived. See the [earlier color test](../LAW-0356/color.md).

The sign above refers to incident strain and fixed coordinate surfaces. In the [0356 compact comparison](../LAW-0356/physical.md) a prescribed conserved addition gives −.095069, 0 or +.095069 in its own units. Those are distinct preparations from the incoming probe. Adding a Weyl coupling to a material frame changes none of the flat or conformally flat data. Even fixing a positive unit-frequency reference leaves +.875875 or −.437938 at twice that frequency [with two allowed extensions](improve.md). No one of the old three is selected. A full source action would select a derivative for every test field. The emitted wave needs the retarded total source. The [soft limit](model.md) is a narrower observable protected against compact changes.

## Does the second derivative select the noise?

For a uniform log-volume source the bare values are $Q''=0$, $W''=.00004224691$. The connected variance of the action mark differs from both. For a fixed base measure with tilted effective action K,
$$
 W_{ij}=\langle K_{ij}\rangle-\operatorname{Cov}(K_i,K_j).
$$
The [independent attack](hessian.md) holds both single-source Hessians fixed by compensating a linear register coupling with a quadratic contact. The mixed derivative between two histories sees the fluctuating register even then. In 4,096 preparations the RMS exponents are 1.9931 [1.9666,2.0196] and 3.9996 [3.9731,4.0262] for two **added** responses. At width 4 and gain 1,000 the corresponding relative visibilities are .97688 and .99973. This is a calibrated phase comparison, with no claim about collapse or gravity-mediated decoherence.

The [Hu–Verdaguer stochastic gravity benchmark](https://arxiv.org/abs/gr-qc/0211090) uses the connected symmetrized stress operator on a specified state. A single scalar response with spatial and time filters supplies neither its tensor Ward identities nor its spectral support. In particular the white example is not a conserved vacuum stress. A wave-derivative improvement can be conserved at linear order and shares the inverse fourth-power dimensional scaling of smeared stress RMS for a scale-free four-dimensional theory away from contact issues. Its classical spectrum need not equal the quantum spectrum. The bare fixed-record conformal gate has zero pathwise response. A population score has no automatic dynamical interpretation. No unique p, dark-energy coupling α, redshift history or new survey likelihood is available. Neither a universal exclusion nor a rescue of the prior [.02 model and 34.25σ comparison](../LAW-0353/sky.md) follows.

## Conditional reconstruction theorem

For the [0356 diamond family](../LAW-0356/curved.md) take a Poisson sprinkling conditioned on N with constant proper density, known tips and query marks. Restrict the candidate spacetime dimensions to 3,4,5 and the de Sitter parameter z to [0,.4], including flat space. Assume a positive gap between the three comparability bands, a regular locally invertible curvature curve, true dimension four for the two readers and locally nonsingular inverse maps for their interior queries. Use exact population maps, or numerical errors smaller than sampling error. Under these conditions the geometry screen is consistent and the relative duration and regular relative distance each have error $O_p(N^{-1/2})$. At a one-sided boundary clipping can change the limit distribution. At fixed unequal cone marginals the rare-region onset of the near-null ruler is $N^{-1/4}$.

**Proof.** N/8 disjoint pairs consume one quarter of the host. Their comparability mean has variance $8P_d(1-P_d)/N$ and exponentially small probability of crossing a fixed positive half-gap. The [prior numerical grid](../LAW-0356/curved.md) separated the three bands, without a rigorous continuum enclosure. The remaining multinomial fractions have covariance $(\mathrm{diag}\,\pi-\pi\pi^t)/(3N/4)$. Propagate the independent calibration and correlated membership fractions through the local inverse Jacobian. The clock uses interval abundance and the ruler uses distinct overlaps. For fixed unequal marginals the small-root expansion in that study gives combined rare fraction $e=C L^4+O(L^6)$ with $C>0$. At $L=cN^{-1/4}$ the chance of any rare count tends to $1-\exp(-3Cc^4/4)$. A hit is necessary for this unsaturated statistic and does not guarantee precision. The theorem is conditional on the gap and regularity. Lean verifies selected scale, count and inverse algebra. The probabilistic argument here is analytic.

**New moving-track test.** The [independent flat test](ranging.md) supplies dimension four, inertial rest line, density law, endpoint labels and orientations. At 1,048,576 records and β=.95 the past-interval chord has 1.429% RMS and the future-overlap radius .441%. Accelerated and straight histories can have identical endpoint laws yet path-to-chord ratios .80031 and 1. An added intermediate witness separates the examples. At β=.9983 the direct interval expects only .395 events. The joint clock passes 0/128, joint speed 47/128. A later marked two-way null echo gives .941% chord and .0222% radius RMS but requires a calibrated propagation assumption. Delay .00025 biases proper speed by +23.7%. No derivation of an independent clock from an echo.

Simultaneously multiply all spans by a and divide four-density by $a^4$. Counts and order are invariant, including those of physically different absolute spans. Even complete dimensionless recovery in this family cannot exclude a fundamental metric giving the same record law.
