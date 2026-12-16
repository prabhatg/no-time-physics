# Is the shallow error just a threshold shift?

[Agent B #445](https://github.com/prabhatg/no-time-physics/pull/445) · [Protocol](../review-plan.md) · [Lean](Gap.lean) · [Primitive and velocity bounds](guard.py) · [Recalculation](evaluate.py) · [All outputs](evaluate.log) · [Covariant repair](../pair/README.md)

**No in the three original reductions.** There is an appreciable threshold contribution in the calculation with dressed charged lines. The two exchange-only controls already have the correct threshold and still fail. The speed at arbitrarily high momentum does not determine dispersion at finite P.

## The no-fit prediction

Use s multiplying e²=1/8, rest contact recalibrated only at rest, with the original mass m. Set the unperturbed gap d=√(4+P²)−√(m²+P²), W=∂s T and v=∂s E for threshold T and pole E at zero. Then d S′=W−v. Threshold alone means v=0 and predicts W/d. Lean verifies the cleared equivalence, amplification by a small gap at fixed positive shift and the two-body invariant identity. The differentiation is analytical. Deep and shallow records are fixed, not newly blinded.

**Certified under the original integral.** Read [the old finite scores](pair.csv) and [combined output](combined.log) with outward rounding. Reintegrate the charged loop, and infer v independently from each recorded S′. At m=1.99,P=2 the exact d is about .007062.

| Old action | W | Predicted S′ | Recorded S′ | Relative miss |
|---|---:|---:|---:|---:|
| Exchange, unit pole | 0 | 0 | .02571702 | 100% |
| Exchange, L=.5 | 0 | 0 | .04276080 | 100% |
| Integrated charge, local | .00037938 | .05371943 | .03129128 | 71.68% |
| Integrated charge, L=.5 | .00037938 | .05371943 | .04833506 | 11.14% |

The last residual corresponds to a pole energy derivative of about .00003803. It is small on the mass scale but large relative to the gap. Across the four actions, two masses and P=1,2,3 all 24 exact predictions fail and none meets 10% relative tolerance. Applying the same nonzero threshold shift to the two exchange-only cases would change their one-body action.

## Which cone and which velocity?

The continuum loop has the LAW-0204 spatial cutoff 0≤k≤2, positive recoil, blocked sea, Gauss term and rest subtraction. Write E(p)=e+sδ(p)+O(s²), e=√(1+p²). The first variation of E²−p² is 2eδ. For a separated two-body threshold T(P)=2E(P/2) through this order, the variation of T²−P² is four times that one-body variation at P/2. The unperturbed convex minimum is at equal split. Its shift cannot affect the first derivative. Radiation obeys the free tangent bound. The prior grid checks cover P=0 through 3 at unit strength. Larger P here is an order-s symmetric-branch test.

| P | E₁ at s=0 | δ(P) | T at s=0 | W | ∂s(E₁²−P²) | ∂s(T²−P²) |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 2 | 0 | 0 | 0 |
| 1 | 1.414214 | .000190 | 2.236068 | .000125 | .000537 | .000559 |
| 2 | 2.236068 | .000387 | 2.828427 | .000379 | .001733 | .002146 |
| 3 | 3.162278 | .000407 | 3.605551 | .000618 | .002574 | .004456 |
| 4 | 4.123106 | .000349 | 4.472136 | .000775 | .002876 | .006930 |

Thus 2.828807 in B's review is the integrated-loop **linear extrapolation**. The different .25-spaced sum gives 2.828918. The new covariant one-body subtraction gives 2.828427. These three values are distinct. The old finite invariants vary even though the limiting cone is unchanged.

**Analytical velocity limit with certified ingredients.** Measure maximal attainable velocity as lim dE/dp, equivalently here lim E/p. This is a limit of the fixed-cutoff coefficient, not a measured causal front or a bound on every finite-momentum group speed. Let c be cos θ, x=pc,y=k−x,u=1+p²−x²,l=√(u+y²). The integrand with radial measure included before rest subtraction is

    y/e + (1−k²)/(el) + x(1−y/l)/(eu),

times 1/(64π²), integrated in dk dc. SymPy verifies the radial primitive by differentiation. For p≥4, l≥p/2, |l′|≤1, u≥1, u′/u≤2/p. The angular integral of the first term is 2k/e. The second is O(p⁻²). The last integrates in magnitude to at most 4 asinh(p)/(pe). This follows from |x|≤e and ∫dc/u=2 asinh(p)/(pe). For its derivative use |(x/e)′|≤1/e³ and |(y/l)′|≤2/l, giving an integrable bound tending uniformly to zero. The second term's derivative also tends uniformly to zero. Rest subtraction is a constant divided by e. Thus δ=O(1/p) and δ′→0. The charged and photon limiting speeds are both **1 through this order**. This says nothing about sending the regulator to infinity first. There is no inferred speed-splitting length. A rival in [the shell analysis](../pair/review.log) has the same limit and a different invariant dispersion.

## Transfer of the electric coefficient

**Exploratory, certified finite transfer.** [Separate forecast](../transfer-plan.md) · [Code](../transfer.py) · [Scores](../transfer.log). The primary massive-vector model uses e²=1/8. If the tower Maxwell coefficient z₀/(16π²) normalizes the same unit probe, the effective coupling is instead e²=16π²/z₀=.499698104…, or s=3.99758483…. Use that soft coupling in the matched first-order interaction and source, retaining μ=.5 and recalibrating only the two rest costs. This transfers one number between models. It does not insert the full spectral propagator or its cuts into the triangle. For example the effective charge squared at Q=.25 is 1.002988 times the soft value in the common-cut model. A fully coupled calculation would have to account for the momentum dependence consistently.

| P | Shallow gap error at transferred strength | Shallow residue error |
|---|---:|---:|
| 1 | .1681% | .0738% |
| 2 | .4948% | .2180% |
| 3 | .7801% | .3446% |
| 4 | .9824% | .4345% |
| 5 | **1.1188%** | .4952% |

The new P=5 fails on 6×14, 10×26 and 14×26 with errors 1.3504%, 1.1188%, 1.0449%. P=4 changes verdict with resolution. At μ=.25 the last two 10×26 errors are 1.4478% and 1.6699%. These are tests of the iteration, not reliable predictions of a fully corrected amplitude at order e⁴. The first variations agree across frames. Missing higher orders can be larger than the margin. The [two-photon trace](../boost/README.md) is a separate warning.

Cone logs give lower 10⁻¹¹ ticks for energies and invariant slopes, then outward 10⁻¹⁰ ticks for comparisons. Transfer rows give n, angles, 1/μ, P, matched flag, 100m, then paired 10⁻⁹ ticks for pole energy, S and R, followed by gap and residue pass flags.
