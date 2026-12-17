# Which gravitational coupling does free fall constrain?

[Forecast](plan.md) · [Gravity proofs](Gravity.lean) · [Vacuum proofs](Vacuum.lean) · [Exact guard](formal.py) · [Free fall](weight.log) · [Density](witness.log) · [Replay](replay.sh)

## Two physically distinct additional interactions

**Analytical model.** For a scalar bound-state pole Φ of mass M, add a term −ξ R |Φ|² to the Lorentzian matter Lagrangian (mostly plus). This shifts the local mass squared by ξR. Its flat metric variation contributes the identically conserved improvement 2ξ(ημν □−∂μ∂ν)|Φ|². A derivative of the entire bilinear measures momentum transfer, so the term vanishes at zero transfer. In the slowly varying limit its anomalous acceleration would be −ξ ∇R/(2M²). In the ideal exterior vacuum Einstein solution R is zero or constant even though tidal curvature is present. Thus the orbital Eötvös measurement cannot by itself bound this coefficient. A source-contact term, the spacecraft's material, nonconstant Ricci curvature or extra propagating fields would require another calculation. For an imposed Fourier mode R/Λ²=Q cos(kx) with Q=k²/Λ², the normalized mass-squared response amplitude is ξQ. At Q=1 the choices 1/1024 and 2/1024 differ by .0009765625 while sharing the zero-transfer result. This is a diagnostic in an imposed metric, without an observed curvature wave.

**Distinct fifth-force hypothesis.** Allow a very light scalar φ to change the dimensionless electromagnetic coupling with d ln α/dφ=d_e. A body has worldline action −∫M_i(φ)ds. In the quasistatic limit the extra acceleration is −(∂ ln M_i/∂φ)∇φ. Write the component along the usual free-fall direction as

    a_i/g=1+D_e Q'_{e,i}+D_m Q'_{m,i}.

