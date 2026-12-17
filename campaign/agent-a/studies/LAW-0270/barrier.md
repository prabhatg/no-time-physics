# A limit that survives momentum redistribution

**Can arbitrarily fast elastic scattering fix the delay?** Heating the massive particles reduces the trace per particle. There is a limit because even giving them the *entire* energy density only buys a finite reduction. One number, the rest energy per initial total energy, is sufficient for a necessary test. No cross section for soft angular absorption enters.

[Lean algebra](Trace.lean) · [Arb evaluation](barrier.py) · [Numbers](barrier.log) · [Kinetic comparison](transport/README.md) · [Entropy assumptions](sky/README.md)

## Trace inequality

Start at a=1 with ρᵢ=.5G⁴. Assume a spatially flat expanding Friedmann solution, local energy conservation, constant positive radial mass m, positive on-shell distributions, and nonnegative total trace from everything else (convention ρ−3p). All components have nonnegative energy. For any real t, integrate E(m/E−t)² against the physical radial number distribution. Add t² times the remaining energy density and its trace. Minimizing in t gives

    ρ(ρ−3p) ≥ (m n)².

No fixed comoving momenta, kinetic temperature or individual radial decay law are required. Let J=m nᵢ/ρᵢ be a lower bound from a proposed particle interpretation. In a spectrum of energy fractions Rⱼ with pⱼ/m=kⱼ take J=Σ Rⱼ/√(1+kⱼ²) over nonzero modes only. Assume total comoving radial number cannot fall faster than γHᵢ times itself per proper time. The vacuum rate is about .00901 Hᵢ, with Hᵢ=H₀/√2. Use γ=.0091 as a testable ceiling. Stimulated transfer can violate it.

Set x=a²−1, S=a⁴ρ/ρᵢ, H/Hᵢ=√S/a². The comparison function U=exp(−2γHᵢ Δt) bounds the square of the surviving comoving fraction from below. With primes denoting d/dx,

    S′ = a²(ρ−3p)/(2ρᵢ),    2 S S′ ≥ J² U,    √S U′ = −γ U.
    (4γ S^(3/2) + 3J² U)′ ≥ 0.

This packages the feedback of a larger H on the available decay time into the inequality. At ρ=10⁻⁸G⁴ we have a≥84. If S ever reaches 4 it cannot fall again. Otherwise √S≤2 throughout, so U_final≤exp[−γ(84²−1)/2]. This is an upper bound on the **comparison function**, even if physical survival is much higher. Thus the extra expansion ln S/4 is bounded below by the smaller of ln 4/4 and

    (1/6) ln[1 + (3J²/4γ)(1−exp(−γ(84²−1)/2))].

## A joint entropy and radiation test

Adopt the [release assumptions](sky/README.md), including that any residual energy is assigned to visible or relativistic products and subsequently no additional entropy is injected. Write g₀=106.75, Z=(gₑ/g₀)^(4/3)/(g/g₀), V the visible energy fraction and A=(43/7)(10.75/g₀)^(1/3). Then

    s = s_pre + (ln S + ln(Z V))/4,
    ΔN_early ≥ A (1−V)/(Z V).

The radiation formula is exact for free relativistic escape in this model. For a still coupled real axion, replace its h/V=1/g term by (4/7)(10.75/d)^(4/3), at least as large since d≤gₑ. With gₛ≥g₀, gₛ/g≥3/4, and gₑ≥gₛ g₀/(g₀+1), Z≥b=(3/4)(g₀/(g₀+1))^(4/3). The single combination Z V appears in both tests. Imposing ΔN_early≤.226 yields

    Z V ≥ b A/(A+.226 b) > .6997453.

Even granting s_pre=0, at most .089260 e-fold can be recovered this way. The inherited s≤.1874414 then requires S≤3.02468. This tightens the separate extrema used in the independent sky calculation. A negative prelude, late injection, surviving nonrelativistic matter or stiff pressure needs a new calculation.

## What would have to change?

[Arb](barrier.log) on the saved decimal spectra gives J≤.22736056 as a **necessary** condition at γ=.0091. Each row assumes a fresh start at that slice, with no prior delay. The last column is a tested upper ceiling on the loss rate that still fails, in units of Hᵢ. Actual rates need to exceed it somewhere, or another hypothesis needs to fail.

| Handoff | J | Minimum s, rounded down | Excluded ceiling |
|---|---:|---:|---:|
| 32³, 640 | .26451 | .22940 | .01231 |
| 48³, 640 | .27409 | .23956 | .01322 |
| 32³, 1600 | .23270 | .19373 | .00953 |
| 48³, 1600 | .23961 | .20174 | .01010 |

At the earlier fine handoff, reducing J first would cost at least 17.04% of the inferred count at fixed energy. This is not a measured number loss. The coarse late row fails the UV cut. The [wave records](waves/README.md) test whether the field can avoid this inference. A dephased massive particle description of a correlated field is an assumption central to the whole calculation.

Lean proves the finite-mixture inequality, its scaled form, the sign of the derivative after substitution, and the entropy elimination. The Friedmann and comparison equations, calculus, interpretation of counts and release assumptions are analytical inputs. Arb checks the constants and thresholds. Neither tool verifies that quasiparticles actually form.

## Follow-up after the field crossed the weak bound

The [fine restart](waves/late.num) first crosses .22736 at mt=2920. Of 61 samples including the join, 42 cross with the primary definition and 35 with zero momentum restored. The quadratic projection gives 36 and 18. Even the least favorable definition thus crosses on some slices. The UV fraction stays under 1.55%. This removes the weak obstruction on those slices. It does not show that the delay is small enough.

The prior entropy envelope permits an almost pressureless gas with the entropy of the Standard Model. That extremum is inconsistent with the ideal light component already in the transport equations. Suppose B effective degrees of freedom are exactly massless and in the visible gas at release. Other equilibrated components have nonnegative pressure, with negligible chemical potentials. Then 4gₛ≥3g+B. Weighted arithmetic-geometric mean gives

    gₛ⁴ ≥ B g³,
    Z ≥ (B/g₀)^(1/3) [B/(B+1)]^(4/3).

The second line allows the same real-axion entropy correction, with d≥B or immediate release. [Lean](Light.lean) proves the first line by factoring the difference after clearing 4⁴. [Arb](light.py) propagates the second through the identical radiation and survival tests on the saved inputs. This refinement was devised after the crossing. It has a physical assumption independent of the observed J.

| Assumed light count B | Maximum allowed J, approximate | Minimum s at J=.2136 |
|---|---:|---:|
| 50 | .22323 | .17572 |
| 60 | .21068 | .19106 |
| 80 | .19204 | .21481 |
| 106.75 | .17457 | .23814 |

The model uses B=106.75. Even 60 suffices for the tested samples, while the 50-state bound would be inconclusive for some. At full B the joint correction is at most .021909 e-fold. The [final fine spectrum](waves/fine4800.dat) gives J=.22104009 and s≥.24722. At least another 21.0% of that inferred count would have to be removed before a fresh kinetic start at fixed energy and unchanged rate ceiling. [All UV-accepted records](light.log) exceed .2136 across the four conventions. They are correlated slices of five trajectories. These tests do not prove a lower bound on a continuum field or on a future time beyond the run.

A genuinely unequilibrated or interacting visible sector with no such ideal pressure component could evade the refinement. A negative trace, rapid number change, a moving mass or a different pivot calibration also changes the question. Those escapes should be tested directly.
