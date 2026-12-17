# Remove the independent mass and test the color sector

[Pre-score design](escape.md) · [Charge enumeration](charges.py) · [Continuous bounds and example](window.py) · [Results](window.log) · [Slope extension](slope.md) · [Sign challenge](cusp.md)

**The gauge obstruction forecast failed.** An explicit spectrum passes both gauge and quartic tests. Its newly massless color flavors make the inflationary assumption much harder to sustain.

![Gauge gap at five thresholds and the condensate energy on the two sides of the origin](flavors.svg)

## Which spectra get through?

For this test alone take every new mass proportional to Φ or Φ*, no independent hard singlet, canonical fermions and no mixing. Work with at most six Dirac copies of D,U,Q,L,E in the usual SM representations, at least one positive D and L. Signed multiplicities d,u,q,l,e obey

    d+u+2q = 3q+l = 1,     2d+8u+q+3l+6e = 5.

These are the equal normalized anomaly constraints with unit color winding. [Z3](charges.log) gives 23 signed assignments, 22 unsigned spectra. The log lists the five positive then the five negative multiplicities. Require the absolute explicit quartic log derivative divided by 2G⁴/f⁴ to be at most .1. The derivative of the Dirac determinant gives Σ dᵢ mᵢ⁴/(2B₀G⁴), now dᵢ is the dimension of each multiplet. Each mass is below 3.689 PeV. Keep one L at 1100 GeV and the rest ≥30 TeV.

Use the [parent gauge coefficients and exclusions](../LAW-0262/gauge.md), effective x=α⁻¹=(59,29.57,8.47) with half widths (.05,.05,.10), t=ln(μ/91.19), xᵢ>5 along the flow, leading top only. At the first x₁=x₂ require μ≥μ₀=10^15.5 GeV and |x₃−x₁|<.25. These are chosen tolerances. Matching is continuous, heavy thresholds sharp. The following arguments cover continuous threshold placements under these assumptions.

* Without Q, x₁−.6x₂−.4x₃ starts below 37.99 and decreases by at least 1.333 per log unit. The top projection cancels. [Rechecked](interval.py) using exact group factors. This rules out a meeting.
* With Q there are six tags. DQQL, DQQLEE, DQQLLL and DQQQQL have just one D and no U. For k Q copies the integrated one-loop decrease in x₂−x₃ is at least [23t/6 + (2/3)(k ln(μ/4 PeV)+ln(30000/1100))]/(2π), where μ/4 PeV means μ divided by 4 PeV. L compensates D and the remaining L terms help. The top contribution is nonpositive in the derivative. Enumerating every active subset bounds the absolute adverse row sum by 9.6 for k=2 or 44.2 for k=4. The two-loop adverse term is at most that number times t/(40π²). From ≤21.25 initially, at μ₀ the difference is below −1.71 or −3.32, respectively, and decreases farther.
* Only DDDQQL and DUUQQL remain. **Both contain seven new color fundamentals** counting weak components. This is a necessity result for the stated family. Enlarging the representation set, mixing, additional Yukawa running, higher loops or threshold jumps changes the problem.

In DUUQQL use D⁺ and Q⁺,Q⁻ at 45 TeV, U⁺,U⁻ at 300 TeV and L⁺ at 1.10 TeV. Superscripts indicate winding. Arb encloses a crossing in (1.47523,1.47539)×10¹⁶ GeV with gap (.00448,.00464) and quartic cost .00002630. The midpoint x≈24.649 is numerical. The U mass was selected after searching. 200 and 400 TeV also pass. The anomaly gives E/N=8/3. Opposite windings allow bare mixings, so diagonal masses require a flavor assumption. Decays of the colored states require permitted mixings with light quarks and sufficient rank. The split-doublet direct-detection mechanism of the main benchmark is absent. An unsplit neutral Dirac doublet retains a Z current. This gauge example is not a completed dark sector.

## Two independent problems for the inherited condensate

**Magnitude, conditional estimate.** With a fixed electroweak vacuum and thresholds, match one-loop color running across the seven new cold masses Mᵢ and the three light SM masses. The [step approximation](https://arxiv.org/abs/hep-ph/9708255) uses 3b=33−2n_f. Heavy SM thresholds cancel between the two histories. The formal scale with seven massless flavors satisfies

    Λ₇¹⁹ = Λ₃²⁷ (m_u m_d m_s / ∏ Mᵢ)².
    slope = K Λ₇³ Σ Mᵢ/f.

Across the illustrative [input box](slope.md) the largest ratio to the parent 2.0071×10⁻¹⁵ GeV³ slope is below .122. The mass dependence is a sum of exponentials of linear functions of ln Mᵢ. Convexity reduces the maximum to corners. Permutation symmetry leaves eight corners even after relaxing to 4 PeV. At the displayed crossing with Λ₃=.30 and K=1 the ratio is .000313 and Λ₇≈10.48 keV. Reaching the target would need K≈3196. The heaviest mass remains below .1 Λ₇ only for |X|<.00528 GeV in this estimate. With all six SM quarks massless the formal Λ₁₃⁷=Λ₃²⁷/(m_c m_b m_t ∏ Mᵢ)² gives Λ₁₃/H≈4×10⁻⁷ centrally. No equilibrated condensate follows from this number. Strong coupling, quark mass running, curved space, a different Higgs background and the phase of many-flavor QCD could invalidate the estimate. Arb encloses the expressions, not QCD.

**Sign, independent of the matching estimate.** Assume a positive condensate Σ, θ=0, positive real cold masses, the leading [chiral potential](https://arxiv.org/pdf/1506.05487#page=2) generalized to seven flavors and instantaneous vacuum alignment. For yᵢ=Mᵢ/f and T=Σᵢ yᵢ, minimize −Σ X Σᵢ yᵢ cos θᵢ subject to product of phases one. On X>0 the derivative is −Σ T. On X<0 a diagonal SU(7) trial field can flip every sign except the lightest. The derivative from the left is +Σ A with

    A ≥ T−2 min yᵢ ≥ 5T/7 > 0.

Thus the aligned energy has a cusp at zero. In particular a field approaching from negative X at rest is driven back, even if one fixes the missing magnitude. At X=0 the derivative itself is undefined. Nothing here forbids crossing with prior momentum. For example restoring the positive-side slope to the fitted value, with v=d(X/.002030978105 GeV)/d ln a, constant H and only this local force, v′+3v≤−3c for c=5/7. Before stopping the displacement is at most .002030978105 [v₀−c ln(1+v₀/c)]/3 GeV. At v₀=1 this gives .000254 GeV. Other forces and any extension beyond the chiral domain require a fresh calculation.

A frozen chiral orientation gives a smooth branch, as do some externally imposed sources. Their persistence through the crossing needs dynamics. A hot symmetric phase removes the alignment premise and the assumed source together. The result isolates an actual next question about relaxation and initial state.
