# Does the induced pole determine the force?

**Certified counterexample at quadratic determinant order.** Two matter tags can give the same free dispersion, electrostatic work, soft cone and axial photon two-point function yet exchange **12.12% less** transverse amplitude at W=8 and transfer (0,2,0). Conversely a common modification can change the apparent photon residue by 21% while leaving every tagged single-photon exchange unchanged. Identifying what actually couples to the detector matters.

**Failed stronger prediction.** I expected the first rival to preserve the entire quadratic determinant. A mixed electric and transverse reading at (2,1,0) separates it by 5.09%. Exact equality of the two diagonal responses and this mixed reading eliminates the ambiguity at the measured wave within the tested class.

[Plan](plan.md) · [Hiding control](secondary.md) · [Mixed challenge](mixed.md) · [Precision test](ids.md) · [Lean](Filter.lean) · [Z3](guard.py) · [Finite responses](responses.csv) · [Independent checks](verify.py)

I received the canonical bulk Hamiltonian and prior wire studies. I had no new pole or pair scores when specifying these rivals. Use the same two marked complex species and their charge conjugates in every comparison, with equal masses, unit charge magnitudes and no bare photon action. The calculation concerns the Hessian of the matter determinant about zero field. It presumes a stable physical sector supporting that expansion. It does not establish a global minimum, a dynamical dressed work or a scattering cross section.

## Equal calibration and its cost

Use compact spatial link angles A, plaquette curl C with unit lattice differences, a=2π/W and periodic L³ boxes with L=4W. Replace A in the covariant shifts of each tag by

    Bᵢ = A + C† hᵢ(CC†) sin(CA).

Keep the temporal link unchanged. This is compact since additions of whole angle windings leave the correction invariant. Every exact gradient passes through unchanged. The matter potential 1+Σⱼ[w(Tⱼ(Bᵢ))²−1] is at least one for every configuration since each shifted Tⱼ is unitary and w≥1 on the circle. No simultaneous diagonalization of the three shifts is needed. The change respects cubic symmetry and charge conjugation. It costs extra spatial operators. L, R and H allow tag dependence, which a separate assumption of exact flavor symmetry forbids.

On the transverse plane the linear map has factors fᵢ=1+λhᵢ(λ), where λ=4Σ sin²(aqⱼ/2). It acts as identity on the longitudinal axis. The following choices define h by continuous extension at zero. Signs refer to tags, independent of charge sign.

| Law | First and second tag factors | Extra assumption |
|---|---|---|
| N | 1, 1 | baseline |
| U | 1+r, 1+r | common local smearing |
| L | 1+r, 1−r | two different local smearings |
| R | (1−r²±2r)/(1+r²) | two screened filters |
| H | R with r replaced by r(2−λ)/2 | additional zero at λ=2 |

Here r=λ/16. Rational filters have no singularity on the real spectrum and require a spatial inverse. Their analytic periodic symbols extend to a strip, giving exponential spatial decay rather than finite support. They are instantaneous on the supplied Hamiltonian slices. Local U and L refer to the added plaquette correction alone. The pre-existing axial spectral kernel itself has long tails.

All tags have identical free dispersion and identical response to purely temporal sources. The static mixed density-current term vanishes by time reversal. Hence the static electric work and force from the Gaussian action agree, including their finite-wave dependence. As λ→0 the factors approach one with differences of order λ. The infinite-volume leading coefficients agree assuming a massless transverse kernel there. On a finite torus the zero-mode holonomy curvature is shared and its tiny contribution to a discrete slope must be retained.

## An independent discriminator

For any axial wave, reflections decouple transverse fields from the remaining block at all frequencies. With p=f₁, m=f₂, set s=(p²+m²)/2. The complete transverse inverse propagator is multiplied by s, including the contact term. This follows by the chain rule since the first derivative of the source action vanishes. No bare action may be added in this reasoning. The axial poles remain fixed whenever s>0. Their residues referred to A scale as 1/s. Calibrated matter probes at the ends of the propagator multiply that by pm, p² or m². In U the apparent weight change is just the common linear field redefinition for this purpose. A separate probe sensitive directly to A would see it. In L and R the two tags truly differ.

Take the elastic slot from (1,−q/2,0) to (1,q/2,0) on tag one, with the y momenta reversed on tag two. Use x momentum ±1 on tag two. Half the difference of the signed exchange amplitudes cancels the charge part. The energies on each line are unchanged, y current vanishes by reflection, and x current flips on tag two. A phase reference or interference measurement, momentum preparation and tag resolution are required. This compares Born matrix elements in two total momentum sectors. It does not infer amplitudes from probabilities alone.

**Certified** at q=2. At W=8 the N odd coefficient in magnitude is 20.06006 in the stripped normalization below. The R ratio is 3713/4225. With known charge magnitudes, tag interchange preserves the cross ratio but swaps the two diagonal responses. All displayed ratios are rounded within .000002.

