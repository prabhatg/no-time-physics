# Theory after B190

The transition operator raises or lowers an internal two-level state and simultaneously displaces a material oscillator by iη. This is an effective bound-transition model with a supplied internal gap. The oscillator is calculated explicitly. Primary precedents for the mechanism include [Mössbauer’s nuclear resonance experiment](https://doi.org/10.1007/BF01344210) and [resolved recoil sidebands in a trapped ion](https://doi.org/10.1103/PhysRevA.36.428). The fixture uses no isotope-specific measured line strength or lifetime.

T500 case 5 read 0.391460 at a material Ramsey port. Keeping the calibrated recoil visibility while discarding its signed phase gave 0.519578. In G563 case 4, the frequency-resolved absorber accepted 0.344925 of the recoils. Concentrating the entire spectrum at its correct mean shift predicted 0.903800. T501 then introduced a second recoiling site with a different trap spacing. Its frequency selection and local phonon-dependent clock acted on the same accepted transition. In case 6 the clock recorded 548 positives among 917 accepted pairs, or 0.597601. There were 2,994 spectral vetoes, 110 missed returns and 75 exhausted records among 4,096 attempts. Using the exact transmission but the unconditioned absorber phonon distribution predicted 0.708230.

G564 separately resolved the first red and blue sidebands. In case 2, the red tag recorded 306/3,911 and the blue 1,232/3,911, a signed difference of −0.236768. Their ratio tests thermal detailed balance in the supplied harmonic material. T502 instead couples to a coherent finite timer and asks for joint return of the timer and oscillator ground state. Reading the intermediate phonon label gave 0.387081, while the coherent recovery read 0.691128 in case 2. Neither the signed sideband detector nor the timer return is a re-expression of the static absorption spectrum.

| Study | Candidate misses | Rival misses | Largest candidate absolute residual | Largest rival residual, signed |
|---|---:|---:|---:|---:|
| [T500](../experiments/T500/result.md) | 0/8 | 4/8 | 0.000124301 | +0.128118 |
| [G563](../experiments/G563/result.md) | 0/8 | 7/8 | 0.000106236 | +0.558876 |
| [T501](../experiments/T501/result.md) | 0/8 | 7/8 | 0.000335425 | +0.110629 |
| [G564](../experiments/G564/result.md) | 0/8 | 7/8 | 0.000161024 | +0.236768 |
| [T502](../experiments/T502/result.md) | 0/8 | 7/8 | 0.000121147 | -0.304046 |

Across these five studies, 196,608 synthetic shots were issued, 187,728 returned, 5,280 missed return, and 3,600 exhausted their detector records. Physical selections vetoed 18,170 of the returned records. Residuals are forecast minus observed, in probability units. The scoring code rounds the independently calculated probability masses to deterministic equal-weight detector counts. The registered absolute-error tolerance is 0.01. Calibration, source settings and efficiencies are shared within studies. No empirical sampling covariance is inferred.

## Theory update and next comparison

A branch that conserves the mean recoil energy is still missing information needed by the material clock. The candidate carries the signed recoil phase, discrete sideband weights, preparation temperature, and the actual emitter–absorber selection within a single interaction. The displacement algebra, phase and frequency standards, detector modes, and ideal harmonic confinement are inputs. The oscillator gap fixes the angular-frequency unit, and the calculation sets ℏ = 1. The two-site transfer also requires a separately calibrated absorber trap, linewidth and phase per phonon. The finite coherent timer is an engineered state projection. No absolute nuclear rate, autonomous clock period or surveyed length is extracted here. A line-count, conditional clock or two-device recovery residual above 0.01 after independently checking the detector and material inputs would overturn the corresponding transfer. The next local test is to generate this timing mode from a finite emitter, independently characterize both absorber response and source phase noise, and use the same tagged energy exchange to predict a clock and a separately marked displacement.

[Trace the results to protocols, scores and original archives](B190.md) · [Previous theory checkpoint](theory-after-B189.md)
