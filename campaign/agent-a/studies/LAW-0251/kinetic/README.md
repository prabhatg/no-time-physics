# A delayed conductor and the magnetic remnant

**Conditional result.** A plasma which conducts immediately can prevent efficient transfer even if both axial charges vanish. A delayed conductor can instead empty the fields. In a narrow coherent example a local gauge invariant selects the delay. The missing physics is an actual current that waits, then turns on and stays on, with efficient transfer into visible species.

[Plan](plan.md) · [Stresses](extension.md) · [Exploratory trigger](latch.md) · [Lean](Lock.lean) · [Arb and Z3](check.py) · [Log](check.log)

I received the parent scales, the proposed two-vector action and the [previous single-current test](../../LAW-0250/portal/README.md). I used no scored parent trajectories. Take M=2.435×10¹⁸ GeV, G=1500 GeV, H₀=G²/(√3 M), U=√2 G²/f, s=U/2. U is an upper limit on |φ̇|/f. Set D=106.75 π²(170 GeV)⁴/30 and R=1.2 D. These are density benchmarks. Use ℏ=c=1.

## Pair production without axial charge

Rotate the two fields to the charge basis (A,B), with each vector coupled to a different vectorlike Dirac species of physical charge q=.3. This corresponds to original rows q(1,±1)/√2. The pump now samples the cross terms. For a matched free instability with common physical rate and momentum s and opposite helicities, choose electric fields E_A=L cos(kz) e_x, E_B=−L sin(kz) e_y. Their curls exchange them with coefficient k. The growing-mode magnetic fields are B_A=−E_B, B_B=−E_A at k=s. Each local anomaly vanishes and the mixed pump has maximum magnitude L². This describes a local flat limit of a short growing stage. The scales s and U give an optimistic reference. Exact sustained saturation of U would leave no positive energy for fields in the closed hilltop model. The following budgets test necessary conditions and separately granted initial data, without asserting that the parent evolution prepares this state.

For either species use the invariant electric strength

    2ℰ²=√[(E²−B²)²+4(E·B)²]+E²−B².

At almost every point one species has ℰ²=L²|cos(2kz)| and the other has none. A fraction 2 acos(.7)/π of the volume therefore has one species with ℰ²≥.7 L². Compare an incoherent patch ensemble calibrated to the same energy and pump, with |E_A|=|E_B|=L/√2 and independently isotropic directions, again B_A=−E_B and B_B=−E_A. Then ℰ²=L²|cos θ|/2 for each species, with |cos θ| uniform on [0,1]. The mean anomaly still vanishes. The summed fraction with ℰ²≥.25 L² is one, counting both species. This rival is an instantaneous ensemble, with no demonstration that independent angles persist through a real Maxwell evolution. Identical mixed work need not imply identical pair yield.

## Massive threshold during the rise

Consider a first arrival at field energy R from below. During the last .1/s require the indicated volume fractions with L≥exp(−.1)√R. This permits fields staying closer to the target. For a total pump rate ≤U times field energy the work in that interval is at most .2R. Even allowing an initial field energy R, losses to matter cannot exceed this work if the final energy is R and there are no other inputs. This is a necessary budget, not an exact exponential solution with losses.

