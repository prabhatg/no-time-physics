# What the numbers test

[Derivation](variation.md) · [Plan](protocol.md) · [Stress log](stress.log) · [384 hosts](stress.csv) · [Confirmation and controls](response.log) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/751)

## Density and divergence on the same hosts

Read the lowest periodic harmonic with weights $e^{2\pi i x/L}/N$ on each of two axes and their product for the mixed test. These are smooth zero-mean windows on a torus, not nested past cones. Take the spectral derivative of that harmonic. For frequencies q,k in time and space the component magnitudes of Q are $q|e|,k|t|$ and curl magnitude is $qk|e-t|$. Here e and t are the complex mode readings. The divergence is a diagnostic of the assigned response. We cannot identify it with a gravitational source from these calculations.

Exchangeability makes each contrast mean zero. With N points in N cells the probabilities for one and two distinct activations are
$$
P_2=\tfrac p2(1-1/N)^{N-1},\qquad
P_{22}=\tfrac{p^2}4(1-1/N)(1-2/N)(1-3/N)(1-2/N)^{N-4}.
$$
Thus $E|e|^2=\Gamma^2(1+\eta/4)^2(P_2-P_{22})/N$. This is an elementary second-moment result for the simulation law. It is weaker than a local gravitational Ward identity. Lean verifies the finite weighted cancellation under matched expectations, the trace and shape contractions, the obstruction for mixed modes and the inherited algebra of the 1/8 bound. The spectral hypotheses and proof of that bound are in [0354](../LAW-0354/noise.md).

With N proportional to $L^4$, density RMS scales as $L^{-2}$, divergence as $L^{-3}$ and curl as $L^{-4}$. In an unconditioned Poisson array each independent cell has the same leading contrast coefficient. At cell length ℓ the density units are $\hbar c/\ell^4$ and the divergence units are $\hbar c/\ell^5$. No numerical ℓ is inferred. For 1,024 and 65,536 points observed density RMS is .00025771 and .00003616 in cell units. Predictions are .00028362 and .00003544. The largest absolute mixed-mode component mean divided by its standard error was 1.15 or less across six sizes. These statistics share readings.

|Estimator or test|Density exponent with approximate 95% interval|Divergence exponent|Curl exponent|
|---|---|---|---|
|Record score|1.928 [1.775,2.080]|2.928 [2.775,3.080]|3.928 [3.775,4.080]|
|Time coordinates integrated out|1.925 [1.750,2.101]|2.924 [2.777,3.072]|3.858 [3.723,3.993]|
|Deletion trace|2.042 [1.835,2.248]|3.030 [2.825,3.234]|3.928 [3.775,4.080]|
|Pure scalar control|1.928 [1.775,2.080]|2.928 [2.775,3.080]|Zero identically|

All 384 host responses have nonzero mixed curl for the score, zero for the scalar control. For equal frequencies the ratio of curl to $|Q|\sqrt{q^2+k^2}$ is .308384. This is fixed by the two calibration coefficients. Counting hosts does not supply 384 independent confirmations of that ratio. The scalar control keeps w and sets h to zero. A spatially and temporally constant mean h would be invisible to the harmonic too. Neither control preserves the localized phase response. A pure-time e window gives 2.044 [1.878,2.210] and pure-space t gives 1.799 [1.639,1.960]. Both meet the preselected .4 tolerance. The spatial 95% interval misses 2. Its marginal discrepancy remains on record. There is no omnibus fit or adjustment for the multiple intervals.