The D coefficients absorb the external scalar gradient and any common acceleration rescaling. In the electromagnetic term D_e=−d_e ∂∥φ/g with g the common reference. Q′ denotes the composition-dependent part of a logarithmic mass sensitivity. The second coefficient allows light-quark mass variation. Use the rounded charges in [Bergé et al., Table I and Eqs. 8–11](https://arxiv.org/pdf/1712.00483#page=3), following [Damour and Donoghue](https://doi.org/10.1103/PhysRevD.82.084033). They approximate the mass response of real alloys. This tests how a new coupling would weight electromagnetic energy, primarily nuclear Coulomb effects. It does not measure the gravitational acceleration of positronium.

| Alloy | Q′e | Q′m |
|---|---:|---:|
| Ti/Al/V | .0019 | .0826 |
| Pt/Rh | .0038 | .0859 |

Take the [final MICROSCOPE result](https://arxiv.org/abs/2209.15487) η(Ti,Pt)=(−1.5 ±2.3 statistical ±1.5 systematic) ×10⁻¹⁵. Maintain Ti first for the sign. For one coefficient D and the corresponding pair x,y, the exact formula in the assumed acceleration model is

    η=2D(x−y)/(2+D(x+y)),   D=η/[x−y−η(x+y)/2].

**Certified conditional bounds.** [Arb](weight.py) evaluates at the stated decimal inputs. At nominal charges, center ± twice the quadrature error gives D_e in [−2.101,3.680] ×10⁻¹² with D_m=0. The table expands each charge by .00005 in both directions to stress rounding. For an absolute η limit L use L/(y−x−.0001−L(x+y+.0001)/2). This covers rounding, excluding additional uncertainties in nuclear modeling or neglected interactions. The two-error screens are illustrative conventions and make no coverage claim about systematics.

| Screen | Absolute η limit | Absolute D_e if D_m=0 | Absolute D_m if D_e=0 |
|---|---:|---:|---:|
| Review gate | 10⁻¹³ | 5.556×10⁻¹¹ | 3.126×10⁻¹¹ |
| Center ±2 quadrature errors | 6.992×10⁻¹⁵ | 3.885×10⁻¹² | 2.185×10⁻¹² |
| Center ±2 summed errors | 9.10×10⁻¹⁵ | 5.056×10⁻¹² | 2.844×10⁻¹² |

**Adversary.** At the nominal charges the entire line 19D_e+33D_m=0 gives η=0 where both accelerations are positive. Two bodies alone do not impose the separate bounds once both effects are admitted. A different composition pair with linearly independent sensitivities is needed. Neither ξ nor the scalar gradient or its coupling to α is predicted by the quadratic tower. No measured one-coefficient limit is a determination of ξ.

**Atomic application.** For fixed constituent masses m and rm with Coulomb ground binding B=mα²r/[2(1+r)], the mass sensitivity due to this binding alone is −2B/[m(1+r)−B]. The factor two comes from differentiating the energy. A coefficient multiplying the binding fraction directly would obey another convention. At 1/α=137.036, r=1 for positronium and r=1836.152673426 for hydrogen from [NIST](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme), the sensitivities are −1.33129×10⁻⁵ and −2.89700×10⁻⁸. Under the one-parameter quadrature screen the absolute *difference of these contributions* to a/g is below 5.160×10⁻¹⁷. This excludes all changes to constituent masses, other binding, environment and lifetime effects. It is not a bound on total Ps–H differential acceleration.

## Vacuum and event-density theorem

**Analytical no-go with certified finite witnesses.** In the LAW-0208 filter family, there exists a fixed set of twelve readings for which the set of compatible **finite** event rates is unbounded above. This holds even with any nonzero uniform absolute accuracy requested on the full spacelike response curves around the base. Consequently no finite upper estimator from those twelve readings is valid everywhere on this family. A universal externally imposed maximum spectral support, a direct measurement of the first stress moment or exact analytic curve data change the premise.

Use [the old five rows](cuts.py) (copied with [fine quadrature](fine.py) from LAW-0208). In units c=ℏ=1, at squared energy t≥a and β=√(1−a/t), each row (a,s,d) gives T=[(s−2d)β⁵+5dβ³]/30 and J=[(s−2d)β³+6dβ]/3, zero below threshold. Sum rows. Fix B=8 log 2/3, take f(t) monotone in [0,1], and define

    ∫fT=B,  X(Q)=∫t fT/(t+Q)/B,   z(Q)=∫fJ/(t+Q),
    ρ=∫t fT,   H=∫t fT [2/(t+2)]².

H models a finite detector with a supplied scale and bounded weight t[2/(t+2)]²≤1/2. The rate hypothesis assumes unit conversion efficiency. The old nine pins use normalization, z(0), X and z at .25 and 1, entropy E, signed curvature contact K−E and f(0). The old [114,258,136.85-fold witness](../../LAW-0208/induction/density/README.md) remains intact. Add X and z at 4 and H, using a new base to exhibit the stronger obstruction. With m_j²=a_j/4 and I_j=∫₀^∞f(t)exp(−m_j²/t)dt, E=Σ(s_j+d_j)I_j/(24π), K=Σc_j I_j/(24π), c=(−28,64,−47,11,0). These are the inherited entropy and contact **prescriptions**.

1. Normalize each sharp cutoff u by f_u=B 1_{t≤u}/∫₂ᵘT. Only the final convex mixture must obey the unit cap. Use the twelve cutoffs 3,4.25,5,6,9,12,20,36,80,10,15,24 with shares .01 except .89 on 80. The columns record the stress share, z(0), pairs (1−X,z) at .25,1,4, E,K−E,f(0),H. [560-bit Arb](witness.py) encloses the determinant away from zero, about 4.66485×10⁻²⁷. The mixture cap is below .454. The small determinant makes low-precision inversion a poor check.
2. At integer n append support n² and denote its column by c. Change the shares by d/n, d=(−M⁻¹c,1) for column matrix M. The exact cancellation preserves all twelve readings by definition. T tends to 25/2. Each normalized column remains bounded as n grows, since z is O(log u/u), the entropy integrands are bounded before normalization, and H is a bounded response. Thus d remains bounded, and all adjusted shares stay positive for sufficiently large n. The cap is unchanged. The rate of the last column is asymptotic to B n²/2, so its added share alone contributes asymptotically B n/2. Each mixture has finite support and rate. Convex interpolation with the base also realizes **any prescribed larger finite rate**.
3. For each Q, 0≤X≤1 in each column and 0≤z(Q)≤z(0). If signed changes x_i sum to zero and y_i=x_i h_i with 0≤h_i≤1, then 2|Σy_i|≤Σ|x_i|, by centering at 1/2. Hence sup|ΔX|≤Σ|d_i|/(2n) and sup|Δz|≤Σ|d_i|z_i(0)/(2n). Both vanish. Choosing n arbitrarily large also retains these bounds after interpolation. No analogous uniform claim for QX or for relative errors at high Q follows.

| Certified n=10¹² comparison | Base | Alternative |
|---|---:|---:|
| E | 2.431901129 | identical |
| K−E | −2.426064408 | identical |
| H | .231473788 | identical |
| ρ | 78.92407775 | 9.241962408×10¹¹ |

The ratio exceeds 11.7099 billion. Uniform errors are below 1.878×10⁻¹⁰ in X and 2.625×10⁻¹² in z/316.018149876. The equality is by exact linear solve of an invertible matrix, while Arb bounds invertibility and feasibility. These are synthetic fixed pins on a distinct filter family. They do not impose the light charged spectrum of LAW-0209.

**How to defeat this witness.** B Q X(Q)=∫t fT Q/(t+Q) increases to ρ. This scaled high-momentum reading would identify the rate in the limit. For known support ≤U, Q/(Q+U)≤BQX/ρ≤1 at each positive Q. At Q=100U, spectral bias is under 1%. For this pair U=10²⁴, a further 1% relative observation error still leaves disjoint reading intervals. Such a test needs multiply calibrated absolute precision in X, a known spectral ceiling, physical bandwidth and an independent unit conversion. A direct absolute count over known four-volume would also supply the missing moment if efficiency were established. Exact X on an open interval fixes all Q>0 by analyticity and therefore the limit. This does not protect against measurement error.

## Proof scope and replay

Only Lean Std is imported. No previous LAW declaration is imported. [Gravity.lean](Gravity.lean) proves zero and nonzero curvature factors, composition cancellation and the exact ratio implication on cleared integer variables. [Vacuum.lean](Vacuum.lean) proves the centered estimate for arbitrary lists, the uniform consequence, a support comparison step and the impossibility of a finite estimator from any sequence satisfying the stated pin and growth hypotheses. Apply the last theorem to the integer part of 4ρ/B and ceilings of candidate upper bounds. The continuous argument supplying its hypotheses, real integrals and extension by continuity from rational or integer ticks remain analytical. [Z3](formal.py) checks local inequalities over real variables. The initial Lean proof required unfolding the chosen index on both sides. No unresolved declaration remains. The [driver](replay.sh) checks the frozen forecast and source hashes, then replays Lean, Z3 and interval certificates with LAW-0209 dependencies.

Gravity uses a background lapse, wave number and orbital geometry. Vacuum uses externally normalized rates and volume, with no dynamical cosmology. Neither derives duration or length from the order. A fundamental metric yielding the same records remains allowed in both.

## Independent follow-up · Can a nearly critical projected spectrum bind relativistic matter?

[Separate forecast](schur-plan.md) · [Finite comparison](Schur.lean) · [Exact guards](bands.py) · [Shared tower inputs](schur.py) · [Exploratory refinement](refinement.md)

**Decision.** In the spinless instantaneous model with the k=5 log-compensated projected photon, the binding Bₐ satisfies 1≤Bₐ/B₀≤1.0002. The primary criterion was 1.01. This sharper version uses an additional arctangent estimate. Positivity of the exchange kernel is essential. The proof is an analytical Schur comparison with certified moment and polynomial inequalities. This does not bound relativistic field theory with spin, pair creation, self energy, transverse exchange and recoil.

Take the relative momentum p and exchange masses in electron units, α=1/137.036, κ=α/2, y=p²+κ², B₀=κ² and T(p)=2√(1+p²)−2. Let V be the positive attraction subtracted from T. Its convolution kernel is 4πα times

    D(Q)=1/Q+∫dν(t)/(Q+t),   Q=|p−p′|²,

with measure d³p′/(2π)³. Assume N=∫dν≤173.472, L=∫dν/t≤.0002, Y(K)=K²D(K²)−1≤1 for K=10¹¹. Then S=∫dν/√t≤√(NL)<.19. For the projected connection D=Z/[Q z(Q)]−Z/M₀ after rescaling to electron units, where M_j=∫tʲφJ dt in the tower conventions. The positive Stieltjes form follows from the parent spectral reduction. Its large-Q coefficient is 1+N=Z M₁/M₀² and its constant term at zero after subtracting the photon is L≤m_e²∫φJ/t² dt/Z in electron units. [Matched calculation](schur.log) uses the shared k=5 spectrum and evaluates the inequalities independently. N=173.4710131694, L<.000154859 and Y(K)=.5700205473. The relative margin 1−πα(1+N)/4 is only .000049525. The old local contact is absent by the parent choice of connection. A direct contact would invalidate the premise.

**Schur bound.** Choose h(p)=1/y²+2/y. For any r>0 the scalar inequality 2ab≤a²r+b²/r holds. Use r=h(p′)/h(p) for a=|ψ(p)|, b=|ψ(p′)|. Integration against the symmetric positive kernel gives

    ⟨ψ,Vψ⟩ ≤ ∫ |ψ(p)|² (Vh)(p)/h(p) d³p/(2π)³.

Thus Vh≤(T+B)h is sufficient for binding ≤B. The weight need not itself have finite kinetic expectation. One can start with compactly supported smooth test states. Here the relative UV bound is also strictly below one by the row comparison with its asymptotic ratio πα(1+N)/4, so the lower-bounded form extends by continuity. The opposite inequality Bₐ≥B₀ follows from the Coulomb ground-state trial since T≤p² and the extra Yukawa terms are attractive. This statement concerns the bottom of the spectrum.

The Fourier transform of 1/y is exp(−κr)/(4πr). Multiplication by the Yukawa potential and radial inversion use the integral of exp(−br) sin(pr)/r, equal to arctan(p/b) by differentiation in p. Differentiating once in κ² gives the first term. Thus, including the massless atom,

    Vh = ∫ [1/(p²+(κ+√t)²) + 2α arctan(p/(κ+√t))/p] (δ₀+dν).

At p=0 take the continuous limit. The following bounds are certified by [Z3](bands.log) after these analytical steps. Use π<3.141593 and d=.0002+2α·.19.

1. At 0≤p≤.014 use Vh≤1/y+d+4. Then T≥p²−p⁴/4 suffices with B=1.01B₀.
2. At .014≤p≤10 use Vh≤1/y+d+πα/p. Here T+B₀≥y/(1+p²/4). Clear denominators on the three logged subintervals. This test needs no extra binding allowance.
3. At 10≤p≤2×10⁶ the first term times p² is at most 1+Y(K)≤2 by monotonicity. The mass below K² carries at most 2Y(K) extra weight. Above K² use arctan≤p/K. Thus p² Vh≤2+2αp(3π/2+174p/K)≤4p−4.01≤p²Th.
4. At p≥2×10⁶ the bound p² Vh≤174.472(1+παp) still lies below 4p−4.01. This margin depends sensitively on the high-energy charge assignment.

**Exploratory refinement.** For p>0 use arctan(w)≥w/(1+w²) for w=κ/p, by differentiation. At small p replace 4 by min(4,πα/p−α²/y). [Exact checks](refine.log) pass both .001 and .0002 fractional tolerances. At .0001 this particular upper estimate is insufficient at p=1/128. That failure does not show the physical binding misses .0001. Lean checks the finite sum and scalar comparison on integer ticks. Z3 checks weighted comparison and interval inequalities over the reals. No earlier Lean declaration is imported. This uses a prescribed kinetic dispersion, momentum and mass scale. Neither time nor distance is generated by the probe.
