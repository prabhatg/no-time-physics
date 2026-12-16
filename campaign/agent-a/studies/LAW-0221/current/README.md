# Does the current determine magnetic stress?

[Forecast](plan.md) · [Extension](extra.md) · [Lean](Cut.lean) · [Arb and Z3](check.py) · [Log](check.log) · [Replay](replay.sh)

The finite-momentum current rejects the [LAW-0220 tilt](../../LAW-0220/stress/README.md). The integrated current absorption determines the scalar weak-field trace in the common-charge model. A different positive determinant matches all three measured bands and changes that trace. All measurements here are proposed. No laboratory data enter the tests.

## Derive the current and its sign

**Analytical with Lean reductions.** Use the same flat charged complex scalar determinant with a common charge magnitude, c=ℏ=1. The spectral variable t is squared mass in [0,1]. The base replica measure is dν=t²dμ and the tilted one (1+t−r)dν, with r=M₃/M₂ and Mⱼ=∫tʲdμ. Replica weights are continuous determinant coefficients. They specify an additional physical assumption beyond the linear order dynamics.

For one channel set D=−(∂−iqA)²+t in Euclidean signature and use Γ=−∫εᴸ ds Tr exp(−sD)/s, 0<ε<L. This keeps both terms of the current Hessian under the same gauge-covariant regulator. The scalar source functional adds the usual inverse-operator term. The momentum-space first derivative of D has vertex −q(2k+p) and its second derivative gives 2q²δ. Write Q=p² and

    I(u)=∫εᴸ e^(−su) ds/(16π²s²),   J(u)=−I′(u),
    Δ(x)=t+x(1−x)Q.

Differentiating the heat exponential once under a trace gives Tr(e^(−sD)δD) after cancellation of −s. A second differentiation inserts the seagull and the ordered pair of vertices with factor −s∫₀¹dx. Completing the loop square shifts k to k+xp. The four-dimensional Gaussian has normalization 1/(16π²s²), centered covariance δ/(2s), and kills the odd term. Thus

    Γ″_μν/q² = δ_μν [2I(t)−2∫₀¹ I(Δ)dx] − p_μ p_ν ∫₀¹ (1−2x)²J(Δ)dx.

[Cut.ward](Cut.lean) differentiates (1−2x)I(Δ) and integrates over x. The bracket is exactly Q times the last integral. Removing the seagull leaves longitudinal contraction −2q² I(t)p_ν. The transverse tensor is invariant under charge reversal. For matrix generators the quadratic color factor is the trace of two generators by cyclicity, including the symmetrized seagull. Noncommuting fields require higher vertices as well.

Define Π as the coefficient of Qδ−pp including q². Subtract Π(0) to fix the low-energy Maxwell term. At fixed t>0 and spacelike Q, integrating the exponential difference over s gives

    Π(Q)−Π(0) = −q²/(16π²) ∫₀¹ (1−2x)² log(1+x(1−x)Q/t) dx.

This follows by integrating the derivative in Q first, with positive exponential majorants on real Q≥0. The log singularity at t=0 is integrable against both prescribed weights. Continue the subtracted expression to Q=−S−i0, S>0. The imaginary part of the logarithm equals −π on x∈((1−v)/2,(1+v)/2) with v=√max(0,1−4t/S). Dominated convergence for the bounded argument applies to the spectrum. [Cut.cut and blind](Cut.lean) yield the normalized absorption

    R(S) = (48π/q²) Im Π(−S−i0) = ∫ v³ dν(t).

A single unit-weight massless channel has R=1 under this cut convention. The zero-momentum subtraction itself needs t>0. The measure has no massless atom.

For a transverse drive, a supplied Maxwell term adds its coefficient to Π. At quadratic order the self-consistent transverse equation is Q[Z+Π(Q)−Π(0)]A=J_ext with renormalized input Z. The external drive supplies work. At zero spatial momentum, real field Re(A e^(−iωu)), S=ω², the cycle-averaged absorbed power density is ω³ Im Π |A|²/2 by taking minus the mean J_ext·E with electric amplitude iωA. Comparing at fixed field requires measuring A or compensating the drive. This treatment includes linear polarization feedback and excludes dynamical photon loops, source mechanics and a derived state on the order.

## Three finite bands

**Certified for the stated kernels.** The tilt suppresses light channels. Since v³ decreases with t, the covariance of t and v³ is negative when both vary across the support. This follows by integrating (t−t′)(v³−v′³) over independent masses. The following [Arb enclosures](check.log) even allow different normalized positive resolution measures within ±1% of each nominal squared momentum S. Gaps precede the extra independent ±.0001 read errors.

