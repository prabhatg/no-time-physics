# Conditional check with Fermi gamma-ray bursts

**A photon identification is extra physics.** The wave calculation describes a two-component mode inside a four-port walk. It supplies neither Maxwell's equations nor a physical period. Here we ask what happens if photons share the reflection-phase dispersion in one cosmological rest frame. Assume a single fixed orientation across the sky, ordinary cosmological redshift, no other delays except as treated by the source analysis, a nearly straight trajectory and a reliable leading-order expansion at all energies along the ray. These assumptions are conditional. This is a recast of published limits, with no raw photon fit or discovery test.

[Plan](data-plan.md) · [Commit before the burst lookup](https://github.com/prabhatg/no-time-physics/commit/9d92aa080695fe08192fbf2b050a6b855eb4aec6) · [Inputs and calculation](burst.py) · [All pairs](burst.log)

## Prediction

Let $k=K n$ with unit n and set $A(n)=3\sum n_i^4-1$, between 0 and 2. Expanding the [dispersion](waves.md) gives

$$
\omega=K/3-A K^3/162+O(K^5),\qquad
v_\parallel/c=1-\tfrac12 A(E\tau/\hbar)^2+O((E\tau/\hbar)^4).
$$

Here $E=\hbar\omega/\tau$ and $c=L/(3\tau)$, with L the physical hop length. The angular component of group velocity changes the speed magnitude only at higher order. The quadratic deficit is largest along the axes. On a body diagonal the small-momentum branch is exactly linear. The orientation average of A is 4/5. The signal has a fixed quartic angular shape in the model frame. Neither the orientation nor the period is predicted.

## One sightline

[Vasileiou et al., Eq. (2), Tables IV and V](https://arxiv.org/pdf/1305.3463) use a subluminal speed deficit $3(E/E_{\rm QG,2})^2/2$. A lower limit on that scale implies $\sqrt A\,\tau\le\sqrt3\hbar/E_{\rm QG,2}^{\rm lower}$. Use $\hbar=6.582119569\times10^{-25}$ GeV s.

For GRB 090510, the Table V summary including the authors' treatment of intrinsic delays gives $4.0\times10^{10}$ GeV (their average over methods at 95%). This translates to $\sqrt A\,\tau\lesssim2.85\times10^{-35}$ s or $\tau\lesssim2.02\times10^{-35}$ s along an axis. The strongest 95% total-dispersion result in Table IV, $1.3\times10^{11}$ GeV, would give $8.77\times10^{-36}$ s for the product. There is **no orientation-independent one-burst bound** from this term.

## Additional check after looking up the table

Use all four bursts to remove the possibility of aligning every source with a diagonal. This was added after the single-direction plan. Coordinates are from the [first Fermi LAT burst catalog, Table 2](https://www.openu.ac.il/personal_sites/yoni-granot/papers/LAT_catalog2013.pdf). Scales in the two right columns are in units of $10^{10}$ GeV. The first uses the same likelihood method for every burst and 99.5% one-sided limits on **total dispersion**. The last is the authors' 95% summary accounting for intrinsic effects.

|Burst|RA °|Dec °|Table IV ML|Table V|
|---|---:|---:|---:|---:|
|080916C|119.85|−56.64|.33|.28|
|090510|333.55|−26.583|6.4|4.0|
|090902B|264.94|27.324|.49|.58|
|090926A|353.4|−66.32|.47|.78|

Let θ be the angular distance from a ray to its nearest body diagonal. For $b_i=|n_i|$,

$$
A=3\sum_i(b_i-1/\sqrt3)^2(b_i+1/\sqrt3)^2
\ge \sum_i(b_i-1/\sqrt3)^2=4\sin^2(\theta/2).
$$

If the constraint on the product for burst j is $B_j$, then $\theta_j\le2\arcsin\min(1,B_j/(2\tau))$. Any two diagonals have cosine in $\{1,1/3,-1/3,-1\}$. The mismatch of observed separation from the nearest allowed angle cannot exceed the sum of these two angular upper bounds. Solve this decreasing inequality for each of the six pairs. It is necessary, not sufficient. It gives a conservative bound without searching over sky orientations.

GRB 090510 and GRB 090926A give the strongest pair. They are 41.613° apart, missing the nearest diagonal separation by 28.916°. Allowing each catalog direction an extra 0.2° deterministic tolerance leaves 28.516°. The **Table IV** necessary condition is then

$$
\tau\lesssim5.28\times10^{-34}\ {\rm s},\qquad L\lesssim4.75\times10^{-25}\ {\rm m}.
$$

Neglecting the angular allowance gives $5.204\times10^{-34}$ s. If all four individual ML limits attain nominal coverage under the total-dispersion assumptions, the simultaneous constraints have at least 98% coverage by a union bound without independence. All six inequalities follow from those same four constraints. This arithmetic does not address source modeling, unknown intrinsic cancellations, orientation drift, angular uncertainty beyond the allowance or the choice of model after seeing the literature. It is not a new calibrated 98% analysis of raw events.

The **Table V** summary gives an indicative $3.53\times10^{-34}$ s with the same angular allowance. The inputs are averages of reported limits, so we assign no fresh joint confidence level. A fixed lattice with the same walk inherits every limit. Published endpoints are insufficient to compute a new sky likelihood, detection power or measured Fisher matrix. No physical origin Bayes factor was inferred from these bounds.
