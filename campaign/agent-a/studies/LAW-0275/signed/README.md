# U+S · How often does a signed vacuum accelerate?

[Pre-simulation protocol](plan.md) · [Pilot](score.log) · [Confirmation plan](rare.md) · [Confirmation](confirm.log) · [Records](records.csv) · [Simulator](ensemble.cpp) · [Scoring](score.py) · [Confirmation code](confirm.py)

## The dynamical choice

Start from [Henneaux and Teitelboim](https://doi.org/10.1016/0370-2693(89)91251-3) unimodular gravity. In natural units use the reduced Planck mass M and density λ=M²Λ. The action term λ(∂μτ^μ−√−g) makes λ the momentum of T=∫τ⁰d³x. With zero boundary flux ΔT is the intervening physical four-volume. Classical variation gives ∂μλ=0. Quantization of this one canonical pair would give ΔT Δλ≥1/2. A Poisson count with mean M⁴V has volume estimator N/M⁴ and standard deviation √V/M². Identifying that estimation uncertainty with ΔT gives a conditional lower bound Δλ≥M²/(2√V). Saturation or a fixed uncertainty product gives the inverse-root scaling. [Lean](../Exchange.lean) checks the algebra.

**Three extra assumptions matter.** The charge of a whole slice and the four-volume of an observer's causal past have different boundaries. A Poisson estimation error need not be a quantum state variance. An uncertainty bound does not generate stochastic time evolution. In particular β<1/2 would violate that bound if those two variances were literally the conjugate state uncertainties. The simulation tests a classical effective fluctuation amplitude, including the full order-one range, without making this identification compulsory.

Following the signed-volume proposal of [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274), assign independent action signs ±β to the events of a causal past. For nested pasts define S(V) with independent Gaussian increments of variance ΔV, the large-count limit after dividing the sign sum by M². Set

    λ(V)=β M² S(V)/V,  E[S(V)]=0,  Var S(V)=V.
    dλ = β M² dS/V − λ dV/V.

At fixed V the sign is unbiased. Evaluating on a random geometry and selecting survivors changes that distribution. On prescribed overlapping pasts Cov(λ₁,λ₂)=β² M⁴ V₁₂/(V₁V₂). The initial sign, count-region prescription, white increments, starting slice and exchange partner are physical assumptions. No amplitude was fitted to a selected seed. See also [Zwane et al.](https://doi.org/10.1088/1361-6382/aadc36) and [Das et al.](https://arxiv.org/abs/2307.13743) for observational tests of related stochastic models. This study does not attempt to reproduce their specific ensembles.

## How to conserve energy

Let Nₐ=ln a, F=H². With conserved ordinary density ρ and pressure p, set 3M²F=ρ+λ. A pure variable vacuum stress −λgμν has divergence −∂νλ. If ordinary matter is conserved, a receiver must have divergence +∂νλ. **Strict unimodular gravity alone forbids this variation.** Keep its integration constant at zero and put the stochastic term on the matter side. In a homogeneous model choose a receiver with zero density and pressure impulse pₓ dNₐ=−dλ/3. Then

    dρ = −3(ρ+p)dNₐ
    M² dF = −(ρ+p)dNₐ + dλ/3 = −(ρ+p+pₓ)dNₐ.

This is the flat trace-free evolution in differential form, using the first constraint and finite increments. No ordinary derivative of Brownian noise or square of a noise impulse is taken. The identity is pathwise in F, so differentiating H by a naive stochastic chain rule is unnecessary. This is a distributional pressure prescription. It may violate energy conditions. It supplies no covariant stable microscopic carrier. Inhomogeneous gradients demand momentum transfer. The [spatial audit](../physical/README.md) shows why simply declaring a comoving perfect fluid fails. A finite-speed receiver with the same mean can even reverse gravitational focusing.

An alternative transfers −dλ into cold matter, dρ_c+3ρ_c dNₐ=−dλ. A positive jump larger than the available density exhausts the reservoir. The prescribed Gaussian increments have unbounded support. Enforcing positivity requires selection or new feedback. These two closures differ physically. Only the first is simulated. Neither equation follows uniquely from the unimodular action.

## Instrument and reproducibility

The coordinate is Nₐ, with the present fixed by ordinary matter dilution relative to radiation, ρᵣ₀/ρₘ₀=1/3400. These provide a clock and initial condition. Use ρₘ₀/(3M²)=1 as the time unit. No independent cosmological constant is included. Initialize at Nₐ=−24 with the radiation power-law moments and draw S including this volume. Each step grows the four moments Jⱼ of the past cone in conformal time. Shift old powers by the binomial formula and add a midpoint shell a_mid⁴ Δη (Δη/2)ʲ. The conformal step uses midpoint ordinary expansion with the previous H/H_ordinary ratio. Compute ΔV from the increment of J₃ directly, add √ΔV times a fresh standard Gaussian and enforce the Friedmann constraint. Stop on nonpositive or nonfinite H². This is a specified expanding branch, without a bounce or a second draw. Failure between grid points can be missed.

Simulate on the stated grid, then interpolate H in ln a and integrate radial distances by trapezoids. The zero-amplitude control agrees with direct quadrature to relative 1e−4 across all tested distances and rates. All seeds and sample counts are in [make.sh](make.sh). Each binary record has 36 doubles. It contains β, stop coordinate (positive means survived), two vacuum-to-ordinary ratios, ΩΛ, two finite acceleration estimates, six DM,DH pairs per unit B, six E values, the last-scattering distance per unit B and five pairs λ/(3M²H₀²), w. Failed paths have placeholder zeros after stopping. The CSV adds seed and zero-based row, with all target hits, extremes, controls and confirmation likelihood leaders. Replay regenerates all attempted histories and verifies SHA-256 digests of the binary arrays. Full arrays are temporary. For inspection run bash make.sh with an existing output directory. The normal generator and floating hashes are toolchain dependent.

## What is the probability?

The pilot had zero target hits among 131072 primary starts. The 1/256 run had two among 32768. A separate, predeclared confirmation at 1/128 found the following, with exact binomial intervals conditional on the simulation protocol.

| Confirmation | All 1,048,576 starts | Among 172,482 reaching today |
|---|---:|---:|
| Reaches today | 16.449% | 100% |
| ΩΛ from .65 through .75 | 17 (0.00162%) | 0.00986% |
| aH increases over last .1 e-fold | 27,353 (2.609%) | 15.859% |
| aH increases over last .02 | 49,080 (4.681%) | 28.455% |
| Target and .1 acceleration | 6 | 0.00348% |
| Target and .02 acceleration | 10 | 0.00580% |

The 95% interval for a target hit per start is 9.44×10⁻⁶ to 2.60×10⁻⁵. Among survivors ΩΛ has median .00275, central 68% [−.1333,.1383], central 90% [−.3271,.2644]. Thirteen hits have β between .1 and .2, four between .2 and .3. None of the starts at β≥.3 survived in this sample. At fixed β=.05,.10,.20,.33,1 the pilot survival fractions were 1,.9988,.0637,0,0 in 16384 attempts each.

![Survivors, acceleration and target band](survival.svg)

Define q_h=ln[H(Nₐ−h)/H(Nₐ)]/h−1. Acceleration here means q_h<0. An instantaneous probability is undefined for the unsmoothed Brownian pressure. Survival changes from 16.83% to 16.42% to 15.88% across the three resolutions. With an earlier start at −28 it is 16.36%. Grid effects exceed some binomial errors. No continuum probability is claimed.

A vacuum stress by itself has p/λ=−1. For its combined response with the receiver use the backward-bin estimator w_h=−1+[λ(Nₐ−h)−λ(Nₐ)]/(3hλ(Nₐ)), h=.1. It uses endpoint density and is singular near a zero. The table gives survivor quantiles at each epoch, not a smooth trajectory.

| z | 16% | Median | 84% | Opposite endpoint signs |
|---|---:|---:|---:|---:|
| 0 | −6.45 | −.986 | 4.49 | 23.3% |
| .5 | −6.37 | −.981 | 4.48 | 23.1% |
| 1 | −6.36 | −.973 | 4.42 | 22.9% |
| 2 | −6.35 | −.958 | 4.46 | 23.0% |
| 5 | −6.42 | −.961 | 4.49 | 23.2% |

## Likelihood and rare-event uncertainty

Use [six DESI pairs](../sky/pairs.dat), the [SN and acoustic summaries](../external/README.md), and the same Ω and B priors as LAW-0274 for A and U. Include radiation at the stated equality ratio in this comparison. S predicts the matter fraction instead of receiving an Ω fit. Marginalize its one amplitude uniformly on [0,1], with [0,.1] as a sensitivity test. Use the same B prior for all, treating the sound scale as an independent calibration. Integrate B analytically in a quadratic Gaussian with finite limits. The SN factor uses the published inverse-rate covariance. The acoustic angle is linearized at its implied B with fixed r⋆/rd. Arb encloses the Gaussian integral at selected likelihood leaders conditional on numerical coefficients. U quadrature at 300 and 600 nodes agrees to 1e−5. These are model-comparison diagnostics under smooth-history compression, without a full CMB transfer or supernova analysis.

| Primary comparison | A=U log Z | S log ratio estimate | S effective sample size | 97.5% upper log ratio |
|---|---:|---:|---:|---:|
| Five BAO pairs | −11.8213 | −9.06 | 4.13 | −4.78 |
| All BAO | −12.3606 | −14.46 | 1.42 | −4.45 |
| BAO + SN | −15.2043 | −54.95 | 1.08 | −1.61 |
| BAO + SN + acoustic | −18.1530 | −62.81 | 1.00 | −.934 |

Likelihood peaks are normalized to one. The posterior predictive reserve log ratio estimate is −5.40. The table's point estimates for S are severely undersampled. **Use the bounds for decisions.** The simultaneous 95% statement covers the two prespecified endpoints, all BAO and all three summaries, giving S/U ratios below .0117 and .393 respectively for the primary prior. The wider Ω,B prior gives a joint upper log ratio −.460. The low-amplitude pilot's all-BAO upper log ratio is −1.89 at 95% individually, with an inconclusive compressed joint bound +2.31. These are sampling bounds for the specified numerical model, conditional on treating failed histories as zero likelihood. Conditioning instead on reaching today increases log ratios by about 1.805 for the broad amplitude prior, leaving the compressed joint bound inconclusive. Neither convention supplies observer selection physics.

For the bound, whiten the BAO vector d and unit template t. If ||t||<(||d||−10)/B_max, all conditional likelihoods are below exp(−50). Otherwise the Gaussian area over B is at most √(2π)B_max/[(||d||−10)ΔB]. For the linearized acoustic factor, if its center exceeds 1.01 B_max the distance exceeds ten widths. Otherwise use √(2π)1.01 B_max(σθ/θ)/ΔB. Take the smaller applicable cap C, both far above exp(−50). For independent normalized bounded likelihoods Y=L/C∈[0,1], convexity gives E exp(−8Y)≤exp[−(1−exp(−8))EY]. Markov's inequality then bounds the true mean by C[8 mean(Y)+ln(40)/n]/[1−exp(−8)] with one-sided coverage 97.5%. The pilot uses ln(20) and a looser acoustic cap. These bounds do not include grid or astrophysical errors.
