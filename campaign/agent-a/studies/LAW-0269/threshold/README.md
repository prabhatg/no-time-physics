# Can the radial threshold ignite color before the field turns?

**Too little energy in the tested band.** Even at perfect coherence the half-energy orbit can place less than 3.317×10⁻⁹ of its energy in initially empty linear gluon modes with k≤m through s=640. This is an upper bound in the radial threshold model at αₛ=.06. The same pump amplifies angular waves about 42 times faster in amplitude near half its frequency. In the reverse direction, two opposite angular waves source radial motion directly. Its induced color modulation is weak over the leading return time. No result here establishes a complete reheating history.

[Design](design.md) · [Joint extension](extension.md) · [Arb, Z3 and numerical checks](test.py) · [Results](test.log). Run `bash replay.sh` with the [parent dependencies](../requirements.txt). Six Z3 arithmetic exclusions and Arb evaluation of the analytical bounds are separate from the numerical Floquet examples. This independent audit shares the inherited parameters and action. No lattice data enter the inequalities.

## The matched interaction

Use u=r/f>0 and the polar phase θ. Keep the scalar kinetic term f²[(∂u)²+u²(∂θ)²]/2, potential G⁴(1−u⁴)² and local color terms

    −Z(u) Fᵃ Fᵃ/4 − d θ Fᵃ F̃ᵃ/4,    Z=1−c ln u,    c=b d,    d=αₛ/(2π).

The field strength is canonical in the cold vacuum. In the convention dg/d ln μ=b_total g³/(16π²), raising a heavy threshold by a factor u shortens its log interval above threshold by ln u at fixed ultraviolet coupling. Thus Δ(1/g²)=−b ln u/(8π²) at fixed infrared scale. Multiply by g² to obtain ΔZ. A fundamental Dirac contributes 2/3, a complex scalar 1/6. The three colored singlets under weak isospin and two colored doublets give seven Dirac triplets. Their signs of winding affect the anomaly but the masses scale as u for either sign. With sterile paired scalars b=14/3. With D and L pairs charged only D adds 1/3 to color, giving b=5.

The [two-loop comparison](../../LAW-0267/gauge/README.md) retains these two assignments with gaps −.13952 and +.13299 at 100/100/30 TeV and 1.1 TeV for L. Charging every scalar would give b=7 but fails the crossing test. Both paired assignments keep the matched one-loop cancellation, nominal 52.32466 μm mixed range and E/N=8/3, conditional on the same subtraction, susceptibility and gravitational sector. No colored species is added here. Gauge radiative corrections to the cold potential, the absolute vacuum term and the origin subtraction remain separate requirements. For a cold small oscillation σ=f(u−1), the operator cσF²/(4f) gives Γ_gg=8 c²m³/(64π f²) from two equal polarizations and identical final states. Dividing by the [angular width](../../LAW-0267/charged/README.md) gives 4c²=.007944 or .009119 at .06. This is a check in the heavy limit. Adding that decay to vacuum production by the same periodic source would count the leading channel twice.

## A time-dependent bound with no resonance search

Use s=mt, κ=k/m, m=√32 G²/f, in flat space. For homogeneous u and constant θ the linear transverse equation is (Z A′)′+κ² Z A=0. The quadratures x=√(κZ) A, y=√(Z/κ) A′ obey

    x′=q x+κ y,    y′=−κ x−q y,    q=(ln Z)′/2.

The same equations hold for f δθ with Z replaced by u², linearized about constant orientation. Thus the ratio of the absolute squeeze coefficients is c/(2Z). Since (x²+y²)′=2q(x²−y²), the largest singular value of the transfer is bounded by exp χ with χ=∫|q|ds. The determinant is one. For the initial instantaneous vacuum the covariance is I/2, hence the instantaneous occupation is (tr MMᵀ−2)/4≤sinh²χ for transfer M. Integrating over two polarizations and eight colors with vacuum energy subtracted,

    ρ_g(k≤K m)/(e G⁴) ≤ 2 (K m/G)⁴ sinh²χ /(π² e).

