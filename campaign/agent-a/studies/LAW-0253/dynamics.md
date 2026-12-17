# Local equations, calibration and limits

[Freeze](plan.md) · [Sampling](grid.md) · [Python](solve.py) · [C++](trace.cpp) · [Grid](grid.log) · [Trajectories](path.csv) · [Sensitivity](stress.py) · [Scores](score.log)

## Change the action, preserve universal coupling

In natural units with signature −+++ take

    S=∫√−g_E [M² R_E/2 − M²(∂q)²/2 − C U(q)] + S_m[g_J,φ,SM]
    g_J=A² g_E,    ln A=βq+Bq²/2,    α=d ln A/dq=β+Bq
    β=1/√6,    M=2.435×10¹⁸ GeV,    m=5 meV,    C=M²m².

Use U=q²/2 for the new scalar. For the **fixed control** B=0 also restore U=3(A²−1)²/4 to recover R+R²/(6m²). Hence setting B to zero in the new quadratic theory alone would not reproduce every control. This adds an independent coupling and replaces the pure curvature action. Universal coupling and a least-coupling point are familiar [Damour–Polyakov ideas](https://arxiv.org/abs/hep-th/9401069). The quantities being tested here are the displacement, production and resonance for this chosen action.

A positive trace Θ in C units displaces q by q=−α A⁴ Θ at static equilibrium. Thus α=β/(1+B A⁴Θ). The restoring coefficient at fixed source is ν²=U''+(B+4α²)A⁴Θ. For the quadratic branch a positive source puts the unique root between −β/B and 0. The sign need not persist at negative trace. Fix B*=C/(ρ−3P) at 159.5 GeV with the central plasma, about 330814. This sets a transition density of 4.48×10⁸ GeV⁴ by hypothesis. During the plateau ν≈212.6 and q≈−1.234×10⁻⁶. The conformal factor changes by about 2.5×10⁻⁷ from vacuum. The large frequency reduces displacement. It does not set the amount of work done by the moving equilibrium.

A>0 and canonical Einstein kinetic terms keep the metric null cone and high-frequency scalar principal sign. The [pressure test](pressure/README.md) controls material sound speeds for the interpolant. Even in a bath alone an isentropic perturbation at fixed a_E adds −α² A⁴ F_b(4b−F) to ν². The Z3 bath test uses A=1 and a restricted density bound. During transfer the inflaton, metric, radiation and scalar must fluctuate together. The reported ν² is a diagnostic, not a spectrum. The dimension-six scale M/√B*=4.23×10¹⁵ GeV does not protect the inflation potential. An independent Jordan vacuum term J adds (4B+16β²)J/C to the curvature of U at zero before retuning. An allowed Jordan vacuum subtraction removes that whole A⁴ term. The cosmological constant remains an input.

## Matter model and two time variables

Retain the [LAW-0252 tree fit](../LAW-0252/primordial/README.md) with plateau G⁴, G=1500 GeV, v₀=1180484.28888 GeV and mI=√32 G²/v₀≈10.782 GeV. The late potential is G⁴(1−y⁴)², y=φ/v₀. Add −c y⁴ Fμν F̃μν/16 in the Jordan frame, giving slope c/v₀ for the usual −g δφ F F̃/4 convention. For one massless channel set Γ₀=c²mI³/(64πv₀²) using the vacuum two-body normalization. Our local dissipative ansatz is Γ=Γ₀ y⁶. The rate off the pole, occupation numbers, charged carriers and transport to the standard plasma are **assumptions**. We test two limits. The optimistic one instantaneously equilibrates all work. The rival multiplies Γ by [1−(.2T/mI)²]₊^(3/2) for daughter masses .1T. Scattering and off-shell transfer can evade that cap.

Write x=m t_E, prime=d/dx, v=q', N=ln a_E, h=N', j=h+αv. Then dt_J=A dt_E, a_J=A a_E and H_J/m=j/A. The acceleration changes sign at j'+h j=0. Let ρ,b be Jordan inflaton and bath energy densities divided by C, F=(ρ_b−3P_b)/C, K the kinetic fraction of inflaton energy and D its y⁶-weighted version. The closed homogeneous model is

    3h²=A⁴(ρ+b)+v²/2+U
    Θ=ρ(4−6K)+F,      v'=−3h v−U_q−α A⁴ Θ
    Q=2A(Γ₀/m)ρD × blocking
    ρ'=−6jKρ−Q,       b'=Q−j(4b−F)
    (3h²)'=−3h[v²+A⁴(2ρK+(4b−F)/3)]
    T (s_J a_J³/C)'=a_J³ Q,       s_J/C=(4b−F)/(3T).

The last two balances follow by substitution and equilibrium thermodynamics. Lean checks the cancellations. They do not derive equilibrium or a thermodynamic arrow. The bath closes the system using one inherited [trace and pressure reconstruction](eos/flow.py). The two correlated deformations change the heat capacity coherently in the electroweak region and the high-temperature pressure ratio in a linked direction. Another doubles the log join width from .12 to .24. All retain B*. The low stress can give a negative thermal trace above 300 GeV. Its effect is an extreme stress, without a claim of physical probability. The positive high and wide deformations alone already invalidate robustness.

## Launch, switches and diagnostics

At small positive y use the late asymptotic growing solution with loss 1−e≈2h(mv₀/G²)y³/A, e=Cρ/G⁴. The scalar begins at the plateau equilibrium, with no incoming wave and b=0. Evolve in ln y from 10⁻⁷ (also 10⁻⁸) through the first minimum. This is an asymptotic join to the inherited pivot, not a joint refit or a full pivot-to-QCD perturbation solver. For c=1 the first minimum already has 2.128 GeV⁴ of bath energy. The 155 MeV heating event is inside this fall. Zero coupling stays cold. At the first minimum define N=x=0 for logging and carry e,b,q,v into the average. There is no scalar reset. The perturbation seeds and sudden conversion are separate controls. The averaged continuation loses microscopic phase information.

For each return write y⁴=1−√e cos θ. Average sin²θ and y⁶sin²θ with weight y⁻³ to get K,D. Interpolate them against log[(1−e)/e] with 256/512 Gauss nodes clustered by θ=πu⁴. The late evolution uses the DOP853 tableau with variable step caps .2/.1 scaled down by frequency and by relative changes at launch. An auxiliary quadrature integrates

    [exp(ix)(q+i v)]' = i exp(ix)(v'+q).