For a local constant Dirac field the pair source per volume and time is bounded below in that approximation by q²ℰ² exp(−πmψ²/(qℰ))/(4π³), using x coth x≥1 in the parallel-field frame. See [noncollinear Schwinger calculation](https://arxiv.org/abs/2408.16538) and [massive current](https://arxiv.org/abs/1910.01205). Compare the source evaluated at the lower ℰ, multiplied by 2mψ, volume fraction and .1/s, against .2R. The stress uses 10⁻³ effective source for half the interval. The retained pair rest energy must be paid for even if acceleration is delayed. Assume no recycled energy, incoming currents, new pump or double counting of virtual pairs. A delay in accepted production, nonlocal formation, magnetic trapping, occupied states or a thermal mass may violate this source model.

Upper ends of excluded mass intervals in GeV, rounded down to .01. The tested intervals begin at 100 GeV. The source times mass is decreasing there for these lower field strengths. Each bracket in the log is one MeV wide. The extra digits identify reproducible comparisons, with no corresponding physical precision.

| f/M | Standing | Standing stress | Incoherent | Incoherent stress |
|---|---:|---:|---:|---:|
| .01 | 537.13 | 426.97 | 409.12 | 322.24 |
| .005 | 528.09 | 415.37 | 402.02 | 313.02 |
| .0025 | 518.88 | 403.40 | 394.78 | 303.50 |

Larger masses pass this necessary test. It does not establish a hot plasma. Smaller masses require a separate test as the rest cost vanishes at zero mass.

## A bound independent of the current's exact profile after release

Grant a completed burst with field energy R and equal electric and magnetic shares at scale factor one. Switch off the pump. Use conformal time τ, comoving fields and spatial RMS norms across both species. Assume no external fields or return of work, homogeneous Ohmic damping with least eigenvalue σ_min in physical units, Fourier support k≤U and an expanding background. Faraday and energy conservation give

    ||B_f−B_i|| ≤ U ∫||E|| dτ,
    ∫a σ_min ||E||² dτ ≤ R,
    ||B_f||/√(2R) ≥ 1/√2 − U √(∫dt/(2 a² σ_min)).

This uses Cauchy and the reverse triangle inequality. A rank-one conductor gives no such floor. For duration ≤1/H₀ replace the integral by 1/(2H₀ σ_floor). A positive right side squared is a lower bound on the energy fraction still present. Even σ_floor=1 GeV limits the visible fraction to .500716 across the three f values. Increasing σ freezes the magnetic field more effectively. The initial equal partition matters, as a predominantly electric pulse could do much better.

Give every unit of dissipated comoving energy to visible radiation and let the remainder subsequently free-stream with no further heating. With [the earlier entropy convention](../../LAW-0250/portal/README.md), ΔN_eff≈2.858 r for hidden to visible ratio r. An illustrative .2 budget requires a hidden fraction ≤.065404. Immediate conduction gives ΔN_eff≥2.849 for σ_floor≥1 GeV under this single handoff. The necessary upper values of σ_floor are 7.86×10⁻⁸, 3.15×10⁻⁷ and 1.26×10⁻⁶ GeV in table order. The original tighter trial on normalized magnetic displacement failed at σ_floor=10⁻⁶ GeV. The strongest drive permits .95957 transfer in that relaxed inequality. MHD motion, a new active pump, hard cascades outside the band or later equilibration would require another analysis.

## A rival that beats the floor

Start from the same coherent state, but wait with σ=0. A free mode with potential amplitude and derivative related by A′=kA at release has magnetic amplitude fraction |cos(kτ)+sin(kτ)|/√2. At sτ=3π/4 all modes with .9≤k/s≤1.1 have magnetic amplitude fraction ≤sin(.075π). Supply a common scalar comoving damping aσ≥10⁴s for .001/s. Faraday bounds the subsequent change of normalized magnetic amplitude by .0011. The damped electric equation gives normalized final electric amplitude ≤exp(−10)+.00011 by integrating the forcing from the bounded magnetic field. Total hidden energy fraction is below .0551. At H≤H₀, a⁻¹≥1−H₀τ, so even after redshift the visible energy exceeds 1.049 D. ΔN_eff<.167 under the same ideal delivery assumptions. The prescribed delay is an extra timing and coherence resource.

**Local replacement of the timer, exploratory.** Latch conduction irreversibly when the scalar ∑(E_i²−B_i²) first reaches .89×2R in physical units. For the matched standing mode this vanishes during ideal growth. After shutoff it is −2R sin(2kτ)/a⁴, spatially constant. A five-percent half-width with homogeneous averaging gives the same threshold guarantee. At sτ=3π/4 the ratio to 2R is at least cos(.075π)(1−H₀τ)⁴>.899. At first trigger the comoving magnetic energy fraction is at most .055. The same pulse argument gives residual <.055494 and visible energy above D. A multi-mode spatial average cannot generally operate a local switch. The single standing wave supplies a genuinely local signal in this idealization.

The switch needs new constitutive physics. Generic Schwinger production can start earlier even when the *summed* scalar vanishes. The latch requires silence through growth, a mechanism to end the pump, charge creation, sufficient conductivity and a nearly perfect visible energy path. No thermal history or dark abundance follows. A field-invariant threshold marks an event, while duration, coherence length and energy calibration use supplied metric inputs. A fundamental metric can reproduce all these records.

**Replay.** Run `bash replay.sh` or `bash replay.sh --skip-lean`. Fourteen Lean results cover algebra including mixed fields, passive energy, threshold and rotation. Five Z3 exclusions and three witnesses check bounded implications and rivals. Arb arithmetic at 128 and 192 bits checks all displayed budgets. Continuum inequalities, initial field preparation, current closure and one-shot handoff assumptions are analytical.
