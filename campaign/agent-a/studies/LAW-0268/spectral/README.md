# A covariant rapid sink with a sharp light pole and no heavy resonance

**Locality and positivity allow rapid work on a hidden sector.** A continuous family of canonical Klein–Gordon fields with a 0.906 GeV gap accepts over 99.37% of the incident energy by 0.3/m, including energy that can return. The static light range stays 52.9204 μm. Only about 6.34% of the canonical radial spectral weight lies between .5m and 1.5m. A narrow heavy resonance disappears.

**The energy need not reheat visible matter.** A separate finite quadratic example with the same fast response redshifts almost exactly as dust. It needs 6.14021–6.14024 e-folds for an eight-decade density fall. That costs about 1.535 extra e-folds against prompt radiation. This example fails the inherited .1 e-fold tolerance.

[Protocol](design.md) · [Moment challenge](extension.md) · [Finite extension](finite.md) · [Arb code](measure.py) · [Enclosures](measure.log) · [Independent numerical dispersion check](cross.py) · [Quadrature log](cross.log). Run `bash replay.sh`. The identities, bounds and reductions below are analytical. Arb checks their arithmetic, sign brackets and integrated spectral window. No fit to observed spectral data has been made.

## Local completion of the homogeneous kernel

Use [LAW-0267](../../LAW-0267/response.md) parameters m=√32 G²/f, G=1555848.307 GeV and f²=.938272 M with M=2.435×10¹⁸ GeV. Set frequency units m, dimensionless time t=mτ, γ=10, Λ=100 and g(r)=max(r−.99f,0). Use independent real fields qν, ν≥0 with conventional Lorentz-invariant kinetic terms and potential

    V_b = (m²/2) ∫ μ² [qν−cν g(r)/μ²]² dν,
    μ² = ν²+δ²,    cν = ν√Cν,    Cν = (2γ/π) Λ²/(ν²+Λ²).