It keeps the initial phasor, damping and all nonlinear terms. This identity diagnoses numerical consistency. It does not turn a fitted background into an independent release prediction. The maximum relative reconstruction discrepancy is 1.46×10⁻⁷. The sampled fractional energy residual is <3.7×10⁻¹³ and entropy discrepancy <2.2×10⁻¹¹. The maximum cold ratio change on joint refinement is .203% relative. Exit and crossing times are first sampled brackets, with up to 7.8% relative change in the exit marker across all controls. The raw frequency derivative spikes near the initial averaged join. etaLate starts at x>.01. Neither maximum alone measures excitation. For example the fixed control at c=1 has etaLate=.262 and the B* case .114, while yields differ by over eleven orders of magnitude. The matter force, its phase and initial displacement all enter.

At low T subtract the approximate static center q₀=−βF/(1+BF) and read

    R = C [(q−q₀)²+v²+3h v(q−q₀)] / [2 A³ s_J (0.4374643 eV)].

This is a late quadratic action proxy including a leading dilution correction. It omits center velocity, nonlinear and higher adiabatic terms. Truncate only after the inflaton is negligible for a reported late yield. Negative entries denote absent events or unscored yields. For blocking or c=0 stop at x=100. The two changing-pole examples were continued to 1 GeV at two caps and transported to 5 MeV conserving action and entropy. At 155 MeV the central wave amplitude is about 1.40×10⁻¹³, compared with |q₀|≈3.36×10⁻¹⁸. At 5 MeV its cold fraction is 9.72×10⁻⁹. This last extrapolation is conditional. Separate interval bounds for the fixed pole in [low](low/README.md) and [pressure](pressure/README.md) do not certify this branch.

Grid columns x90,x10 mark loss of 10% and 90% of original roll energy including dilution. They are separate from an entropy width. The heating count and material fraction use temperature 170 GeV and b/(b+ρ) at its last cooling event. Neither binding energy nor scalar energy is counted as bath. [Path data](path.csv) retain the source quadratures, logit, pressure trace and sampled acceleration. [Stress data](stress.log) give S divided by ideal instantaneous comoving entropy at the minimum in Einstein scale-factor normalization. The independently varied inputs are G,m,v₀,B,c, with mI and Γ₀ updated by identity. Pivot coefficients, β and M are fixed. Varying G and v₀ is a local late-sector diagnostic that does not sustain a simultaneous pivot fit.