| S | Base R | Tilt R | Lower gap |
|---:|---:|---:|---:|
| 1 | [.002516,.002586] | [.000986,.001016] | .001501 |
| 2 | [.004668,.004795] | [.002030,.002102] | .002567 |
| 3, held out | [.007728,.008036] | [.004203,.004444] | .003285 |

R increases in S, so the two endpoints bound every smear. For a [row](../../LAW-0218/spectrum/README.md) with coefficient j/B and threshold a the base integrand is proportional to √t (t−a)^(3/2) (1−4t/S)^(3/2). Split each nonempty interval [a,min(U,S/4)] into 128 and then 1024 equal pieces. Multiply monotone factor bounds and use zero lower bounds in the outer cells. This last choice avoids an initial spurious non-real endpoint square root from interval rounding. The flat term uses a=0. The tilted integrand includes the additional increasing positive factor. Both resolutions separate the bands. The log records the tighter endpoint bounds before decimal rounding.

## The weak-stress sum rule

**Analytical with Lean continuum proofs.** For t>0 use y=v and S=4t/(1−y²). The integrand v³ dS/S³ becomes (y⁴−y⁶)dy/(8t²). [Cut.primitive, finite_sum and sum_rule](Cut.lean) prove the substitution, finite integral and improper limit 1/(140t²). Positivity permits Tonelli interchange. Combine [Cut.lift](Cut.lean) with the [earlier constant-field trace](../../LAW-0220/stress/README.md) at b=|qB| to obtain

    lim_{b→0} Θ(b)/b⁴ = 7/(1440π²) ∫ dν(t)/t²
                      = 49/(72π²) ∫₀^∞ R(S) dS/S³.

This relates two responses of the same scalar operator. It requires no unknown mass-dependent open-probe overlap. Extra local field-fourth terms, different charge magnitudes, spins or interactions can spoil it. The trace concerns a field difference. A cosmological constant is invisible.

**Certified bandwidth bound.** The base μ density is ≤C=(P+Σj)/B<8.386. Thus R(S)≤min(M₂,C S³/192) by integrating t² through S/4. Omitting S below .001 and above 100 costs at most C·.001/192+M₂/20000 in the integral, below .657% of its base value. This assumes exact coverage inside the band. Uniform read error δ there adds up to δ(10⁶−10⁻⁴)/2, so the three-band error budget is unsuitable for direct sum-rule reconstruction. Without a density constraint, replacing a small fraction f of ν by the same mass weight fM₂ concentrated at t=f changes R by at most fM₂ everywhere but adds fM₂/f² to the inverse moment before subtracting the removed fraction. The ideal identity is ill-conditioned to light states.

**Analytical uniqueness.** For exact R at every S>4, expand (1−4t/S)^(3/2) in 4/S on the compact mass support. On each closed subdisk of radius below one the series converges uniformly. Every coefficient is a nonzero binomial factor times a moment of ν. Equality on any open subinterval above 4 gives all moments by analytic uniqueness. Uniform polynomial approximation on [0,1] then identifies the finite measure. This result is restricted to the scalar representation and fixed charge normalization.

## A rival that survives finite observations

**Analytical and certified.** Modify only the flat part P/B of dμ/dt. Add P/B on [.8,.9] and subtract (217/271)P/B on (.9,1]. The ratio of the two t² integrals is 217/271, so M₂ and the leading strong-field trace agree. The new density remains positive. Compensate the squared source overlap by the reciprocal ratio of new to old determinant densities to preserve every linear source response. All three absorption bands are unchanged since 3.03<4·.8. The weak trace coefficient increases by 1.76988×10⁻⁶. At exact S=8 the new R exceeds the base by [.0007214,.0007252] from 1024 interval boxes on each modified piece.

For any finite list of positive-frequency bands bounded away from zero, choose a closed interval of positive masses strictly below every onset S/4. On that interval the finitely many smeared kernels and the constant are analytic through zero. Orthogonally project g(t)=1/t² in L²(dν) on this interval onto their finite span. The residual h cannot vanish since analytic agreement would extend to zero where g diverges. Take h zero elsewhere. It is bounded, orthogonal to each test and satisfies ∫hg dν=∫h²dν>0 by [Cut.stress_rival](Cut.lean). Small multiples in the replica factor 1+δh preserve positivity and all these probes while varying the weak stress. This covers any finite number of the specified absorption averages.

**Scope.** Eight Lean theorems compile under Mathlib 4.19.0. The primitive uses an explicit change of variables to avoid a missing square-root derivative import. Composition simplification and endpoint tactics were corrected in compilation. Z3 checks reduced algebra and controls. The regulated determinant, analytic continuation, spectral interchange, identifiability and physical coupling remain analytical. Duration and length come from background momentum, field and metric calibration. A fundamental metric survives. No Planck identification, event density, mass multiplicity or universal stress coupling follows.
