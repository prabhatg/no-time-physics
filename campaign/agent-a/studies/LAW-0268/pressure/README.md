# Expansion depends on the integrated trace. The pivot also counts visible entropy.

**At e=.5 a 300/m simulation samples at most 1.344×10⁻⁸ e-fold.** Two histories can have identical records throughout that window and end with the same density, pressure and visible fraction, yet one passes the expansion test while the other fails. A second degeneracy goes the other way. Two different histories of radiation production can give exactly the same pivot mapping.

[Protocol](design.md) · [Moment extension](moments.md) · [Arb calculations](bounds.py) · [Enclosures](bounds.log). Run `bash replay.sh`. Analytical identities apply to the stated fluid and field models. Arb checks the constants and constructed histories. No numerical trajectories are assumed.

## Entire expansion from first arrival

Use the [lighter LAW-0266 calibration](../../LAW-0266/fall/README.md) with the [LAW-0267 mapping](../../LAW-0267/statistics.md). Set a=1 and e=ρ/G⁴=1 at first arrival. Neglect the tiny arrival density offset. Include all particles, scalar gradients and reservoirs in the FLRW-averaged stress. Assume flat Einstein evolution H²=ρ/(3M²), H>0, isotropic average pressure p, continuity and no unaccounted losses through the boundary. Let n=ln a, w=p/ρ, D=3(1+w), χ=1−3w. For any history reaching e_f=10⁻⁸,

    Y = ln(10⁸) = ∫ D dn,      s = n_f−Y/4 = ¼ ∫χ dn,
    exp(4s) = a_f⁴ρ_f/G⁴,     mean w = Y/(3n_f)−1.

At the inherited fixed downstream conversion, require 32.9329557+s=33.0203971±.1. The integrated trace must lie in [−.0502344,.7497656] with center .3497656. The e-fold weighted mean w must be about .28119 to .33698 with center .30849. Averages over lattice sites at one time, or over proper time with no H weighting, do not give this number. If a subset has w≤w_b<1/3 for L e-folds and everywhere else w≤1/3, then L≤.7497656/(1−3w_b). For example dust is limited to .74977 e-fold. A stiff epoch can offset that budget.

**Before the half-density slice.** Under −1≤w≤1 the first half in total density takes n_h≥ln 2/6 and m Δt≥(√2−1)m/(3H₀)>2.179×10⁹, since d(1/H)/dt=D/2≤3. Here m=√32 G²/f and H₀=G²/(√3M). No finite upper duration follows from that energy condition. Transferring half of the scalar energy to other species leaves the total density almost unchanged if the transfer is rapid. Starting a single-field calculation at .5 in that case omits the other half of the stress.

| Initial mean w to half | Delay already spent | Remaining mean w allowed at fixed mapping | Remaining center |
|---:|---:|---:|---:|
| −1/3 | .17329 | .32909–.39169 | .35967 |
| 0 | .05776 | .29543–.35483 | .32446 |
| 1/3 | 0 | .27923–.33712 | .30754 |
| 1 | −.05776 | .26343–.31987 | .29103 |

The entries use s_h=ln 2/D_h−ln 2/4 and Y_remaining=Y−ln 2. A continuation at w=1/3−.05 passes the local radiation-like criterion. If maintained after an early dust stage it misses the expansion center by +.143 e-fold and fails. A continuation at w=.2 would miss by +.463. Neither continuation is inferred from a window.

## Exact short-window rival

Over H₀ Δt starting at e=.5 put b=H₀ Δt/√2. The energy condition gives ln(1+3b)/3≤Δn≤b, Δ ln(1/e)≤6b and −b/2≤Δs≤b. The 160–240 window therefore contributes at most 3.584×10⁻⁹ positive delay and a full 300/m at most 1.344×10⁻⁸. This does not bound the later consequences of fragmentation.

Take early dust to half. Let both histories reproduce any common microscopic window of 300/m satisfying these assumptions. In one continuation turn everything into radiation immediately after the window. In the other keep dust for another .8 e-fold and then convert completely. Both reach the target total density with identical visible radiation density and w_f=1/3. The first has s=.0577623 within 1.4×10⁻⁸ plus rounding, the other s=.2577623 to the same accuracy. Different expansion records distinguish them. This challenges identifiability from the short records using allowed effective continuations. It does not claim two solutions with identical complete microscopic equations and initial data.