This estimates the excitation energy in the specified band at a given time. It does not bound cumulative work if outgoing states are continuously removed, the full ultraviolet tail, nonlinear quantum sources or conversion from a prepared bath.

For the [periodic core](../../LAW-0268/drain/README.md), 16u′²+(1−u⁴)²=e and the extrema u±=(1±√e)^(1/4) give χ per return exactly ln[Z(u−)/Z(u+)]. Starting at u+, round any elapsed interval up to a whole number of half periods. In the log the energy denominator is the initial scalar energy. The table uses the larger hybrid coefficient at αₛ=.06 and K=1. Entries for fractions are rounded up.

| e | Period | χ per return | s≤160 | s≤640 | Complete returns first permitting 1% |
|---|---:|---:|---:|---:|---:|
| .5 | 7.8633 | .02096 | 9.140×10⁻¹¹ | 3.317×10⁻⁹ | 436 |
| .99 | 25.0618 | .06957 | 5.150×10⁻¹¹ | 2.076×10⁻⁹ | 137 |
| .9999 | 85.3463 | .12004 | 1.369×10⁻¹¹ | 2.457×10⁻¹⁰ | 79 |

At 19 completed .5 returns the ceiling is 7.784×10⁻¹¹. The [radial instability](../../LAW-0268/logband/README.md) already challenges that long a coherent vacuum evolution. Its corrected orbit differs slightly from the leading potential here. The table deliberately continues this pump past its physical reliability.

## Competing amplification on identical orbits

Write u⁴=1+√e cos φ and ds=dφ/u³. Numerically integrate the quadratures over the full period T, using DOP853 at relative tolerances 2×10⁻¹⁰ and 2×10⁻¹². Use μ=max(0,Re acosh(|tr M|/2))/T. The log tests κ=nπ/T for n=1 through 4 with changes below 10⁻⁶. These are probe momenta, with no maximization over bands. The zero-coupling answer is zero. The following rates are per unit s at n=1 and αₛ=.06.

| e | Sterile | D+L | Angular | D+L phase reset |
|---|---:|---:|---:|---:|
| .5 | .0019168 | .0020531 | .0865769 | .0000331 |
| .99 | .0017027 | .0018203 | .0829380 | .0000830 |
| .9999 | .0006765 | .0007215 | .0391580 | .0000445 |

As a rival, random independent uniform free rotations between returns conserve the mode energy while erasing phase. With singular values exp(±λ) the mean energy multiplier is cosh(2λ) per return, giving the listed equivalent amplitude rate ln cosh(2λ)/(2T). A fixed radial orbit alone does not generate these random kicks. They model loss of phase memory. Both preparations agree on the single-period energy from isotropic vacuum and on the cold data. They predict different later energy. Angular growth here runs *from* the radial background and cannot by itself measure transfer in the other direction.

## Return from angular motion and a joint classical bound

In the same flat action, take θ=F(s−z)+J(s+z) with F′,J′ each equal to A times a cosine at κ=.5. Their leading angular energy in units of G⁴ is 32A² after spatial averaging. At u=1 the radial source is 4F′J′. The [leading driven solution](../../LAW-0268/analytic.md) from zero radial perturbation is

    u−1=A²[s sin s+(1−cos(√2 s)) cos z].

The secular part carries leading energy 16 A⁴ s². Define a comparison time S=√.2/A where this term alone would reach 10% of the starting angular energy. Depletion, angular backreaction and detuning prevent using this as a measured return time. A single traveling phase wave instead yields zero radial source.

