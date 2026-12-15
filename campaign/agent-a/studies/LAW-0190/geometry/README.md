# Are equal speeds enough for a common gravitational response?

**No.** Two prescriptions agree on the entire flat theory of the mobile bound pair. One gives a limiting rest-energy lapse slope about **3.56122** against the constituent's 1. Maintaining a common zero-energy subtraction restores 1 in this test without using a redshift fit. This choice still leaves the response to a nonuniform lapse undetermined. These are external-metric tests in the flat-connection, leading large-N theory.

[Initial plan](protocol.md) · [Stable alternative](stable.md) · [First scores](test.log) · [Subtraction extension](subtraction.md) · [Subtracted scores](subtraction.log) · [Gradient challenge](gradient.md) · [Gradient scores](gradient.log)

## Before weighing a pair, check the state

Use two charged N-vector flavors. Write x=m², H=x+1.5(1−product of (2+cos k)/3), L(x)=∫log H and J=L′ with normalized Brillouin measure. First select g so the rest pole is 1.5 times the constituent energy. This control differs slightly from the main fixed-κ calculation.

In the usual model u(ρ₁+ρ₂)²/(2N)−g|O|²/N choose the bare mass squared b=x−2uJ(x) at unit lapse. A uniform flavor-splitting field τ≥0 gives two determinant masses y±τ and, relative to the symmetric saddle, the density

$$
 F=\tau ^2/g+L(y-\tau )+L(y+\tau )-2L(x)-2J(x)(y-x)-(y-x)^2/(2u).
$$

Here y is the density multiplier. Maximize over y≥τ before minimizing over τ. This is the constrained homogeneous large-N saddle comparison. Concavity follows from L″<0. At y=τ the zero mode can carry the excess density (τ−b)/u−J(0)−J(2τ) in the thermodynamic limit. Thus a sufficient test for preemption **for every u>g/2**, including the parent's u=g, is a negative slope and negative F at the boundary even when the last term is dropped and τ>x. Both the slope and value only decrease on restoring that term.

| m | g | Boundary derivative divided by x at τ=8x, 1/u=0 | F/τ² there | Same trial at g/4 |
|---:|---:|---:|---:|---:|
| .1 | .878199 | −10.868 | −.39438 | 3.02171 |
| .05 | .773420 | −13.881 | −.58299 | 3.29589 |
| .025 | .695683 | −16.203 | −.71764 | 3.59467 |
| .0125 | .633297 | −18.278 | −.83337 | 3.90374 |

These are numerical signs with large margins. The weaker attraction passes the finite trial list at 1/u=0, without a global stability inference. The positive local stiffness of the original symmetric solution does not protect equilibrium. The quartic redshift rows at u=2 are formal diagnostics only. Keeping the bare g(.1) across the other masses even makes the local stiffness negative.

For the bounded σ alternative the same saddle issue has a different answer. For uniform splitting τ<x the determinant adds ∫log(1−τ²/H²). Its terms of order 2n≥4 in τ cannot outweigh the site term from −log(1−τ²/x²)−τ²/x² since H≥x. A positive quadratic coefficient suffices in this uniform test. The main study treats general configurations.

## A lapse prescription and the binding contribution

Use a static lapse λ near one and the [positive face prescription](../../LAW-0189/geometry/README.md). Multiply the entire contact potential and the σ coupling by λ. In particular the inverse pair response after dividing by λ is 1/g−λΠ. Both vertex variations and the local potential variation are necessary. The σ wall has no quadratic term. With spatial product B, h=1/4, D=x+1.5(1−B) and time frequency ω,

$$
 H_\lambda =\lambda D+(hB/\lambda )(2-2\cos \omega ),\quad E=2\operatorname{asinh}(\lambda \sqrt{D/B}),\quad A=\lambda /(2hB\sinh E).
$$

The scalar line is A exp(−E|t|). For pair momentum P use k±P/2, S=E₊+E₋. Summing the two-line time series below threshold gives

