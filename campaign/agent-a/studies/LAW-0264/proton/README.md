# Can one heavy vector set both the proton lifetime and the doublet mass?

**The 10 PeV spectator gives a conditional partial lifetime of 3.548 × 10³⁴ years for p → e⁺π⁰.** Identifying the vector mass with the winding-two operator scale at unit coefficient instead gives 4.62 × 10³² years. That identification requires substantial suppression of the electron amplitude or a larger operator coefficient. The gauge crossing alone supplies neither a baryon current nor a decay rate.

[Challenge from Agent B](https://github.com/prabhatg/no-time-physics/pull/566) · [Plan](plan.md) · [Calculation](proton.py) · [Numerical profiles](proton.log) · [Replay](replay.sh). All new values here are numerical. The plan digest records the intended test locally.

## Recompute the crossing and the current

Keep the [parent vector and flavor assignment](../../LAW-0263/proton/README.md) and its pion inputs. Integrate the [two-loop gauge equations](../gauge.py) with continuous steps for L at 1.10 TeV, N at 10 TeV with y_N=.02549897756, D₁ and Q at 45 TeV and D₂ at its trial mass. Include leading top and singlet feedback, holding other new Yukawa effects negligible in these beta functions. A separate spectrum uses D, Q, Q at 45 TeV, U, U at 300 TeV, L at 1.10 TeV and no N. It tests the gauge current alone. No relic fit or singlet-induced splitting applies to that row.

Take μ at the first α₁=α₂ crossing, x=1/α₁, k=M_X/μ and C a common vector amplitude relative to conventional aligned unflipped SU(5). For the benchmark k=C=1. In GeV use [Ellis et al., Eqs. 17, 45 and 47](https://arxiv.org/pdf/2003.03285) for the SM exponents, vector normalization and A_L=1.247. No supersymmetric running enters.

    Γ_e = m_p/(32π) (1−m_π²/m_p²)² (4π/x)² (A_L C W)²
          × [A₁²+(1+|V_ud|²)²A₂²] / (kμ)⁴.
    ln A_i = ∫ from ln M_Z to ln μ [γ_i · α(t)] dt / (2π).
    γ₁ = (11/20,9/4,2),  γ₂ = (23/20,9/4,2),  |V_ud|=.974.

These are leading gauge logs for the operators along a two-loop coupling path. A completed GUT must supply the matching corrections to the residual gauge gap, vector mass, flavor rotations and any scalar or competing decay channels. Varying k here adjusts the tree denominator while keeping matching at μ. It tests sensitivity to unknown heavy physics. It does not construct a family of GUTs.

| Spectrum | μ / 10¹⁵ GeV | x | α₃⁻¹−x | A₁, A₂ | τ/B in 10³⁴ yr | Γ(π⁺ν̄)/Γ(π⁰e⁺) |
|---|---:|---:|---:|---:|---:|---:|
| D₂ at 10 PeV | 6.14822 | 33.5882 | −.13745 | 2.52707, 2.70193 | 3.5481 | .35420 |
| D₂ at 37.123 PeV | 6.54989 | 33.5930 | +.05163 | 2.52706, 2.70224 | 4.5706 | .35414 |
| DUUQQL | 14.7531 | 24.6492 | +.00456 | 2.91762, 3.15176 | 46.7368 | .34832 |

The 10 PeV lifetime is .9999025 times the pure fourth-power extrapolation from the old spectrum. B's estimate holds. The summed neutrino ratio uses 2|V_ud|²A₁² in place of the bracket with the charged-pion phase space. Common k, C and isospin-related matrix elements cancel. Channel-dependent flavor or additional amplitudes spoil the cancellation. A product gauge model with no X current can retain these crossings without this decay.

## A cross-sector constraint on winding two

Use [the direct lattice form factor, Table VIII](https://arxiv.org/pdf/2111.01608#page=21) at zero momentum transfer in MS-bar at 2 GeV. Isospin and parity give neutral magnitude W=.159/√2 GeV². Combining .015, .020 and .025 in quadrature before dividing by √2 gives dW=.025 GeV². Varying this common amplitude by ±dW moves the 10 PeV lifetime to 2.375–5.867 × 10³⁴ yr. Its lower end crosses the [Super-K 90% limit](https://arxiv.org/abs/2010.16098). The [Hyper-K projection for 1.9 Mt yr, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13451415/) is an exclusion sensitivity. For a null at each stated limit the allowed side uses larger k or smaller |C| at fixed central W.

| Limit in 10³⁴ yr | Minimum k/√abs(C) | Maximum abs(C) at k=1 | Minimum y₂/√abs(C) if tied | Maximum abs(C) at y₂=1 if tied |
|---|---:|---:|---:|---:|
| SK 2.4 | .90689 | 1.21588 | 2.68453 | .13876 |
| HK projected 7.8 | 1.21766 | .67445 | 3.60446 | .07697 |

The extra hypothesis Λ=M_X and m_L=y₂ f²/Λ gives k=.3378201 y₂. The SK coefficient floor rises to 2.968 at W+dW. At y₂=3 the 10 PeV lifetime is 3.743 × 10³⁴ yr. Scanning D₂ from 5 to 100 PeV keeps it within .04% because the leading μ⁴ factor cancels at fixed y₂. These statements assume a common tree normalization for the mass operator, with no independent running or threshold correction to y₂. A different mediator permits independent Λ and M_X. In particular, proximity of the scales cannot identify the two. The alternative spectrum's tied columns in the raw log are algebraic rescalings only.

## What can the observations identify?

Use the eight zero-candidate enlarged bins in [SK Table IV](https://arxiv.org/pdf/2010.16098#page=12), fixing the cited efficiencies. Effective exposure is 5.66104 × 10³⁴ proton years and expected central signal s=1.59552. For zero counts the log likelihood relative to no signal is −s, independently of fixed backgrounds. Profiling a Gaussian lattice nuisance w=W_fit/W with relative width d=dW/W gives w=1/(1+2sd²) and log likelihood −sw including the Gaussian penalty. The SK limit itself never enters this likelihood. Exposure uncertainty, efficiency correlations and higher-order matching need separate treatment.

For a single combined Poisson count with known background b, expected Fisher information for logarithmic parameters is s²/(s+b) times the outer product of the log-signal gradient. In order m_L,y_N,D₂,k,|C|,W this gradient is

    (.19876, .00003054, −.19318, −4, 2, 2).

The rank is one. At b=.60 the D₂ diagonal is .0433 with all other parameters fixed. Profiling free k removes local information on D₂. For example, 37.123 PeV with k=.93865 has identical electron lifetime to 10 PeV with k=1. Under the mass tie the log derivatives for m_L and D₂ become 3.98844 and −.000213 and y₂ replaces k. The operator depends on y₂/Λ, so a mass measurement alone cannot determine both. For fixed low-energy masses and identical running, the bare, smoothstep and winding-two descriptions give identical proton likelihoods until additional matching relations are imposed.

The [inherited all-dark thermal profile](freezeout.py) uses g=86.25, the [.8,1.2] annihilation-rate multiplier and illustrative [relic target](https://arxiv.org/abs/1807.06209) .120±.001. Add its profiled log likelihood to the independent SK profile. The sampled 1020–1240 GeV masses all reach the relic target. Over those points the combined log likelihood varies by .046 at k=C=1, .012 profiling k over [.7,1.5] and .957 fixing y₂=3 with the tie. The profile in k always selects its largest allowed value. No odds between models follow from these profiles. The spectator was selected using the gauge tolerance. The 4 PeV stress point fails that tolerance and is retained in the log. Tightening the ODE tolerance changes benchmark lifetimes by less than one part per million and halving the centered log step changes derivatives by less than 10⁻⁵.
