# A self-consistent first pass preserves the phase test

Backreaction from the tested Dirac band leaves the S₁ shell energy **35.48% above linear** on the first return. Complete dephasing at the outer turn changes that ratio from 1.355 to 2.963 at the same instantaneous energy. Neither number gives a bath temperature.

[Design](design.md) · [Integrator](source.cpp) · [Results](source.log) · [Parent pulse](../../LAW-0263/pulse.md)

## One energy for the field and the modes

Use x=X/f, τ=Wt, W=G²/f, G=1555850 GeV, f²=.938272 × 2.435×10¹⁸ GeV² and k in units W. Take v=x′, V=(1−x⁴)², m=1100 F(x)/W and h=(m,0,k), ω=|h|. The Bloch vector r represents one pair sector evolving under h·σ. For C=2(W/G)⁴/π², define

    E/G⁴ = v²/2 + V + A C ∫ k² (h·r + ω) dk
    r′ = 2 h × r
    v′ = −Vₓ − A C mₓ ∫ k² (r₁ + m/ω) dk.

The instantaneous vacuum subtraction +ω enters both the energy and the force. The coefficient reproduces the parent normalization because h·r+ω=2ωn with n the excited fraction. The derivative h·r′ vanishes. The remaining derivatives cancel the scalar work exactly. Only A=1 represents the parent multiplicity. A=0 is a passive probe, A=10⁸ a deliberately amplified source. Modes outside .1–10 are absent from both terms. This prescription defines a finite model, with no renormalized all-momentum claim.

Launch x=.025 with v=+√(4x⁴−2x⁸) and r=−h/ω. Stop at the first inward crossing of .025 or next inner turn. The end time is dynamical. These endpoints approximate the parent's T=20 run. There is no imposed mass history. Proper time and wavelengths use the supplied metric. Phase and occupation records leave an identical metric rival. The one-field trajectory omits spatial gradients, angular motion, expansion, collisions, other species and mixing with heavy partners. Small excess compared with G⁴ on a near-separatrix orbit does not bound long-time phase errors.

## A discrete conservation check

Use Δx/Δτ equal to the mean of endpoint velocities. Rotate each spin exactly around the endpoint-averaged h through 2|mean h|Δτ. Thus mean h·Δr=0. Use polynomial secants for Vₓ and mₓ and replace r₁+m/ω by mean r₁+(m_old+m_new)/(ω_old+ω_new). The exact discrete product rule then gives ΔE=0 for the implicit equations. Iterate to consistency, bisect for events and monitor the full residual. An initial S₂ secant missing the factor two on x⁷ failed this energy test and was corrected. An early output format mixed double and long double and was fixed before recording the table.

Run `bash replay.sh` with g++ 14 on x86-64. Scalar state uses extended precision and spin rotations use double. In the log hz is steps per W⁻¹ and n multiplies 80, 32 and 224 equal midpoint bins on [.1,2.6], [2.6,3] and [3,10]. Profiles −1,0,1,2 denote constant one, x, x³(2−x²) and x⁵(3−2x²). Excess and shell are per parent multiplicity, feedback is A times the full excess. All energies below are in G⁴ units.

| Profile | Unitary shell | Unitary .1–10 | Dephased shell | Inner turn x at 10⁸ |
|---|---:|---:|---:|---:|
| Linear | 1.90244×10⁻¹⁴ | 1.92814×10⁻¹³ | 9.79904×10⁻¹⁵ | .05572 |
| S₁ | 2.57744×10⁻¹⁴ | 4.66639×10⁻¹³ | 2.90377×10⁻¹⁴ | .06950 |
| S₂ | 2.13934×10⁻¹⁴ | 4.01734×10⁻¹² | 1.01678×10⁻¹³ | .11904 |

Unitary and amplified entries use (400,2). Doubling the step rate from 200 and then doubling the momentum bins separately shift unitary physical shell energies by less than .1%. The dephased and echo tests use (200,1). Passive versus physical shell energies there agree to 10⁻⁶ relative. Constant mass produces less than 10⁻²¹ total excess. The maximum physical energy residual is below 10⁻¹⁷ and the amplified residual below 10⁻¹³. The amplified source turns before return to the original field value. Its shell is measured at that turn. These are numerical checks without truncation error enclosures.

## What a phase-blind observer discards

The log records ∫k² h₂(n) dk and ∫k² h₂((1−|r|)/2) dk for binary entropy h₂ in nats. The first ignores coherence. The second is the pair density matrix entropy. Neither is a measured thermodynamic entropy density. Unitary evolution conserves |r|, leaving the second zero analytically even when the first grows. Dephasing once at the outer turn maps r to h(h·r)/ω². This intervention preserves energy and discards off-diagonal information. The S₁ pair entropy integral then rises to 1.0683. A dynamical environment paying for that operation is absent.

Reverse v and r₂ and replay the steps backwards in order without further interventions. With no erasure the maximum final scalar state error is below 10⁻¹³ and absolute residual band energy below 10⁻²². With erasure S₁ still carries 4.38×10⁻¹³ after reversal. Reversing all spins requires a phase reference and access to the modes. The failed echo after erasure tests information loss, not an intrinsic thermodynamic arrow.
