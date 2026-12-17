# Can a delayed trace reconcile the force and the acoustic peak?

**Conditional answer.** No common passive relaxation after bubble arrival rescues [LAW-0246 portal A](../../LAW-0246/singlet/README.md) in the short-transition calculation. Even an incoming scalar at half the target amplitude leaves at most **25.015%** of the required cold density for a range ≤57 μm. An independent fast source changes the answer. Reassigning **4.789%** of the vacuum reservoir can preserve the 0.642 mHz acoustic peak and supply all the cold density at 36.33 μm. That share is fitted. No particle model selecting it has been identified.

## What the force comparison assumes

Keep [Caprini et al., Table 3 A](https://arxiv.org/pdf/1512.06239#page=30), T⋆=70.6 GeV, α=.09, B=β/H⋆=47.35, g=106.75. Keep the [previous decimal inputs](point.json), unscreened relativistic attractive scalar strength 1/3, ρcold/s=0.437464296 eV and [Lee table interpretation](../../LAW-0244/limits/README.md). Use 57 μm as the permissive edge of the short-range window, 54 μm as the alternative edge. Neither is a new confidence bound. Assume negligible stable heavy-singlet abundance and ignore inhomogeneous scalar modes. No smooth electroweak pulse is added. Do not transfer these results to the SM crossover.

**Analytical.** Let ρ⋆ be the radiation density, E=αρ⋆, H⋆²=(1+α)ρ⋆/(3M²), s₊=4ρ⋆(1+α)^(3/4)/(3T⋆) and D the cold target per entropy. An instantaneous drop in the trace 4E has amplitude C=4E/[m√(12M² s₊ D)] in units for which the squared amplitude equals the cold fraction. Here s₊ D denotes the product of post-release entropy density and D. Equivalently C=424.64130921 meV/m. With x=βt and p(x)=exp(−exp x) the normalized conversion rate is −p′. Its Fourier modulus at r=m/β is √[πr/sinh(πr)] by the Γ reflection identity. Write A=C√[πr/sinh(πr)].

Each arrival can distribute its contribution over any independent, time-translation invariant probability law μ of nonnegative delays. The transformed amplitude is multiplied by ∫exp(i m τ)dμ(τ). Its modulus is at most one. A point delay saturates this inequality, and equal weights separated by π/m cancel. This statement also allows attenuation. It excludes signed overshoots, synchronized re-release, incoming modes above the stated budget, spatial gradients and expansion-dependent weights. With an incoming phasor of norm ≤I, the largest possible density ratio is (I+A)². A decreases with m because A² is proportional to 1/[m sinh(πm/β)]. Thus the permissive boundary controls the whole short-range band.

**Certified (Arb)** for the local model. [budget.log](budget.log) reports 192-bit evaluations with >100 bits of internal relative accuracy. Required frequencies assume unit wall speed, the same T⋆ and g, no attenuation and optimally aligned input, using f=19 μHz B(T⋆/100 GeV)(g/100)^(1/6). The B solutions have strict interval signs at ±0.00001 around numerical roots. These are lower bounds for exact unit yield. No likelihood is assigned.

| Range μm | A at 0.6421 mHz | Minimum I there | Minimum sound frequency with I=0 / 0.5 (mHz) |
|---|---:|---:|---:|
| 57 | 0.00014676 | 0.99985324 | 1.568 / 1.404 |
| 54 | 0.00005969 | 0.99994031 | 1.670 / 1.494 |
| 36.3296 | 1.541×10⁻⁸ | 0.999999985 | 2.662 / 2.363 |

A coherent incoming mode is a genuine rival. At 36.33 μm it must already carry almost the entire target if the primary is the only release. No prior on its phase is required for these inequalities.

## A stronger, explicitly costed rival

**Analytical and certified (Arb).** Replace fraction e of the slow release by a second independent conversion. Both contributions use the same reservoir, with V/E=(1−e)p(x)+e p(10(x−d)). The total released energy stays E. This additional channel requires an independent rate and onset. A common relaxation of the first arrival cannot generate it. At fixed m, let F be the amplitude if the fast channel alone spent the entire reservoir. Then

    1 − I − A ≤ e (F − A)

is necessary for exact unit yield when F≥A. Even an arbitrarily fast positive release has F≤C, requiring e≥1.279% at 36.33 μm and I=0. For the prescribed tenfold rate F=20.88146948. Set e=1/F at 5.43157422 meV without fitting phase or changing the pole. For **every** relative phase the density lies between [1−(1−e)A]² and [1+(1−e)A]², within 3×10⁻⁸ of unity. The exact worst-case one-percent window is approximately e=0.0476493–0.0481282. This exposes the required precision on a new free share.

**Numerical expanding check.** [challenge.py](challenge.py) evolves the same normalized scalar as LAW-0246, with radiation obeying Ṙ+4HR=−V̇ and 3M²H²=R+V. The trace is 4V. Scalar backreaction is neglected. Start at equilibrium on the unreleased history. At d=0 the unchanged fitted share gives **1.005638** of the cold target, passing the frozen 1% test. Tightening tolerance from 10⁻¹⁰ to 2×10⁻¹² and extending the integration domain from [−17,5] to [−19,7] gives 1.005640. Exploratory d=−1 and +1 give **0.9432 and 1.0695**. A delay comparable to a nucleation timescale changes cosmological dilution. The phase bound alone gives no timing robustness in an expanding universe. The passive bound is certified only for the short-duration formula.

## What would distinguish them?

**Numerical, synthetic.** Use the [same terminal sound template and lifetime prescription](../../LAW-0246/singlet/README.md) with independent acoustic spectra. For each share q let z=qα and K=z²/[(.73+.083√z+z)(1+α)]. The denominator charges both sources against the total energy. Ignore hydrodynamic interference and assume a common redshift. The primary peak height h²Ω falls from 1.569×10⁻¹² to 1.336×10⁻¹², leaving the combined peak within 10⁻⁵ relative of 0.6421 mHz. At 6.421 mHz the second source contributes 1.45×10⁻¹⁸, just 0.000586 times the primary tail.

Exploratory [Robson et al.](https://arxiv.org/pdf/1803.01944) four-year noise comparison, reusing the two-channel design and confusion calculation from LAW-0246. The 0.1–100 mHz weighted norms are 11.62 and 9.89. The norm of the **difference** is only 1.73, a factor 5.78 below a reference threshold of ten even before marginalizing wall dynamics. Doubling frequency bins changes all scores by <0.1%. No observed LISA spectrum or detection likelihood enters. Precise frequency alone leaves the two histories degenerate. An independent bound on the coherent fast release or a calibrated absolute sound efficiency is needed.

## CP, washout and formal scope

**Conditional.** The real portal adds no CP phase. For a test with an initially deposited asymmetry before the heat release, normalize it to the desired late baryon yield. With no further generation, the surviving ratio is seed × exp(−W)/(1+α)^(3/4), with W the integrated nonnegative washout rate. Zero source and zero seed leave zero. A twice-target seed requires W≤0.628514 just to avoid undershooting, including entropy growth by 1.06677. This follows from [budget.py](budget.py). Neither a seed nor W is calculated for these walls. A [complex top operator](https://arxiv.org/abs/1210.4196) needs an independently tested CP coefficient, transport and diffusion, symmetric-phase sphalerons and broken-phase survival. The [SM lattice fit](https://arxiv.org/abs/1404.3565) at 130–159 GeV cannot be extrapolated to this supercooled portal. There is no common baryon and cold-density prediction. Proper time, β, wall speed, expansion, ℏ and force lengths are inputs. Neither duration nor length follows from order counts and a fundamental metric remains allowed.

**Proved (Lean)** in [Delay.lean](Delay.lean). A probability average of rotations cannot amplify, the necessary share follows from the triangle inequality, and the amplitude shift is bounded for every relative phase. **Certified (Z3)** in [bounds.log](bounds.log). Polynomial tests with outward amplitude allowances reject the half-seed rescue, a share ≤.04788 for the tenfold channel at zero incoming, and baryogenesis from zero seed by attenuation alone. Explicit real witnesses check cancellation and a pre-existing unit mode. These checks assume the Fourier inputs. The expansion and acoustic calculations are numerical self-checks, sharing the earlier bag model and detector formula. Independent microscopic validation of the second pulse remains open.

Run `bash portal/replay.sh` from LAW-0247, optionally with `--skip-lean`. The runner checks the [frozen plan](plan.md) and inputs, compares certified and solver logs exactly and uses the parent numerical tolerance for the expanding and acoustic calculations.
