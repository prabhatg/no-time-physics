# Does large curvature imply adiabatic following?

[Agent B #562](https://github.com/prabhatg/no-time-physics/pull/562) · [Follow-up](b562.md) · [Interval code](bound.py) · [Outputs](bound.log) · [Lean](Thermal.lean)

**Large mass compared with H guarantees neither an initially empty oscillator nor the disappearance of a relic.** B's scaling and the conditional tracking branch survive. The [prepared large oscillation](README.md) is a counterexample to automatic tracking at exactly the same bath temperature and Hubble rate. Its angular self-resonance also prevents a reliable homogeneous yield extrapolation.

## Radiation normalization and the hot bound

Set Θ=ρ−3P=cT⁴, ρ=π²gT⁴/30 and β=1/√6. For positive trace the tilt mass at its own minimum obeys m² f M=c β T⁴. Friedmann gives 90M²H²=π²gT⁴. [Lean](Thermal.log) proves elimination of T for this ratio and the positive root,

    m/H=√[90 c β M/(π²g f)].

For negative c the phase minimum flips and |c| enters the mass. With g=106.75, Arb gives 7495.35√c and the m=H threshold c=1.77998×10⁻⁸. This is a frequency threshold only. With a nonthermal component the relevant trace and total gravitating energy must be kept separately. A small SM bath cannot be assumed to dominate H. A physical clock records the ratio via counts of small oscillations between two redshift records, m/H=2π Δcycles/Δln a in the slowly varying limit. This requires a resolved oscillator, a redshift comparison and negligible damping. It gives no absolute time or length. A metric twin reproduces these records.

For 2500 GeV down through 155 MeV take a specified equilibrium plasma. Freeze the binary64 values and first derivatives of Θ(ρ),T(ρ) at the central EOS spline knots as exact inputs. The interval model uses cubic Hermite interpolation matching these endpoints and slopes. Each local coordinate covers a closed unit interval. All products, derivatives and subsequent bounds in [the certificate](bound.py) use Arb. This controls the interpolation model, not measurement error, fits or rounding before the knots. Throughout that model, c>.01130 and m_tilt/H>804. Up to 1 GeV on the descending history c stays below 1.539. The deformed low-pressure-ratio stress permits c<0 at several high temperatures. This is an uncertainty challenge without a claim that nature realizes the negative sign.

An independent extension uses the candidate's massive triplet in equilibrium with fixed f, m_Q=60 TeV. For r=m_Q/T, v=√(y²+r²) the ideal fermion contribution is

    c_Q=12 r²/(2π²) ∫ y² dy/[v(1+exp v)].

On each width-.04 interval covering .04≤r≤24 use its lower endpoint for the prefactor and upper endpoint to bound v above. Integrate y² exactly on 64 bins up to y=32 with v at each right endpoint, discard the positive tail. This certifies c_Q>7.58×10⁻⁸ from 2500 GeV to 1.5 PeV. For a nonnegative remaining trace and g≤120 it gives m_tilt/H>1.94. The stress assumes that the carrier mass transforms with the matter metric and that the occupation follows equilibrium. A carrier outside this metric, a time-dependent mass, a bath with extra species or an interacting pressure needs new bounds. This is no certification of the full SM trace through reheating. The proposed action and tables alone do not provide that information.

## Conditional homogeneous tracking enclosure

For the central history take J=0, no drag, θ_i=−π/2 and θ′_i=0 at the hottest EOS knot. Use N derivatives and ρ′=Θ−4ρ. Define φ=−atan2(Y,X), ω=m_eff/H, B=1+Θ/(2ρ), δ=θ−φ and j=−(φ″+Bφ′)/ω². The residual obeys

    δ″+Bδ′+ω² sin δ=ω² j,
    Z²=(δ′/ω)²+4 sin²(δ/2).

Differentiation gives ZZ′=−(B+ω′/ω)(δ′/ω)²+jδ′. [Lean](Thermal.lean) verifies the local cancellation given the differential relation. Hence Z′≤QZ+ω|j| where Q=max(0,−B−ω′/ω). At Z=0 use the upper one-sided norm derivative. Bound the step by (Z_in+sup(ω|j|)ΔN) exp(sup Q ΔN), with ΔN bounded by Δρ/smallest(4ρ−Θ). The code checks the initial mismatch is below 10⁻³⁰. The maximum |φ′|/ω stays below .000362, |j| below 1.93×10⁻⁷ and Z below .000664. A small forced lag is not the same as free action.

To sharpen this bound, shift the potential center in each cell by a constant r=asin(mid j) and replace δ by δ−r inside the sine in Z, defining W. At a boundary W increases by at most the change in r in absolute value. From sin δ=sin(δ−r) cos r+cos(δ−r) sin r, the residual force in units ω² is bounded by

    |j−mid j| + r² W/2 + |mid j| W²/2.

Use W≤Z+|r|<.001 from the first estimate. Apply the same comparison with source ω|j−mid j| and growth coefficient Q+ω(r²+.001|mid j|)/2. Thus Z≤W+|r|<.0000200 down through .155 GeV. At this small amplitude the pendulum action is bounded by 4k² with k=Z/2, directly from the positive integral of cos²u/√(1−k²sin²u) over a quarter period and its maximum denominator correction. The corresponding instantaneous action proxy F_DM is below .000486 at the last cell. This conservative bound does not establish B's proposed 10⁻¹² ceiling. The much smaller numerical proxy at .45 GeV is sensitive to the tracking floor. These are conditional on the smooth homogeneous initial branch and no further source. The comparison inequalities are analytical, the interval evaluations certified and the original EOS and nonlinear runs numerical.

## Dense matter and defects

At negligible pressure the single-sector displacement is −3.36×10⁻²³ times the density in g/cm³. Thus 5 g/cm³ and 10¹⁵ g/cm³ reproduce B's illustrative magnitudes. Pressure P=.1ρ lowers the estimate by 30%. This linear comparison assumes the sample is much larger than the force range and uses the vacuum χ. Nuclear susceptibility and finite-size corrections are [separate challenges](../../LAW-0259/axion/README.md). No bulk value is an isolated-neutron EDM prediction.

One angular minimum removes stable degenerate vacua in this truncation. It does not prove string formation, quantify its lifetime or bound the energy released by collapse. For example a global string with tension approximately πf² ln(L/r_core) and a sine-Gordon wall of tension 8m f² has a characteristic acceleration scale 8m/[π ln(L/r_core)]. At L a Hubble radius the ratio to H depends on the logarithm as well as m/H. Causal propagation, friction and time-dependent f are further costs. Even rapid decay could populate axions. A halo null, complete thermalization of soft modes or absence of axion dark matter for the entire free-f class therefore does not follow.