$$
 \Pi (Y,P)=\int d\mu _3\, A_+ A_- \frac{\sinh S}{\cosh S-\cosh Y}.
$$

At the pole, with dots for derivatives in log λ at one, the energy derivative is

$$
 \Pi _Y\dot Y=-(1+\dot{\log g})\Pi -\Pi _{\log \lambda }-\Pi _x\dot x.
$$

The logarithmic redshift is the derivative divided by Y. For the original quartic the saddle supplies x=b+2u∫A. Its derivative is (ḃ+2u∂logλ J)/(1−2u∂x J). For the bounded model x=b directly. Regimes 0,1,2 in [test.log](test.log) respectively hold the action inputs fixed, choose ḃ to give unit rest-constituent redshift, and also choose the contact derivative to match the rest pair. At m=.1 the pair slopes are 3.60068, 3.60958 and 1. The corresponding moving readings are 2.80812, 2.81428 and 1.00749. Calibrating a single matter clock fails. A double calibration spends a new contact response.

## A subtraction rule that predicts the redshift

The following test was designed after the 1.5-ratio control. Set κ=1/(2π²) as in the lead study. Set x fixed, and compare fixing g under a lapse perturbation to **holding the same renormalized zero-energy contact** at each lapse,

$$
 1/g_\lambda =\lambda \Pi _\lambda (0,0)+\kappa .
$$

Neither uses an on-shell gravity slope. Both have identical λ=1 records. The second needs a law specifying the contact's dependence on the regulator. The flat action leaves this matching prescription open.

| m | Fixed g rest | Fixed g moving | Subtracted rest | Subtracted moving | d log g / d log λ for subtraction |
|---:|---:|---:|---:|---:|---:|
| .1 | 3.53810 | 2.77129 | 1.02225 | 1.02277 | .31816 |
| .05 | 3.55816 | 2.77283 | 1.00706 | 1.00736 | .28144 |
| .025 | 3.56112 | 2.77127 | 1.00212 | 1.00223 | .25332 |
| .0125 | 3.56136 | 2.77042 | 1.00062 | 1.00065 | .23062 |

Total axial |P| is the unit-lapse constituent rest energy. The two-axis control is in [subtraction.log](subtraction.log). Both subtracted directions and rest pass 1% at the two lightest primary points. The heaviest point fails. The constituent's logarithmic redshift is 2 tanh(E/2)/E and the linear fine photon gives 4 tanh(Eγ/4)/Eγ. Their low-energy limits are one. The photon comparison here uses the bare quadratic reference.

### Why the contact matters even in the scaling limit

Let vᵢ=(1−cos kᵢ)/3. Write Tᵢ=1.5 vᵢ Πⱼ≠ᵢ(1−vⱼ) and R=H−x−Σ Tᵢ. R is 1.5 times the probability of at least two successes with independent probabilities vᵢ. The chosen lapse differentiates H to H−2T₀ at one. Averaging the zero-energy bubble derivative over the four equivalent axes gives the exact identity

$$
 C_x=-\partial_{\log \lambda }[\lambda \Pi _\lambda (0,0)]_{\lambda =1}
 =\int d\mu _4\frac{x+R}{H^3}>0,\qquad
 r_{\rm fixed}-r_{\rm sub}=\frac{C_x}{Y\Pi _Y}.
$$

For the first numerator term only the low-momentum region survives as x→0. Rescale k=2√x q in H=x+k²/4+O(k⁴). Radial integration gives 1/(2π²). For the R term, R=O(k⁴) gives an integrable majorant near zero. Its limit by direct four-dimensional quadrature is .313388315. Together C tends to about .364049. The wall at σ=0 supplies neither term.

At rest put r=Y/E₀<2 in a compact subthreshold range. The infrared difference Π(Y,0)−Π(0,0) tends to Φ(r)=∫₀¹−log(1−r²s(1−s))ds/π². This follows by combining the two continuum denominators, shifting under the threshold and subtracting the zero-energy value. With rescaled momenta, subtraction and even symmetrization leave a tail of order q⁻⁶. The differentiated slope YΠ_Y tends to rΦ′(r).

