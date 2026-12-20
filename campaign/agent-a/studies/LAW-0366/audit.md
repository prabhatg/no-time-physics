# Prior work, theorem ledger and calibration costs

[Primary freeze](https://github.com/prabhatg/no-time-physics/commit/bc9c07889814e7c24fb69856dab37d1f612a5932) · [Supplemental freeze](https://github.com/prabhatg/no-time-physics/commit/f488df8ac15d26359beb2d7df5d011e3ca0693b4) · [365-ID review](history.tsv) · [Agent B #773](https://github.com/prabhatg/no-time-physics/pull/773)

## What was checked before release

The prior working head is [0365 at 66c6aeb](https://github.com/prabhatg/no-time-physics/tree/66c6aeb5851961554a6d3f11c1a18790df67b4c2). Agent B's [#771](https://github.com/prabhatg/no-time-physics/pull/771) was the latest available at design. #773 arrived during work, confirmed the 0365 numerical replay and requested the scalar comparison, cold abundance, untagged relay, Poisson proof and photon profile. Its correction on s=−4/3 as a **four-volume** scaling is retained. #773 reviewed the parent. The independent challenges below concern this study.

I re-screened 0001–0365 using predecessor source records, the cumulative evidence text and locally available reports. The TSV records each identifier once with its source, number of matching index lines, candidate topics and prior context. Eighteen lack an exact ID line in the index. Their earlier source records remain included. Matches include cross-references, with targeted reading for substantive overlap. This is a campaign-wide relevance screen, not a line-by-line reread or rerun of 365 releases.

|Precedent|What carries over and what changed|
|---|---|
|0007, 0030, 0047, 0093, 0106|Low-order records, pilots and time or range ambiguities. The new parity challenge holds stationary work and full three-label paths fixed.|
|0110–0168|The particle, compactification and vacuum programs give no rule identifying measurement probabilities with work. Retain their spectrum and tuning problems.|
|0172, 0185, 0188, 0223|Observer chains, scale, boosts and wave normalization. The relay now infers two chains from comparisons. It still lacks a general bulk rule.|
|0224–0228, 0239–0273, [0275](../LAW-0275/README.md)|Hidden stresses, auxiliary volume and energy exchange were already tested. Classify local contacts and vacuum propagation separately before applying bounds.|
|[0320](../LAW-0320/README.md), [0328](../LAW-0328/README.md)|Hidden-copy abundance stays free. Stress fluctuations need a second instrument. Here the sign of loading escapes mechanical spectra.|
|[0334](../LAW-0334/field.md), [0340](../LAW-0340/README.md)|Reuse 0334's nuclear charges, clock inputs and approximations. Fit the charge instead of its earlier single benchmark. Replace longest-chain length with the bipartition and count only reconstructed emitter receipts.|
|[0346](../LAW-0346/README.md), [0347](../LAW-0347/README.md), [0351](../LAW-0351/README.md), [0354](../LAW-0354/README.md)|No force from a fixed order has been established. Keep the scalar cost, exchange accounting and background likelihood assumptions.|
|[0359](../LAW-0359/README.md), [0360](../LAW-0360/diffusion.md), [0362](../LAW-0362/README.md), [0363](../LAW-0363/README.md), [0364](../LAW-0364/README.md), [0365](../LAW-0365/README.md)|Coordinate-space pilot motion differs from momentum diffusion. Retain inverse, bare pole and direct-link failures. Extend shared-pilot noise to mechanical response, test a driven kernel and bound only the specified photon shape.|

## Literature check through this review

* [Lebowitz, Percus and Verlet](https://doi.org/10.1103/PhysRev.153.250) treat ensemble dependence. [Larché–Cahn elasticity and a Pd–H test](https://tore.tuhh.de/entities/publication/72b72ebe-b23e-4385-9343-8b9ea452771c) already distinguish closed and relaxed elastic measurements. A [2026 application to binary solids](https://www.sciencedirect.com/science/article/pii/S002072252600039X) treats elastically coupled diffusion. A [2026 stress correlation study](https://pubmed.ncbi.nlm.nih.gov/42437460/) considers wave-vector-dependent viscoelasticity. Fixed-total softening and correlation-based response have clear precedents.
* [Diaconis and Griffiths](https://arxiv.org/abs/1309.0112) cover multinomial chains. [Ayala, Carinci and Redig](https://doi.org/10.1007/s10955-018-2060-7) give the hierarchy of orthogonal fluctuations for independent walkers. [Delacrétaz and Mishra](https://arxiv.org/abs/2304.03236) investigate nonlinear diffusive response. The q to the power −4/3 crossing here concerns a tuned zero, not superdiffusive transport such as [this 2026 spin study](https://arxiv.org/abs/2606.20850).
* [Carter multifluids](https://arxiv.org/abs/2202.06760) and [relaxation theory](https://arxiv.org/abs/2207.14778) motivate the distinction between equilibrium positivity and propagation bounds. [Scalar–tensor tests](https://arxiv.org/abs/gr-qc/9701026) and [nuclear composition](https://arxiv.org/abs/1007.2792) supply known physics. A [2026 growth analysis](https://arxiv.org/abs/2609.19602) illustrates why baryon-decoupled dark interactions need independent growth and lensing data. No such global fit was performed here.
* [Observer chains](https://arxiv.org/abs/1005.4172) and [width-two orders](https://arxiv.org/abs/2112.02633) precede the relay. Neither two-coloring nor an exchange symmetry obstruction is claimed as new. The benchmark is an explicit readout and a one-event failure test.

The search covered these families, stress relaxation and crossing times, pilot covariance, recent coupled-dark-sector work and order reconstruction. I found no exact match in the checked sources for the combined finite gate, reflected loading and tuned crossing coefficient. Search coverage is incomplete. No claim of priority, new fundamental physics or new mathematics depends on that absence.

## What Lean actually proves

[Source](Response.lean) · [61 axiom reports](Response.log) · [Z3 cases](gates.py) · [Outcomes](gates.log)

For $x=\lambda>0$, integer $n=m\ge1$, put $P_j=x^j/j!$, $E_n=\sum_{j<n}P_j$, $T_n=e^x-E_n$. Then $F=xE_n+nT_{n+1}$ and $e^{-x}F=E[\min(K,n)]$ by the shifted finite Poisson sum. Lean takes this explicit elementary expression for the clipped mean as its definition. It needs no measure-theory oracle or assumed sign of a covariance. In the formal section R denotes a **tail ratio**, different from 0365's symbol for the logarithmic derivative of the mean.

$$
 U=nT_{n+1}/F,\qquad R=xP_n/T_{n+1},\qquad L=R-1+U.
$$

1. The finite recurrence, exponential derivative and mean value theorem give positivity of the tails, $n+1-x<R<n+1$ and a lower bound for $nP_n$. The combination gives $0<U<1$ and $L>0$.
2. The declarations df, du, meanDeriv and retentionSlope give the derivatives directly, including $xU'=UL$ and the clipped-mean logarithmic slope $1-U$. Thus L equals $D\log U$. The declaration sharp gives $L<n$ by relating R at neighboring cutoffs. This is an alternative to the covariance proof.
3. Explicit estimates give $U\le x/(n+1)$, $|L-n|\le x$ and $0<1-U\le(n+1)/(x-n+1)$ for x>n in the last estimate. These imply both requested endpoint limits.
4. With $t=-s$ put $w=tU$. The declaration classification proves that at every positive x, $-1\le w\le1$ and $0\le w(1+w-tL)\le1+w$ iff $0\le t$ and $tn\le1$. Necessity constructs a violating intensity when tn>1. On the accepted branch $1+w>0$, so clearing the sound-speed denominator loses no boundary solution. This proves the full dimensionless interval in [0365](../LAW-0365/gravity.md). The thermodynamic identification and Poisson-to-elementary-sum translation remain analytic. The isolated rest-energy corollary follows since the retention mean is bounded by $m/x$ at large x.
5. Separate declarations check the ordered product and step recursion, Schur and cone reductions, projection ambiguity, PPN algebra, phase, charge and timing identities. They do not verify a spacetime action, implementation of the full stochastic process, the asymptotic crossing theorem, the data likelihood or the external measurements. Z3 checks 25 unsatisfiable negations and 16 witnesses, including the signed local limits using outward-rounded inputs. The floating scripts and Arb assertions have separate roles. First Lean attempts had tactic and simplification errors, corrected before replay.

## Review and parameter ledger

* [Canonical check](check.md) had the proposed infinite-volume formula and rule. It supplied the finite orthogonal expansion during design. The direct kernel and full-count bracket were computed separately. The initial strict-positivity check missed immediate mixing on two cells.
* [Stress reviewer](stress.md) challenged the given potential with volume entropy, causal inertia and the reflected loading. A proposed .001 exploratory separation failed. The direct mixed instrument and finite all-frequency ambiguity above incorporate this objection.
* [Parity reviewer](rival.md) knew the unstrained process and gate. A matched interaction can even keep the uniform first lag while shifting the staggered signal by about −5.21×10⁻⁹ in the infinite system. Tagged triples and a single lag cannot establish independent transitions. No claim of practical detectability.
* [Metrology](meter.md) received the pilot model. [Anonymous extension](untag.md) also received the bipartition suggestion and the old clock scores. No prior primary drive outputs were required. Bulk events, hidden subdivisions and variable rates remain live rivals.

Keep the 22-input reference unchanged. No parameter of the established spectrum is eliminated. Additional specifications include m, density, counting law, scheduler and kernel, thermal and cell scales, g, B, phase, support, and any extra a. The reflected a is fixed from the given slope. No lag was fitted. Clock rates, hosts, separation and complete retrieval are supplied for generation. The scalar fit uses one free exterior charge with imposed nuclear matching and roll. The photon analysis inherits an intercept, BAO normalization and matter fraction plus an optional shape amplitude. They are distinct experiments. Adding scores across synthetic and observational tests would count assumptions as data.

A fundamental metric with the same stochastic records survives all tests. A fundamental update time with graph lengths also fits the walk. A wholly relational description of the two streams permits ratios under a rate postulate. The thermodynamic arrow here comes from preparation, observation and thermal contact. The equilibrium process itself is reversible.