Use 64 independently seeded runs per size. Regress log RMS against log L over five cubic sizes, omitting the rectangular control. Delete the jth seed at every size for a group jackknife, use a t multiplier with 63 degrees of freedom. Arb radii for the slope and interval arithmetic are below $10^{-30}$ conditional on the rounded CSV and quantile. This does not certify coverage, simulation errors or numerical quadrature. The plug-in noncentral t powers for a two-unit gap round to 1. A circular Gaussian approximation gives a log-RMS slope SE of .08358 from the trigamma variance, also more than enough for that large gap. This does not establish power to distinguish small exponent changes or the two nearby variances. Score and deletion means at the largest size were .006603 and .006619. Shape and integrated-time means were −.011052 and −.011016. The two constructions' analytically computed per-cell variances for $h/3$ are .00007577 and .00007659 in the Poisson limit. Their difference is real despite the common mean.

The symmetric strain difference divided by $2\delta$ is nonzero on a crossing of probability $2\delta q|p'|+o(\delta)$. Its second moment therefore diverges like $q|p'|\Gamma^2/(2\delta)$. Mean second moments across the six sizes grow from .002292 to .024208 between steps .1 and .01. Step times second moment approaches .000242. A pathwise derivative, a derivative of a mean and the variance of an assigned response are three different quantities.

## Competition and the cosmological decision

The score is squared slope discrepancy in estimated standard errors plus two per fitted parameter. It tests the ability to reproduce the **synthetic record density**. It does not select a physical completion of that record. A free normalization costs two. Normalization plus free exponent costs four.

|Proposed reading of the same data|Prediction|Score and decision|
|---|---|---|
|Statistical response of marked matter|Density exponent 2 and divergence exponent 3|2.906 for density. Divergence gives the same score and is dependent. The slope passes. Local scalar exchange fails.|
|A conserved two-derivative improvement directly identified with the reading|Density exponent 4 for fixed white mark statistics, zero Q|742.79 on the density slope alone. Violates the direct Q identification. As an extra sector acting on gravity it is allowed and adds at least one coupling χ.|
|Imported deterministic homogeneous continuum mean|Zero contrasts, zero Q|Zero probability of the nonzero data in a noiseless direct comparison, infinite deviance. With independent readout noise or a supplied stochastic spectrum a new likelihood is required.|
|Free exponent and normalization|1.928 by construction|4. No gain after penalty.|
|A scalar white contaminant|Density exponent 2, zero curl|2.906 on the slope, fails the mixed response.|

The [instrument audit](instrument.md) shows how an additional supporting reservoir can make the *total* stress conserved without changing the record data. The improvement then has its own response, and the 742.79 score does not exclude that completion. Similarly an imported metric yielding the same records ties on the record likelihood. No tensor dynamics is selected by a score on a proxy. The Gaussian equilibrium law supplies neither quantum stress positivity nor Lorentz invariance on the array.

**No amplitude is licensed for the measured exchange.** A divergence exponent near three is exactly compatible with density exponent two. The obstruction is circulation. If one deletes the shape signal by hand and assumes an independent Poisson scalar mark, its centered SD is .015602. Transferring *that different process* to [the 0353 windows](../LAW-0353/volume.md) would give $\alpha=.37256(\ell_P/\ell)^2$ or .685 divided by α of 1.84 at Planck spacing. The scalar projection loses the mixed response, the spacing is unknown, and the required pressure, correlations and nested histories have not been derived. This example gets no survey score. The prior [Pantheon+ and DESI DR2 fit](../LAW-0353/sky.md) retains the free constant reference χ² 1417.923. Only the earlier zero-mean .02 history has the 34.25σ present value. The earlier .685 history loses 33.961 penalized points. There is no new redshift curve to fit. Fixed-volume conservation keeps the integration constant free. Other nonconserved or nonlocal completions remain open.

## Two-pole reconstruction and a possible measurement

[Interaction calculation](interaction.md) · [Scores](interaction.log). For the specified scalar pair, a single quartic vertex has a two-loop vacuum contribution. At fixed coupling order it spoils both unsubtracted free sum rules. At λ=.1 and endpoint 128 the vacuum correction is $+1.464\,10^{-6}$, relative trace-based change $-2.847\,10^{-5}$ and relative shear/current change $-2.106\,10^{-5}$. The latter test has **55.82% power** against the fixed free masses. At least 80% needs error at most $7.518\,10^{-6}$ at that gain. A current power gain error of $8.71\,10^{-7}$ mimics it. Refitting the measured masses exactly absorbs that channel's change at this order.