One must check the lapse derivative too. The three-dimensional zero-energy integrand W₀=λA² coth E has logarithmic derivative (v−3v²)/(1+v) at v=tanh²(E/2). The nonzero integrand is W₀/(1−Z), Z=sinh²(Y/2)/sinh²E. Along Y→λY, the derivative of log Z is Y coth(Y/2)−2(1+v). Both derivatives are O(E²) near zero. With Z bounded away from one and Z=O(x/E²), the integrated derivative of the difference is O(x log(1/x)). Thus the subtracted pole has limiting rest redshift 1. For κ=1/(2π²), r≈1.495585, rΦ′≈.142139, giving **1+C/(rΦ′)≈3.56122** when the bare contact is held fixed under the lapse change. The small derivative of log g required by subtraction matters because 1/g grows. This calculation concerns a response to a prescribed deformation of a lattice regulator. A pure change of time coordinates in a covariant theory would already require a unit redshift.

## Varying lapse and vacuum ambiguity

After the uniform test we added the earlier site insertion −2ξ Δλ |φ|² per flavor with ξ=1/6 versus zero. Use the same local contact in both prescriptions and adjust the σ wall to the changed local mass squared. Test the signed off-diagonal response from P to −P at a unit Fourier coefficient of the lapse, keeping an infinitesimal perturbation. A cosine with two distinct components contributes half as much per component. The insertion is 2ξ Q² with Q²=4 sin²P on the axial ray. Differentiating either constituent produces the triangle T with propagators at spectator k and active k±P. At unchanged frequency s=2−2cos ω the active lines are 1/[h Bᵢ(s+zᵢ)], zᵢ=Dᵢ/(h Bᵢ). Use their partial fraction difference divided by z₂−z₁, including both h B factors. The added off-diagonal pole-energy matrix element is **+4ξ Q² T/Π_Y**. The sign is for the symmetric standing-wave shift with positive real insertion. The antisymmetric shift reverses it. The difference between the two rules divided by Y is 3.513, 3.265, 3.186 and 3.162 at the four masses. All uniform records coincide. A nonuniform measurement would distinguish them. No tensor gravity dynamics is implied.

With the stated Gaussian normalization the homogeneous leading matter free energy per replica and coordinate site is 2∫[log(hB/λ)+E] on the bounded symmetric saddle. Its lapse derivative is 1.478745 at m=.1 with fixed x. For the quartic include −λ(x−b)²/(2u). Stationarity cancels the implicit x derivative there. An independent shift cλ adds c to either derivative and cancels exactly from all normalized records at fixed geometry. This omits absolute gauge and measure conventions. Neither Newton's constant nor a vacuum source follows.

**Time** comes from the imposed transfer axis and lapse. **Distance** comes from the cubic spacing, Fourier labels and chosen spatial perturbation. A fundamental metric with the same records remains allowed.

## Reproduction

Run bash geometry/replay.sh in LAW-0190. [test.py](test.py) uses Gauss–Legendre spatial nodes transformed by k=πs³. An early zero-mass control lost precision in 1−B and was replaced with a telescoped sine-square expression. Uniform lapse derivatives are checked against symmetric finite differences. [subtraction.py](subtraction.py) includes a direct four-dimensional check. The first 40-to-60 refinement drift of 3.92×10⁻⁵ missed the tolerance with the two extra small masses. Refining to 76 reduced the drift to 2.64×10⁻⁸. [gradient.py](gradient.py) uses the derivative limit near a divided-difference tie and checks the zero-transfer result against −Π_x/2. Errors here are convergence diagnostics. [Shift.lean](Shift.lean) and [guards.py](guards.py) check nine cleared integer reductions and twelve real arithmetic queries including one satisfiable control. The saddle comparison, limits, derivatives and physical interpretation are analytical or numerical. The proofs do not certify the quadrature or a gravitational theory.
