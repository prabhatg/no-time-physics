# A prospective Bayes factor on the evolving background

[Design](plan.md) · [Arb bounds](odds.py) · [Results](odds.log) · [Replay](replay.sh)

**A future alarm could have a Bayes factor between 30.18 and 30.62 in favor of the signed prescription under the cleaner synthetic calibration.** A poorer calibration reduces it to about 3.2. There is no observed alarm, cosmological survey fit or prior-robust preference.

## A record available before breakdown

Use the [backreacting model](../vacuum/README.md) with all dust available for exchange. Condition both hypotheses on the present vacuum y=.7210138631 and total C=y/.685 in present rms units. Alternatively assign equal probability to y±.02 with the same fixed C, adjusting today's dust accordingly. The constant model draws its initial vacuum once and retains it. The signed model draws fresh compensated Poisson increments in the evolving volume. Both use the same Friedmann and conservation equations and common past cone initialization. The alternative calibration prior is conditional on the same cone geometry as a nuisance input. It does not require the old constant-vacuum expansion to fit each value of y. Model prior odds are one. The history preceding calibration has no weight in this conditional comparison.

Trigger if |X−X_initial| reaches d=.10 before or at the first 1% increase in the actual observer past four-volume. Store one bit, with no further use of the trigger time. A constant gives zero ideal triggers. Assume the observer has an independently calibrated continuous record of the density change and integrated volume. The horizon is a volume, not a time computed from an unperturbed solution.

Why can the trigger always be tested? Until it occurs or u=H₀Δt reaches .05, the dust equation and positive expansion give

    M ≥ (C−X_initial) exp(−3u) − 2d − 1/√N > .06816.

Indeed, multiply dM=−3hM du−dX by a³ and integrate by parts using X−X_initial. Each of the endpoint and integral corrections costs at most d, plus a possible final jump of 1/√N. While M stays positive, 0<h≤1 by conservation and Friedmann since X remains positive as well. This closes the argument by continuation. The old shells of the past cone have initial comoving radii below 2/√.315<4 in Hubble units. By u=.05 each radius gains at least 1−exp(−.05) since a≤exp(u). Cubing the radii alone gives fractional volume growth above .03657. Therefore the test must stop by .05 without selecting only histories that survive a longer experiment. This uses the homogeneous patch, supplied stress normalization and local observer construction of the parent study.

## Finite Poisson probability enclosure

Let S=.01 and Z(s)=[P(Ns)−Ns]/√N for s=f−1, with the parent's unit-rate process and N=.1230803430709/(1.1776×10⁻⁶¹)⁴ within the supplied integration uncertainty. Trigger when |Z(s)−X_initial s| reaches d(1+s). For a Brownian process with drift −μ, starting at 0, survival to S in (−a,a) is

    F(a,μ)=Σₖ (−1)ᵏ 2λₖ cosh(μa) exp[−(λₖ²+μ²)S/2] / [a(λₖ²+μ²)],
    λₖ=(2k+1)π/(2a),    k≥0.

The killed unit heat kernel with generator ½∂² has the even cosine modes cos(λₖx)/√a. Multiply by exp(−μx−μ²S/2) for drift and integrate over the interval. Here λ₀>|μ|, so the alternating magnitudes decrease. The script bounds the omitted terms after six by the next magnitude.

Use J=10²⁰ conceptual grid cells of length Δ=S/J. Replacing one increment at a time costs at most the [single-interval distribution error](../../LAW-0223/vacuum/README.md) in the script at mean NΔ. Each section of grid survival is an interval in that increment. For excursions within a cell, either sign of the compensated increment process has maximal tail at height l bounded by exp[−l²/(2(Δ+l/√N))]. Apply the exponential martingale at the first crossing using exp(x)−1−x≤x²/[2(1−|x|)] and tilt l/(Δ+l/√N). Brownian motion obeys this weaker inequality too. Set η=10⁻⁸ and l=η/2, leaving enough for the deterministic drift. A union bound for both signs and both processes plus the replacement errors costs less than 10⁻⁸⁰. Grid survival of the narrow strip and continuous survival of the enlarged wide strip thus give

    1−F(d(1+S)+η,μ)−error ≤ p(trigger) ≤ 1−F(d−η,μ)+error.

At the central μ=y this gives .62089614 < p < .63000307. It handles shared events without pretending that successive nested pasts are independent.

## Calibration and likelihood

A trigger yields a recorded alarm with probability t. Without a trigger the false-alarm probability is b. Assume independent synthetic calibration histories and transport of these rates to the prospective experiment. Start with independent Beta(α,α) priors, α=1 or 1/2. In 100 known positives suppose 95 detections. In 100 negatives suppose k false alarms. The posterior means are t̄=(95+α)/(100+2α), b̄=(k+α)/(100+2α). These suffice for one future bit because its likelihood is affine in the rates. Marginalize p across the initial prior. The alarm probability is q=b̄+(t̄−b̄)p and the two conditional evidence ratios are q/b̄ and (1−q)/(1−b̄). The synthetic calibration itself has the same law under both hypotheses and cancels.

| False alarms out of 100 | Alarm factor, α=1, central y | No-alarm factor |
|---|---:|---:|
| 1 | 30.18–30.62 | .407–.417 |
| 5 | 10.31–10.46 | .409–.418 |
| 20 | 3.21–3.26 | .416–.426 |

The prior change to α=1/2 with one false alarm gives 39.90–40.49 for a future alarm. The two-point calibration and all other cases are in the log. No outcome passes the factor-ten robustness gate across all panels and priors.

At fixed known rates, the Fisher information for p per bit is (t−b)²/[q(1−q)], with q=b+(t−b)p. At t=b the hypotheses are observationally identical. Unknown b and t are confounded with p without external controls. For m independent replicated histories the empirical alarm fraction has radius √[log(2/δ)/(2m)] at failure probability δ. Divide by |t−b| for p if the rates are fixed and known. This repeated-history bound can be vacuous for one universe. Cadence, observer selection, unknown phase of the background, calibration drift or inferred density changes from a fitted cosmology can invalidate the stipulated sensor. Time, length and density references are supplied. A metric with identical records is still possible.
