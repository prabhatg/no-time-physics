# Robustness, spin and experimental checks

[Response forecast after #457](review-plan.md) · [Continuous scan](continuous.log) · [Spacelike readings](diagnostics.log) · [Pair production](collider/README.md) · [Spin](spin/README.md) · [Scalar test](spin/species.md)

## How large is the surviving region?

Retain the [old charged cuts](../LAW-0210/stability.md) and all masses except the common new mass refitted against charge. Interpolate the removed **squared charge** of each old scalar from zero to one at fixed shear. This tests continuous robustness, without assuming those charges exist in a quantized gauge group. Keep the unfiltered magnetic coefficient 75. The total removals are n=62 or 68 for five or six new groups. Write x and y for the totals at squared thresholds 2 and 32, leaving n−x−y at threshold 8.

**Certified over the whole specified domain.** [Calculation](continuous.py) brackets the stress multiplier for any mass between m_e and 10⁶ GeV, then checks opposite soft-charge signs for the entire coordinate box. The [old monotonicity proof](../LAW-0210/stability.md) applies since any removal reduces endpoint optical return per stress. At fixed multiplier the old moments are affine in x,y. For the new rows write a=4M²≤D and L=12/g. Then M₀ is between 2k[L−D log(1+L/D)] and 2kL since √(v/(a+v))≥v/(a+v). M₁ is between kL² and kL²+2kDL. This gives nuisance intervals uniform in both coordinates.

For every fixed choice of coefficients within the enclosures, π²M₁/M₀² increases with x and decreases with y by the signed tests in code. We use this to bracket the entire family even though the nuisance parameters change with x and y. The subcritical boundary in the five-group case runs from x≈.12921352 at y=0 to x≈.28345296 at y=2. The grouped domain has area ∫₀²(62−y)dy=122. Monotone lower and upper sums on 1024 strips give **.338126% to .338374%** of that area below threshold. This differs from weighting each count triple equally. The six-group family is supercritical throughout, with lower ratio 1.00223246. The baseline margin divided by the full five-group range of the ratio is .00203768. It is neither a statistical significance nor a symmetry condition.

A second legitimate measure is uniform surface volume on the 150-dimensional unit cube sliced by the removal sum. With d<1 the volume fraction x≤d on the n=62 slice equals

    ∫₀ᵈ x⁶³ f₈₆(62−x) dx / [63! f₁₅₀(62)],
    f_N(z) = Σ_{j≤z} (−1)^j binom(N,j) (z−j)^(N−1)/(N−1)!.

This follows by differentiating the truncated-simplex volume with inclusion-exclusion. The constant surface Jacobian cancels. Exact integer and rational evaluation at .1292 and .284 brackets the stable fraction between 4.68×10⁻¹⁵⁵ and 5.74×10⁻¹³³. The two measures assign very different weight to highly uneven charge removal. No natural prior, dynamics or symmetry selecting the surviving sliver has been derived. These counts apply to the spinless proxy only.

## The species and off-shell dependence of collapse

The [independent spin calculation](spin/README.md) uses positive energies, equal masses, conserved free vertices and transverse projection in an instantaneous center-of-mass equation. The [species extension](spin/species.md) addresses Agent B's constants. The density-only pair indeed has about 29.74% margin. The 36.34% number applies to a half-strength one-body proxy. The one-center distinguished extension and a two-body lower bound have different meanings. For the transverse Dirac singlet the critical multiplier becomes 3/2+2/π². The full ratio is 1.702558, well above one. The alternate ζ=4 continuation reduces the ratio to .91703 while preserving every on-shell elastic Born value. The charged scalar density in the first continuation is unbounded at extreme ratios of momenta. A second scalar prescription removes the divergence. Such continuations cannot replace the full gauge theory, which also contains seagulls, retardation, negative energies and crossed terms.

In the direct model the new Dirac requirement for this transverse continuation is η≥.009758400626. Together with η≤.01 it leaves [common masses](completion.log) 124.964–127.590 GeV at k=5 and 71.188–72.433 TeV at k=6, rounded. These ranges concern boundedness of that Dirac model. The uncut scalar gate fails there. The old spinless direct threshold was 88.348 GeV.

**An exploratory sensitivity check.** If we keep only the maximal retained portion of [the optical split](optical.md), let its integrals be Z′, M₀′, M₁′. This changes the physical law. Projecting it again with α′=4π/Z′ gives transverse critical ratio in [1.00032,1.00257]. With α held fixed and the spectrum normalized to its own Z′ the ratio acquires an extra Z′/Z and lies in [.99180,.99405]. Neither choice restores the original full propagator. In particular, the smallness of the soft change does not justify a stability conclusion.

### Beyond an elastic tree test

The common [boost check](spin/README.md) at P/m=1,2,3 gives unity for the covariant tree amplitude and roughly .927, .794, .688 on resetting the lab frequency to zero. These are scattering kinematics. The previous boosted pole and generator failures remain. To probe the off-shell difference take the second iteration of the two distinct singlet potentials at threshold. Work in electron units. Define the quantity

    Δ = [T₂(ζ=4,D_P)−T₂(0,D_P)] − [T₂(4,D_C)−T₂(0,D_C)],
    D_C=1/p²,   T₂=∫ V(0,p)V(p,0) d³p / [(2π)³(2−2E_p)].

Use a common infrared regulator and subtract the integrands before removing it. One leg is at rest, so the contracted singlet factor is (3−1/E_p)/2. The taper factor for each vertex pair is 1/(1+4u²), u=p/(E_p+1). For Y_e=p²D_P−1, radial integration gives

    m_e² Δ = 8α² ∫₀¹ du (1−u⁴)·4(2+4u²)/[8u²(1+4u²)²]
                    × [(3−1/E_p)/2]² Y_e(2+Y_e).

The positive measure makes Y_e increasing, bounded by min(Lp²,W−1), with L the inverse moment bound. [Arb](born.py) uses these limits in the end cells, monotone endpoint evaluation inside and the exact Jacobian identity. A uniform 512-cell enclosure is inconclusive. The graded 6002-cell enclosure gives **3.8808×10⁻⁷ < m_e² Δ < 3.9677×10⁻⁷**. This is an iteration difference at fixed matching, not a QED amplitude. A local singlet term of strength −Δ offsets it at this energy. A second measurable energy and a fixed microscopic subtraction are needed. The [triplet rival](decay/README.md) demonstrates a separate ambiguity at fourth order in the electromagnetic field.

## Comparison with measured electromagnetic response

[LEP2 production and exclusions](collider/README.md) distinguish the fixed mass examples from the inclusive lower bound. At 206.6 GeV the predicted single stable unit Dirac species exceeds the weakest relevant OPAL limit by factors above 82 and 60 respectively. A prompt sequential heavy lepton decaying to a light neutrino and W or W* also fails the published benchmark. The integral bound does not fix detection probabilities or point values at finitely many energies. An unclassified decay is not excluded by relabeling the measured hadronic cross section as a fully inclusive current.

For a complementary check, [L3, hep-ex/0507078, section 4](https://arxiv.org/pdf/hep-ex/0507078#page=5) fitted a common scale multiplying the QED running over 1800–21600 GeV², obtaining 1.05±.07 statistical ±.14 systematic. [Diagnostics](diagnostics.py) divides the new contribution ∫J_new Q/[t(t+Q)] dt/Z by the remaining proxy drop, then adds one. It uses the old free quark thresholds and the direct response, with a negligible local difference at these momenta for the full-induction comparison.

| Common mass | Effective proxy multiplier at 1800 | At 21600 |
|---|---:|---:|
| 53.936 GeV | 1.01226 | 1.07566 |
| 88.348 GeV | 1.00474 | 1.03627 |
| 124.964 GeV | 1.00239 | 1.02006 |
| 127.590 GeV | 1.00230 | 1.01933 |
| 35.344 TeV | 1.00000004 | 1.00000034 |

The extra spacelike effect is smaller than the quoted systematic scale in this proxy. L3 fit a common coefficient to angular and luminosity data using radiation, weak and hadronic modeling. The proxy varies with momentum and omits that joint fit. It supplies no confidence level or independent exclusion. Direct search failures and the different assumptions of the old magnetic and mass bounds still apply.