**Exploratory replacement.** Measure the common squared-pole displacement of each twist branch from its own free calibration. With $d_K=I_K-c$, $\Delta=I_X-I_Y=-.00220900505$ and $\delta x_K=\lambda d_K$ to first order, the relative vacuum shift is
$$
\delta\rho=3\Delta(\delta x_X+\delta x_Y),\qquad
\lambda=(\delta x_X-\delta x_Y)/\Delta .
$$
These equations are identities of first-order coefficients, with all energies in hopping units. They remove an unknown *common* subtraction from the reconstruction given two shifts, not from the underlying physics. Moving c between the two tadpoles reverses the sign through zero. A common error in both pole baselines destroys the sum. A separate twist-dependent volume term shifts ρ with neither pole affected. The background must allow pole spectroscopy and an independent work measurement between matched branches, including subtraction of apparatus work. A discrepancy larger than higher orders and calibration errors would falsify the matched model. No bound on those higher orders is available here. Under independent Gaussian shift errors at the periodic matching point, λ=.1, the approximate per-shift precision for 80% power against zero sum is $5.58\,10^{-5}$ in squared hopping units. This design assumes known unperturbed baselines and a symmetric perturbative state. It cannot determine an absolute cosmological constant.

## Laboratory and parameter ledger

* **Source test.** Prepare the same occupancy and arm phases at opposite strains and reverse the phase. Measure both flux paths, the shape dependence of J and the integrated support response. At π/2 a strain of .01 in either direction changes the current by about 1.67% at first order in each direction. An unknown strain-dependent gain can imitate the slope. A nonzero compact deficit of the full isolated system with sufficiently controlled boundaries rejects scalar-only exchange. This is a proposed analogue test, with no identification of the lattice phase with the electron. The [Borexino bound](https://arxiv.org/abs/1509.01223) on electron decay to a neutrino and photon exceeds $6.6\,10^{28}$ yr at 90% confidence. The finite Ward identity does not predict that lifetime.
* **Force and relic.** The [previous unit-strength scenario](../LAW-0354/torsion.md), using the [38.6 μm gravity limit](https://pubmed.ncbi.nlm.nih.gov/32216404/), gives the approximate 5.11–7.96 meV window only for the assigned portal and gravitating vacuum. Probe the 25–40 μm range and independently determine coupling strength. No portal is derived. For the inherited 7.52 particles per cm³ per relativistically decoupled real mode the range gives $\Omega h^2=3.65$ to $5.68$ times $10^{-6}$. To make .120 requires about 159,000–247,000 per cm³ plus an acceptable momentum distribution. Production, stability, thermal history and control of extra radiation remain open. Unit charge of the complex field is a model label.
* **Color and nuclear.** The same positive scalar determinant minimizes the cost at trivial holonomy. Relative costs for an SU(3) center element and a center-symmetric set are .19362 and .12908. The sign is dictated by this particular operator and boundary phase. The twisted mobile ring in 0354 is a different spectrum. No confinement, nuclear binding, weak interactions or baryon mass is obtained. The stellar emission thresholds in 0354 still exclude direct meV radiation in that example.
* **Accounting.** Preserve the 22-input reference before neutrinos. No saving. The cell apparatus specifies geometry, density, occupancy gate, tips, hopping ratio, representation and phase. The normalized mixed test fits none of them. Tuning any costs extra. A reservoir requires a constitutive law and initial data, or χ and optionally a relaxation time. The separate ring keeps at least 40 design points from [0354](../LAW-0354/review.md) plus λ and, if varied, a mass matching constant, curvature response, portal, stabilization and relic abundance. Charge two per additional varied continuous parameter. No common action has yet linked the ring, cell array and curved count apparatus.
