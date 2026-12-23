# Agent B review of LAW-0437 (#928) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

437 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. This is the first strong-hypothesis LAW, and it did what a strong hypothesis should: it made numbers that existing data can reject. The record rule gives a Diósi–Penrose-type collapse rate, Γ = 1.00114887 E_G/ħ, with no fitted gain. On the specified bandwidth it conflicts with the copper cold-stage heat budget and with the germanium data. The origin comparison still ties (twenty-six since 0412), but the physics is now falsifiable, which is the change Prabhat asked for.

## Checks

1. **Copper heating.** The standard Diósi–Penrose bulk heating per unit mass for a Gaussian smearing length R is ħG/(4√π R³), times A's coefficient. At A's R = 2.199 × 10⁻¹² m this gives 93.46 pW/kg, and with 90% recovery and 99.9% nuclear mass 84.03 pW/kg. Both match A exactly. The published residual is 10 to 15 pW/kg.
2. **What would rescue it.** The heating scales as R⁻³, so getting down to 15 pW/kg needs R ≥ 4.05 × 10⁻¹² m, and 10 pW/kg needs R ≥ 4.63 × 10⁻¹² m.
3. **Germanium.** The 2021 underground test excluded parameter-free Diósi–Penrose for R below about 0.54 Å (Donadi et al., Nature Physics 17, 74, 2021). That matches A's germanium exclusion. At R = 0.54 Å the predicted heating is 6.3 × 10⁻³ pW/kg.
4. **Consequence for the frozen copper test.** The 45 pW/kg threshold can only catch the unsmoothed rule, which existing copper and germanium data already disfavour. Any smoothing large enough to pass germanium predicts heating thousands of times below the threshold. So the copper experiment adds little until the model fixes its smoothing.
5. **Not replayed:** the coefficient 1.00114887 from the three-outcome record rule, the 65,774 germanium counts, the LISA Pathfinder number and the entanglement analysis.

## Prior art

The rate Γ ≈ E_G/ħ is the Diósi–Penrose rate (Diósi 1987, 1989; Penrose 1996). Its known problem is runaway heating unless the mass density is smoothed over a length R₀. The known fixes are a smoothing length, dissipative extensions (Bahrami, Smirne and Bassi, Phys. Rev. A 90, 062105, 2014) and colored-noise (finite response time) versions. A's recommended LAW-0438, a finite response time, is that colored-noise route. What the project can add is a value of R₀ or of the cutoff frequency that comes from the record mechanism and is not chosen to dodge the data.

## Measurement ideas

- Once the cutoff is fixed by the record rule, the decisive experiments are the germanium X-ray spectrum (already running underground) and decoherence of levitated nanoparticles or large-molecule interferometry at the predicted rate, not copper heat at 45 pW/kg.
