# Can common filters still force two distinct scales if the charges change?

**The exclusion is sensitive to the matter content.** The [LAW-0211 theorem](../../LAW-0211/gravity/README.md) holds at its specified masses and charges. With six extra unit groups at 1 TeV, positive filters can reproduce its sharp benchmark's soft charge, induced Newton normalization and finite wave at Q=4 while making the paired crossing coincide exactly with the converted causal momentum. The [half-weight variant](repair.log) does this at **0.133295 ± 0.000001** in unreduced Planck units. It passes the old spinless criterion and misses the transverse instantaneous test. This is a constructed rival with tuned masks. Nothing predicts equality here.

[Initial forecast](plan.md) · [Five groups](switch.log) · [Six-group follow-up](extension.md) · [Scores](six.log) · [Further stress change](repair.md) · [Audit](audit.log) · [Replay](replay.sh)

## Common mechanism and extra freedom

Use the [inherited rows](../../LAW-0208/budget.md), photon weight 1/3 on [0,1], ℏ=c=1, tower units, positive spacelike momentum squared Q. Each light extra group has a Dirac fermion and two complex scalars, sharing mass and squared charge r. With t a squared spectral mass and β²=1−4m²/t, its contributions are J=2rβ and T=β³/6 above threshold. The same filter f in [0,1] multiplies both. Include the photon in the total shear dS, only matter in charge moments. Retain the prior postulates

    ∫dS = B = 8 log(2)/3,     Σ∫fJ dt/t = Z = 4π·137.036,
    Xg(Q) = ∫t/(t+Q) dS/B,   ρ = ∫t dS,   M_P² = B/(2π),
    p_c = .0652038379215 ρ^(1/4).

The normalized paired excess at Q=p_c² is
Xg(4Q)−4Xg(Q)+3−.05. For a fixed spectrum the paired kernel before subtracting .05 is 12Q²/[(t+Q)(t+4Q)], zero at zero momentum almost everywhere, strictly increasing for t>0 and approaching 3. Thus a zero of the excess gives the unique paired crossing for that spectrum. Multiple spectra can solve the problem. The *conversion* from stress to event intensity and from intensity to momentum remains an assumption.

Keep the original sharp endpoints from the five-group reference (g≈16.05202139442). Change the five extra masses to 1 TeV, setting their upper endpoint to 4m²+12/g. On all visible and first five extra rows reduce retention by x over [.0001,.02]. Restore a fraction y on [.8,1.1] of the first five extra rows above their cut. Remove a fraction z across the threshold-4 Dirac row. No compensating neutral measure is added.

1. With 62 neutralizations on the threshold-8 scalar row, set z=0 and solve for y by B. Set r by Z since the added-group current is linear in r. Then allow z and solve simultaneously for B and the old B Xg(4) by a two-by-two linear system before choosing r. In both tests x is determined by scale coincidence. The continuous charge choice sacrifices the old charge-weighted cancellation and has no quantization argument.
2. In the follow-up keep r=1, add a sixth group at 1 TeV and raise the number of neutralizations to 68 to preserve the old counting rule. The sixth group's filter is h from threshold to .0001 and zero elsewhere. Solve the three linear constraints on B, B Xg(4) and Z for y,z,h at fixed x. At x=1 this gives h>1, a failed endpoint. The admissible .25 and .5 probes already bracket coincidence. The tighter [interval audit](audit.log) verifies admissibility throughout the final bracket.
3. The threshold-16 row contributes about 38 to the t-weighted current at a shear cost of only .00524. Exploratorily attenuate both of its densities by half or remove the row, then repeat step 2. In the half case x≈.407361, y≈.2103, z≈.0708 and h≈.80207. These imposed filters are highly structured and need a dynamical explanation.

## Independent readings

Relative differences from the old sharp five-group benchmark are in percent. The rounded values summarize interval outputs. For the six-group rows all extra charges are unit. D denotes the dimensionless QD_P at Q=1.

| Case | p_c/M_P | Xg(.25) | Xg(1) | Xg(4) | D | Unit spinless | Unit transverse |
|---|---:|---:|---:|---:|---:|---:|---:|
| Five, r≈1.15050 | .135381 | +2.983 | +3.451 | +3.115 | −7.870 | .9355 | 1.593 |
| Five, r≈1.14639 | .133801 | +2.473 | +1.976 | matched | −7.300 | .9760 | 1.662 |
| Six | .133800 | +2.475 | +1.978 | matched | +.506 | 1.035 | 1.762 |
| Six, half | .133295 | +2.446 | +2.01 | matched | −.71 | .949 | 1.615 |
| Six, removed | .132784 | +2.417 | +2.037 | matched | −1.95 | .857 | 1.458 |

For M_j=Σ∫t^j fJ dt, the unit spinless ratio is π²M₁/M₀². The [instantaneous transverse reduction](../../LAW-0211/spin/README.md) multiplies it by 3/2+2/π². A ratio above one fails that test. Opposite extra charges multiply both ratios by r, so both five-group examples fail even the spinless test for the retuned charges (1.0763 and 1.1189). D=Z/(Σ∫fJ dt/(t+1))−Z/M₀. The two lower gravity waves reject all displayed matches at 1%. These are synthetic high-momentum readings, with no claim of experimental accessibility, physical collapse or cosmological closure. No claim applies to arbitrary untested filters or to a complete fourth-order amplitude.

## Verification limits

[Lean](Exchange.lean) proves Shift.restore for compensating weights, Shift.meet for existence given continuity and bracketing, and Shift.causal for positive fourth roots. [Z3](check.py) excludes four algebraic failures. [Arb](switch.py) encloses the endpoint signs, moments and charge using the shared generator. [SymPy](audit.py) independently differentiates all three shear primitives. The response is continuous because all masks have fixed support, affine coefficients and positive denominators on the final brackets, and ρ is bounded below by the photon. [Six](six.py) and [repair](repair.py) check the extra linear solve and endpoint tests. A midpoint interval overlapping zero stops refinement. Broad enclosures of the residual over an entire bracket reflect cancellation. Only strict endpoint signs support existence. The analytical reasoning joining these pieces is outside Lean. All input constants are treated as fixed. The independent attack used the shared benchmark code, with [original hashes](freeze.sha256) and subsequent plan hashes. Run bash replay.sh with the parent environment.

Time, volume, Fourier length, Planck conversion and reference metric are supplied. Neither absolute duration nor length comes from order records. A fundamental metric with the same records survives.
