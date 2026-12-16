# How a dynamical scalar can undo the cost of a fixed contour

**Certified finite inequalities under the positive loop expansion.** Keep the [same action](README.md). Let ℓ be a simple oriented closed walk of length L, J its unit integer current, and W(J) the normalized Wilson expectation with the scalar sea included. There is no assumption that the full Wilson characteristic is Gaussian. Assume only that the bare gauge average of any closed integer current is real and nonnegative. A centered Gaussian suffices, as does a compact Wilson action by its positive Fourier expansion. For species with diagonal b=8+a²m² the reverse contour has activity b⁻ᴸ per flavor. Indeed its L cyclic starts in Tr(H/b)ᴸ cancel the factor 1/L in the log determinant. Aggregate the identical reverse loops across species and write λ=Σⱼ bⱼ⁻ᴸ. No repeated winding is used.

## Reverse-loop insertion

In the denominator sum over Poisson loop configurations, weighting each by the bare gauge average for its total current. Call the normalized expectation E₀ and let n be the number of reverse loops in the specified class. The Wilson numerator contains every denominator configuration with one extra reverse loop. Its gauge factor then equals the old one exactly. The activity ratio is λ/(n+1), hence

    W(J) ≥ λ E₀[1/(n+1)] ≥ λ/(1+E₀ n).

Counting one marked reverse loop in the denominator by removing it gives E₀ n=λ W(−J)=λ W(J). Since 0≤W≤1,

    W(J) ≥ 2λ/[1+√(1+4λ²)] ≥ λ/(1+λ).

This is uniform in the box. [Lean](Feedback.lean) checks the supporting-line and cleared denominator implications, [Z3](guards.py) checks the quadratic and perimeter bounds. No volume-dependent vacuum factor was discarded. If no dynamical scalar loop can run on that contour the estimate can degenerate to zero.

For a rectangle of width R and temporal extent T in link units, L=2(R+T). Even a single species yields W≥b⁻ᴸ/2. The static work extracted as −log W/(aT) therefore has limsup at most 2 log(b)/a at every fixed R. This allows saturation by pair creation. The bound by itself establishes neither a finite continuum mass, a vanishing long-range electric coupling nor a particular residual force. Screening the external contour uses dynamical matter. The charge-sector bound in the [main audit](README.md) is compatible with that mechanism.

Suppose a Gaussian bare action has the additional contact floor D(X)≥C in the conventions of LAW-0201. Before feedback a simple contour obeys W_bare≤exp[−CL/(2a²)]. The lower bound with feedback exceeds this upper bound whenever

    C/(2a²) > log b + (log 2)/4.

Thus the old arbitrary-contour estimate cannot apply unchanged after integrating in matter. [Arb tests](scales.log) use b=8+a², L≥4, and two supplied C values. The final flag first passes on the tested grid at k=12 for C=1/1024 and k=16 for the [vertex](../../LAW-0201/positive/README.md) lower tick C=1.746582784×10⁻⁹. These are input covariance comparisons. Integrating in species already used to derive a phenomenological reservoir could double-count vacuum polarization. No such identification is required in the Maxwell construction.

## A detector on one four-link ring

[Exploratory design](ring.md) · [Symbolic and interval program](ring.py) · [Outputs](ring.log)

Constrain matter to a four-site ring with all other scalar sites fixed to zero. Keep diagonal d=8+a²m². Let x be the flux of a single circuit. Set its bare variance to 4C/a² by choosing independent link noise with variance C/a² before gauge averaging. The ring is a separate finite control for the contact regime. It has no soft photon or spatial mobility test. With one species the cyclic matrix gives

    det K = d⁴−4d²+2−2 cos x = A−2 cos x.
    r = 2/[A+√(A²−4)],   D=2C/a².

Expanding its reciprocal in a Poisson kernel gives the normalized answer

    W = Σⱼ r^|j| exp[−D(j+1)²] / Σⱼ r^|j| exp(−Dj²).

Keeping |j|≤10 leaves an absolute error at most 2r¹¹/(1−r) in each sum before division. The decoupled x=0 case gives W=1 in both theories. A Haar bare phase gives W=r with the determinant and zero without it. The actual values use the same C lower tick as the previous test. At a=2⁻²⁰ the quenched result lies between zero and 10⁻²⁴ and the dynamical result lies between .000260281121224828840458 and .000260281121224828840459. At a=2⁻¹² the two answers instead differ by only about .000003185. The log uses 10⁻²⁴ endpoint ticks.

Assume an ideal two-port phase readout with probability (1+cos x)/2 of the positive outcome given x, independent equilibrium preparations, perfect registration and declared trial closure. Compare two simple hypotheses using the midpoint of their mean W values. With contrast difference Δ and outcomes ±1 the wrong-side probability is at most exp(−NΔ²/8) under either hypothesis. The log rounds 8 log(20)/Δ² up. At a=2⁻²⁰, 353,759,123 independent preparations suffice to distinguish feedback from no feedback with at most 5% error per hypothesis under this bound. Changing m from one to two in the dynamical model at the same pitch gives Δ between 366731709 and 366731710 ticks. The same sufficient cost exceeds 10³². This is an upper-budget construction, not a necessary lower bound. Unrecorded losses and unknown phase calibration invalidate it. No experiment or sampler was run.