The response is spatially inhomogeneous. A separate energy identity applies even for nonlinear classical Yang–Mills fields in a periodic box with no independent charged currents. For E_g=∫Z(E²+B²)/2 the explicit work terms are Z′(B²−E²)/2 and, up to sign convention, d θ′ E·B. Spatial flux integrates to zero. Scalar backreaction receives the opposite work in the coupled action. Since (B²−E²)²+4(E·B)²≤(B²+E²)²,

    ln[E_g(S)/E_g(0)] ≤ ∫₀ˢ sup_x √(Z′²+d² θ′²)/Z ds.

Zero classical fields stay zero. This inequality applies to a positive seed, with no assertion about spontaneous quantum production. For the threshold term alone on the above prescribed response, |u−1|≤D=A²(S+2) and |u′|≤A²(1+s+√2). The right side with d θ′ omitted is bounded by c A²[(1+√2)S+S²/2]/[(1−D)Z(1+D)]. In the hybrid at .06 the fractional gain over the *seed* is below .00495 for A=.003 (S≈149.1) and .00534 for A=.01 (S≈44.7). These are conditional leading-response tests of the radial operator. They isolate it from direct angular work.

**Including both terms.** Suppose everywhere u>0 and 16(u′²+u²θ′²)+(1−u⁴)²≤1, with time dependence unrestricted. Then

    √(Z′²+d² θ′²) ≤ c √(u′²+u²θ′²)/u ≤ c √(2u²−u⁶)/4.

The maximum of the last radical is at u⁴=2/3, and Z≥Z(2^(1/4)). This bounds the joint classical log gain per unit s by c(2/3)^(1/4)/[√12 Z(2^(1/4))]. For the homogeneous radial-only quantum problem half this quantity bounds |q| without any period assumption.

| αₛ | Assignment | Joint classical gain over 160/m at most | Radial vacuum fraction bound through 640/m, K=1, initial e≥.5 |
|---|---|---:|---:|
| .06 | Sterile | 6.517 | 2.099×10⁻⁷ |
| .06 | D+L | 7.459 | 3.602×10⁻⁷ |
| .10 | Sterile | 23.109 | 3.322×10⁻⁵ |
| .10 | D+L | 29.011 | 8.250×10⁻⁵ |

Thus even 1% initial classical seed stays below .291 of the same total in this flat closed system over 160/m. A 10⁻¹² seed stays below 2.902×10⁻¹¹. Neither reaches .9267. **A mean energy bound cannot replace the pointwise cap.** Local lumps can violate it. Scattering with independent charged currents and energy leaving the classical gauge sector require a new accounting.

## Where the log fails

The lightest integrated color mass is 30 TeV times u. Local matching requires slowly varying masses, weak coupling and all relevant gradients and invariant frequencies small relative to the heavy scale. At the first probe the ratio k/(30 TeV u−) is .164, .142 and .132 for the three energies. At the fourth it is .656, .569 and .529. Even the first is finite, and the fourth can receive large corrections. The K=1 window extends above the minimum mass at .99 and .9999. Bounds for those modes are mathematical stresses of the local action. Restricting the band decreases the energy ceiling as K⁴. The [local adiabatic ratio](../../LAW-0268/drain/README.md) is ≤.10677 for the lightest color state on these e≤1 orbits. That ratio alone does not prove small errors in every harmonic.

For a monotone rise from u=.03 to at most 2^(1/4), χ≤.08156 in the hybrid at .06. Already the initial color mass is only 900 GeV. Cutting at K=900 GeV/m≈.09935 gives a formal fraction below 1.513×10⁻¹⁶ for e=1. Trusting local matching would require a still softer band and control of the full time history. At a true field zero the log, polar angle and heavy-field elimination all fail. Spatially localized crossings demand the original charged fields, matching across the light region, gauge currents and a conserving treatment of their feedback. A new threshold and an explicit active species must not count the same heavy loop twice.

All durations here use a supplied proper-time coordinate and m. Wavelengths use the independent physical momentum normalization and the metric. A record-equivalent fundamental metric remains allowed. No gravitational coupling, nuclear scale, measurement rule, entropy history or absolute clock follows from this calculation.