Their spectral measure is local in spacetime, with a continuous species index. The homogeneous response selects a state, while the equations require no preferred velocity. The fields have a positive energy and retarded propagation inside the light cone. Equivalently use finite canonical approximations and their positive spectral limit. A [covariant reservoir construction](https://arxiv.org/abs/1501.06594) provides background. A continuum with infinitely many species poses additional problems for quantum gravitational stress, as already suggested by [the generalized-free-field stress tensor problem](https://arxiv.org/abs/math-ph/0209035). Here the dynamical calculation concerns classical coherent displacements and the Gaussian two-point response. It does not quantize the reservoir's gravitational backreaction.

Eliminating the fields at Euclidean invariant z=p²/m² gives the radial inverse, in units m², before mixing with the light field. Partial fractions give

    D(z) = 1+z+C−γΛ²/(Λ+√(z+δ²)),
    C = ∫ cν²/μ² dν = γΛ²/(Λ+δ).

The term C from the square cancels the static integral. The contact costs 999.999 m² at δ=.0001. Reducing that contact by an independent fraction greater than (1−ρ²)/C≈.000978 destabilizes the mixed static block if all else stays fixed. This mechanism protects neither the parent matter tadpole nor higher loops. The coupling profile, bath, masses and subtraction are new inputs.

At δ=0 and homogeneous Laplace frequency p, D(p²)−1−p²=γΛp/(Λ+p), exactly the Drude response. A gapless bath has a cut down to zero. Even the static equilibrium displacement in different backgrounds is infrared singular in the usual field norm. A nonzero δ resolves this and changes the response below threshold. A static subtraction by itself cannot guarantee a true particle pole.

## Mixed spectrum and two distinguishable predictions

Let x=(.0755 GeV)²/(fm) and ρ=.1496283575. Take the cold mixed inverse with diagonals D(z), x²+z and off-diagonal −ρx. Normalize both sources canonically at high momentum. All kinetic terms are positive. At z=0 the potential is positive by completing the bath squares and ρ²<1. Hence each finite system has a positive Källén–Lehmann matrix measure by orthogonal diagonalization. For an independent continuum check, continue to z=−s−i0. Above δ² write

    X−iY = D(−s−i0)−ρ²x²/(x²−s),
    Y = γΛ²√(s−δ²)/(Λ²+s−δ²),
    ρ_rad(s) = Y / [π(X²+Y²)].

The full matrix's imaginary part is positive semidefinite by inversion. The apparent singularity at s=x² in this scalar expression is removable by taking the full determinant. There are no upper-half-frequency growing poles. The cuts are timelike and shared by both sources.

* **Gapless.** For nonzero mixing the light pole cannot stay on the cut as a stable state. The imaginary part of the determinant there vanishes only at x², where its real part is −ρ²x². At small x the light fractional width is approximately γρ²x/√(1−ρ²)=9.43×10⁻¹⁷. The static radial self-energy scales as γ|p| at low spatial momentum in units of m. A long-range continuum tail is possible even if a narrow line fits local data.
* **Gapped.** For δ=.0001, D(−s) stays above .99899 through threshold. The angular Schur complement x²−s−ρ²x²/D(−s) strictly decreases from positive to negative. There is exactly one physical pole below threshold. At s=sₗ its angular residue is Z=[1+ρ²x² D′(−sₗ)/D(−sₗ)²]⁻¹. Arb gives 1−Z≈1.940×10⁻²⁸, radial weight ≈3.880×10⁻³³, mass 3.728749 meV and range 52.9204233 μm. At spacelike z=x² the correction is only 8.66×10⁻²⁷. The gap shifts the leading angular mass negligibly but restores an actual isolated pole.

To see what became of the heavy pole set w=√(z+δ²) and multiply the mixed determinant by Λ+w. The result is a degree-five polynomial. Five disjoint sign brackets in [the log](measure.log) exhaust all roots. The physical and shadow light roots have w near ±δ. The other three are real negative w with positive z, giving second-sheet imaginary frequencies with magnitudes .100815, 11.1677 and 88.7315 in units m. None is an oscillatory heavy resonance. A radial source at frequency m gives ρ_rad(1)=.0318311. Integrating over .25≤s≤2.25 by 8192 interval cells in √s gives .0634±.000028. A narrow line containing most of that canonical source's weight would reject this bath.

The first three sum rules are ∫dP/s=1/(1−ρ²), ∫dP=1 and ∫s dP=1+C for the radial measure including the light pole. They follow from the static inverse and high-frequency expansion. The tiny pole contributes .0229014 to the inverse moment. The continuum tail is proportional to s^(−5/2), so the second positive moment diverges. [Numerical quadrature](cross.log) checks the three finite moments and Euclidean propagators. The finite approximation below has all moments.

## The short passage retains almost all its speed of transfer

For the nonlinear launch keep the parent's dominant potential G⁴(1−u⁴)², u=r/f, initially u=.99 with v=u′=√[1−(1−u⁴)²]/4. Omit the negligible cosmological drag here. The retarded friction on the active side is the convolution of v with

    Kδ(t) = ∫ (cν²/μ²) cos(μt) dν.

Through T=.3 its difference from γΛ exp(−Λt) is at most ε=γΛ−C+γΛδT<.0311 by μ−ν≤δ. Energy conservation bounds |v|≤1/4. On .99≤u≤1.02 the radial force |u³(1−u⁴)/4| is less than .025. Thus the error drive against the zero-restoring-force Drude problem is at most .025+εT/4. Its positive velocity impulse kernel is

    K=(b exp(−at)−a exp(−bt))/(b−a),    a,b=(100∓√6000)/2.

Its integral through infinity is .1. Hence |v−v₀K|≤.002733. The resulting lower speed stays positive and upper displacement stays below .03 through T, closing the strip by continuation. At T, 1.01329<u<1.01494, v<.01247 and the bath energy fraction exceeds .99378. The calculation uses the incoming radial trajectory separately from the cold spectral measurement. It does not equate the inflationary angle to the cold minimum. The quantity bounded is total bath work at the deadline, including reversible energy. The proof says nothing about escape by the first instant u=1.

## A constraint independent of the detailed reservoir

Consider any such passive **linear** reservoir with a canonical radial source, unit static radial stiffness after relaxation, no light mixing during this test, and the same initially displaced equilibrium. Assume a finite first spectral moment and that the switch stays active in the indicated strip for T=.3. For unit radial impulse in the linear problem the velocity response is

    R(t)=∫ cos(√s t) dP(s),    ∫dP=1,    ∫s dP=1+C.

Linearize about the initial coordinates with stiffness one in bare radial units in addition to the contact. Restoring the actual radial force adds a drive F(u)+u−.99, bounded by .055. Duhamel's formula and |R|≤1 bound |v(T)−v₀ R(T)|≤.055 T. If the bath holds at least .95 at T, then 16v(T)²≤.05 and

    R(T) ≤ α = (√.05/4+.055T)/v₀ ≈ .289832.

For Pₕ the weight on .25≤s≤2.25, R(T)≥Pₕ cos(1.5T)−(1−Pₕ). Thus **Pₕ≤.67870**. Also cos(T√s) is convex on [0,π²/T²] since sin x−x cos x is nonnegative for 0≤x≤π. Extending it by −1 is a convex global minorant. Jensen gives 1+C≥(acos α/T)². The contact must exceed **17.11197 m²** in physical units. This rules out the proposed 70% narrow-band hypothesis and the small contact test. Additional external drives, noncanonical high-frequency normalization, nonlinear bath coupling within the strip or an incoming correlated state could invalidate the comparison. An observational test requires the same source calibration across the continuum and any pole.

## No reliance on divergent moments for the fast effect

Here is a finite construction, intentionally expensive. Retain ν∈[0,2000000]. In each .01 bin replace the measure cν² dν/μ² by one atom of equal weight at its weighted mean **μ**. Set each new squared coupling equal to the atom weight times its squared frequency, and include the corresponding contact. This defines 200 million positive canonical poles before mixing. The top mass is below 1.812×10¹⁰ GeV. All spectral moments are finite. This is an existence argument with bin-independent bounds, not a fit or a claim of minimality.

The removed tail has weight ≤2γΛ²/(π×2000000). Taylor's theorem on each bin limits the cosine-kernel error to C T²(.01)²/8 after summing, using the canceled linear moment and the variance bound for an interval. Combined with the gap error this gives less than .064. The same velocity comparison applies with the enlarged error. The nonlinear passage still delivers over .99364 to the bath at T.

### A separate complete quadratic history

To test the redshift without a thermalization postulate, extend the active linear coupling to all r and take the globally quadratic cold mass matrix with its same angular mixing. The normalized potential of the two visible coordinates is 16[(u−1)²−2ρx(u−1)θ+x²θ²] where θ is a canonical angular displacement divided by f, here treated as a harmonic coordinate. Prepare u=.99, v₀=√(1/16−.01²), θ=θ′=0, every bath coordinate at its displaced minimum and no bath velocity. This changes the potential and preparation away from the cold point. It is a controlled rival, not a continuation derived for the nonlinear launch.

Take flat FLRW sourced only by the homogeneous fields and zero offset. H₀=G²/(√3 M) bounds H. The norm of the velocity vector is at most 1/4 in dimensionless units, by the positive Hamiltonian. The total fractional energy loss to expansion through T is at most 6H₀T/m. A direct drag term adds at most 3H₀/(4m) to the radial drive. In solving the bath equations with the undamped Green functions, the bath drag terms enter the radial drive with norm bounded by another 3H₀T√C/(4m), since the vector of cⱼ sin(μⱼ t)/μⱼ has norm ≤√C. On the active strip |θ|≤T/4, |θ′|≤T(x²T/4+.02ρx). Thus the new force and drag fit the .025 allowance. The finite kernel estimate and these energy margins again give over .99364 in bath energy through the deadline. This statement is about the displacement-square plus kinetic energy of the bath at T. It permits returns after T.

### Which normal modes carry the energy?

Let I=∫ cν² dν/μ⁴=D′(0)−1. By convexity of 1/μ², the atomic sum I_N is no larger. For 0≤s≤δ²/4 the radial Schur complement before angular mixing is

    D_N(−s)=1−s−s Σⱼ (cⱼ²/μⱼ²)/(μⱼ²−s) ≥ 1−(δ²/4)(1+4I/3)=b> .9998.

Thus there is just one light eigenmode in that interval by monotonicity of the remaining angular Schur complement. Its squared frequency is below x² and its radial eigenvector component squared is at most (ρx/b)². The displaced initial bath has coordinate vector −.01 cⱼ/μⱼ² relative to its cold minimum, and each light eigenvector bath component is cⱼ/(μⱼ²−s) times the radial component. Its total initial energy fraction therefore obeys

    εₗ ≤ 16(ρx/b)² [v₀²+.01²x²(1+4I/3)²] < 4×10⁻³³.

All other normal modes have physical frequencies ω≥mδ/2. The spectrum is time independent and the rotation canonical. The Hubble drag commutes with this rotation. Each mode loses energy monotonically, so the small upper bound on the light mode holds at all later times in initial energy units.

### Uniform redshift bound

For one massive normal coordinate q in physical proper time put y=a^(3/2) q, with cosmological scale factor a initially one. Then

    ÿ+[ω²−(3/2)Ḣ−(9/4)H²] y=0.

For the total positive kinetic and quadratic potential energies, −3H²≤Ḣ≤0. Thus the frequency correction has magnitude at most 9H²/4. The auxiliary energy E_y=(ẏ²+ω² y²)/2 obeys |d ln E_y/dτ|≤9H²/(4ω). The transformation from (a^(3/2) q̇,a^(3/2) ωq) to (ẏ,ωy) and its inverse have norm at most 1+3H/(2ω). Let j=2H₀/(mδ) and N=ln a. Summing all heavy modes then including the light bound gives

    (1−εₗ) exp(−3N−D) ≤ ρ_total/G⁴ ≤ exp(−3N+D)+εₗ,
    D=4 ln(1+3j/2)+9jN/4.

Arb brackets the density 10⁻⁸ G⁴ at **6.14021<N<6.14024**. These limits include coherent oscillations and reversibility. Rapid radial depletion and near-dust redshift coexist. Visible equilibrium temperature, entropy and the late phase require new dynamics. This conclusion is limited to the homogeneous finite quadratic rival. Inhomogeneous relativistic quanta and genuine particle decays could behave differently.

The clocks here count cycles only after the masses and proper-time evolution are supplied. The light range uses a measured conversion and a metric Green function. Neither duration nor length follows from causal-order counts, and a fundamental metric with identical statistics remains allowed.