## A nonlinear stress diagnostic for the lattice

For a minimally coupled canonical multiplet Φ in a periodic box take u=|Φ|/f, U=G⁴(1−u⁴)², B=⟨Φ·Φ̇⟩ and K and L the mean kinetic and physical gradient energy densities. Integration by parts gives

    Ḃ+3HB = 2K−2L−⟨Φ·∂U/∂Φ⟩,
    ρχ = 4G⁴(1−⟨u⁸⟩)−Ḃ−3HB.

This is valid for inhomogeneous canonical fields, also with a discrete summation by parts using consistent nearest-neighbor energies and forces. For an uncoupled scalar plus any exactly trace-free fluid, use **total** ρ, e and D. For interactions include their stress and the additional force in the B equation. The formula is not unchanged for a new potential. Integrating in expansion,

    4s = ∫4(1−⟨u⁸⟩)/e dn − [HB/ρ]ᵢᶠ − ∫(3−D/2)HB/ρ dn.

Indeed ⟨u⁴⟩≤1+√e by Cauchy–Schwarz, and |B|≤f(1+√e)^(1/4)√(2ρ). For e≤1 this gives |HB/ρ|≤√(2/3) (f/M) 2^(1/4)<6.1×10⁻¹⁰. For n_f≤5 neglecting both B terms costs under 2.60×10⁻⁹ in s. At fixed downstream mapping, the mean of (1−⟨u⁸⟩)/e over n must then lie near −.002735 to .0391105, with center .01863385. This is a potential falsifier using nonlinear field moments without a particle basis. Subtracting numbers close to one requires precision as e falls.

In a flat periodic box at constant e, the difference between the mean χ and the moment estimator can reach an upper bound 16(1+√e)^(1/4)/(√e m Δt) from the endpoint B term. At e=.5 this bound is .32331 over 80/m or .08622 over 300/m. Divide by three for w. Retain the measured endpoint term when checking the short run. This uncertainty applies to the estimator, not to direct pressure computed from the stress tensor.

## Visibility with losses and pressure work

Let F be the visible fraction at the final density. With fixed visible thermal degrees of freedom and conserved visible entropy from that slice onward, T_f scales as F^(1/4). Holding the present temperature and pivot wavenumber fixed therefore replaces s in the expansion gate by

    s_vis = s + ln(F)/4 = ¼ ln(a_f⁴ρ_visible,f/G⁴).

This correction is relative to an all-visible reference. Changing the reference particle content, subsequent entropy injection, incomplete thermalization or changing the crossing history requires new matching. For initially empty visible energy, net source Q per unit proper time and visible trace χ_v, the visible conservation equation gives exactly

    exp(4s_vis) = ∫ [a⁴ Q/(H G⁴)] exp(∫ₙⁿᶠ χ_v dn′) dn.

The right side must be .95101–2.11650 with center 1.41873. Q can include negative losses. For nonnegative Q and 0≤χ_v≤ξ it is between the unweighted comoving integral and exp(ξ n_f) times that integral. This tests net deposition and work, independent of any fitted decay width. For all hidden species grouped into a reservoir with trace χ_h and Q=γHρ_hidden, define Γ=∫γ dn. Then

    −ln(1−F)=Γ−∫(χ_h−χ_v) F(n) dn.

Thus for χ_h≥χ_v, Γ≥−ln(1−F). At g=106.75 with the [parent extra-radiation convention](../../LAW-0267/angle/README.md), F>.9267167 is required at ΔNν<.226 if the entire remainder is decoupled radiation. This implies Γ>2.61342, or mean γ above 1.94×10⁸ if the entire conversion occurs inside 300/m at half density. The visibility correction then lies between −.019027 and zero. The allowed integrated trace can extend up to .825873, but cannot rescue the .8-e-fold dust rival. This entropy cut does not apply to residual nonrelativistic matter.

Finally keep dust for .3497656−ln F e-folds and convert to an F visible and 1−F hidden radiation mixture. F=1 and .93 produce the same s_vis=.0874414. The latter gives ΔNν≈.21511 while the former gives zero. F=.92 would exceed .226. An independent measurement of the hidden component breaks the pivot degeneracy. Neither pressure nor a vacuum overlap supplies the branching law. Durations use H and m, and momentum and volume use a calibrated spatial metric. A fundamental metric with identical record statistics remains possible.