| W | L cross / N | R cross / N | R first diagonal / N | R second diagonal / N |
|---:|---:|---:|---:|---:|
| 8 | .969231 | .878817 | 1.477160 | .522840 |
| 12 | .992218 | .968993 | 1.247089 | .752911 |
| 16 | .997323 | .989305 | 1.145859 | .854141 |
| 24 | .999439 | .997758 | 1.066931 | .933069 |
| 32 | .999819 | .999276 | 1.038050 | .961950 |

H hides at W=8,q=2. The same box at q=4 gives 161/289 for H, resolving it. The edge is self-inverse under transfer reversal, with the same Fourier convention in numerator and denominator. The H extension is an extra control. Fixed physical q becomes less discriminating as pitch shrinks. No continuum force discrepancy is established.

**Proved algebra.** Lean checks the discrete gradient cancellation, the R circle p²+m²=2 after clearing denominators, and the strict loss from p²+m²−2pm=(p−m)². If finite-range polynomial factors of λ were required to preserve the transverse response over a whole interval, the sum of two polynomial squares would have to be constant. Its leading nonconstant degree rules that out. Z3 checks the affine case on two distinct nonzero waves and exhibits a single-wave ambiguity.

## Why the all-mode forecast failed

For arbitrary waves let b couple a temporal source to a transverse one. The collective cross block scales by u=(p+m)/2. Even with s=1 it changes if b≠0 and p≠m. This affects the reduced kernel after eliminating the temporal potential as well. [Mixed test](mixed.py) uses W=8, Euclidean frequency ν=1 and the transverse direction (k_y,−k_x,0)/|k|, where kᵢ=2 sin(aqᵢ/2)/a. In a mode pair of energies x,y and squared-energy differences Δᵢ along each component, the projected mixed coefficient per mode, up to the common orientation sign, is

    ν (y−x) [k_y Δ_x/k_x − k_x Δ_y/k_y] / [2xy |k| ((x+y)²+ν²)].

Use the derivative at zero transfer. This follows from the two canonical frequency signs, with crossed density (y−x)/(2√xy), crossed current Δᵢ/(2kᵢ√xy) and no temporal-spatial contact. [Arb results](mixed.log) divide the sum by volume. Axial and equal-component waves enclose zero within 10⁻²⁵. At (2,1,0) the per-tag magnitude is .000171713705 and the R/N multiplier is .949092 to six decimals. Swapping axes flips the sign. This is a new measurement involving auxiliary time.

**Certified limitation.** At nonzero b, matching the normalized mixed and transverse blocks exactly requires u=s=1, hence p=m=1. Matching s exactly and u to 1% permits pm=.9602 but excludes pm≤.96. Z3 checks both. This identifies only the measured momentum, under the same two scalar transverse factors. Extending it to other momenta requires an additional restriction on the spatial filters.

## Finite-box calculation and replay

Use a physical vector potential with A equal to a times that potential. Write g(k)=acosh²[3(2+cosh a)/(2+cos ak)−2]/a²−1 and x²=1+Σg(kᵢ). Let y be the energy after transfer along y. The complex-oscillator vacuum energy is Tr √K. The transverse insertion is g′(k_x) and the second insertion is g″(k_x). Spectral divided differences give the static magnetic Hessian M per species. The density pair insertion with both time orders gives the positive Euclidean temporal Hessian E. Denote volume averaging by brackets, with factor 1/(aL)³.

    M(q) = ⟨g″/(2x) − g′²/[2xy(x+y)]⟩
    E(q) = ⟨(x−y)²/[2xy(x+y)]⟩
    M(q)−M(0) = ⟨g′²(x−y)²(x²+3xy+y²)/[8x³y³(x+y)]⟩.

The last line follows by averaging the two endpoints and using the factor identity in Lean. It is nonnegative termwise. M(0) uses the exact finite torus. The tag current is J=g′(1)/(2√(1+g(1)+g(q/2))). The stripped baseline coefficient J²/(2M) omits the common plane-wave volume factor. It uses exactly two species. Equal additional replicas of each species rescale both amplitudes identically at this order.

Run bash replay.sh. [Arb proposal](mass.py) folds reflections in x,z and a shifted reflection in y. [Bounds](mass.log) list W,q followed by interval pairs for E,M,M(0),J,J²/(2M) in 10⁻¹¹ ticks. An initial calculation gave an indeterminate ball when a zero-containing difference was raised to a general power. Explicit interval multiplication fixed it. [Fourier predictions](response.py) report W,q,law then p,m,s,1/s,pm/s,p²/s,m²/s within one 10⁻¹² tick. [Verifier](verify.py) builds exact rational curl matrices on each fundamental wave period, applies inverse stencils to real waves and checks all 350 entries, rejecting shifts of two ticks in either direction. It recomputes the 50 bulk values via series derivatives, x-z interchange, unfolded y sums and the positive difference identity. Both use Arb with separate reductions. The mixed guard also checks the Ward substitution inside the same sum. No proof of interacting reflection positivity is claimed.

Time is provided by the Hamiltonian and external frequency. Length is supplied by pitch, axes and box. Neither comes from order counts here. A fundamental metric reproducing the records remains allowed.
