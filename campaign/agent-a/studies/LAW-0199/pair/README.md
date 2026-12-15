# Does consistent charge dressing fix the moving pair?

**Certified in a finite model.** At 384 sites, the P=2 score moves from the earlier 1.03223 to 1.01688 when intermediate charges use the calibrated spectrum, then to **0.99490** with the accompanying diagonal self energies. At twice the strength it reaches **1.00202**. P=3 misses the 1% target at both strengths. A finer pitch at fixed length also fails at P=2. No localized row passes all three tests.

[Plan](plan.md) · [Width extension](extension.md) · [Exact pole enclosures](levels.csv) · [Scores](scores.csv) · [Width](wscores.csv) · [Small-box columns](small.py) · [Lean](Star.lean) · [Z3](guards.py) · [Replay](replay.sh)

This physical review received the LAW-0198 wire, calibration and mixed prescription. It uses the earlier matched photon and a new finite bath. It does not derive the parent study's induced photon. The time coordinate, pitch, volume, energy reference, particle tags and chosen residue are supplied. A fundamental metric with the same records is allowed.

## Scope and result

Let T be the minimum sum of two isolated charged energies at fixed momentum. E is the first positive tagged pole. The score divides T−E by √(4+P²)−√(E₀²+P²). Use g=8e² and a=2π/W. Entries rounded within .0001 include all localized common-bath cases. The width extension was designed after the point test.

| L | W | g | Profile | κℓ | S₁ | S₂ | S₃ |
|---:|---:|---:|---|---:|---:|---:|---:|
|192|8|2|point|11.8744|1.0027|1.0064|1.0744|
|288|12|2|point|12.9558|1.0065|1.0205|1.0398|
|384|8|1|point|13.4687|.9997|.9949|1.0397|
|384|8|2|point|24.0998|1.0015|1.0020|1.0638|
|192|8|4|point|21.1164|1.0074|1.0247|1.1343|
|192|8|4|thick|11.5984|1.0034|1.0067|1.0406|

The localization cut κℓ=√(1−E₀²/4) aL>10 excludes all 8 and 64 site results plus L=192 at g=1. The 8-site score at P=2 is .7143. The P=1 and 3 scores there involve odd momentum partitions. The fixed-length refinement from L=192 to 288 at g=2 hurts P=2 while improving P=3. The thick source squares to exp(−k⊥²) in momentum space. It keeps the infrared coupling only. External work at four links and the increase to five at g=4 are .14797702 and .00266590 on the point wire, .02455443 and .00182125 on the thick wire, within 10⁻⁸. These follow from the static QED_L source sum [checked here](z3.log). The charged threshold is dressed. Screening of the external potential by a dynamical sea is uncomputed.

## Model before elimination

Use the [previous current and mesh](../../LAW-0198/pair/README.md), including its transverse weights b_q, Gauss coefficient A_j, contact seagull, vacuum-subtracted stimulated pair term and charged d_i. In the formulas below these weights include g. All current factors still use the canonical w legs. The measured charged pole is prescribed on every lattice momentum by the previous order-e² rule. This is more information than just a rest mass. It preserves the comparison but does not ensure an exact dressed Ward identity.

For a charged mode i couple to channels l with energies d_l+Ω and 2d_i+d_l+Ω, and amplitudes √b J_il on each. The second is the stimulated antiparticle channel after vacuum subtraction. Let Σ_i(z) denote the sum of squared amplitudes divided by channel energy minus z. Set the central energy to d_i+Σ_i(d_i). Thus the exact charged pole is d_i and its central norm fraction is 1/(1+Σ′_i(d_i)). The added diagonal removes double counting of the on-shell photon shift. Substituting d inside the denominators changes the nominal perturbation rule beyond order e². This is a specified completion with a momentum-dependent subtraction.

For total momentum P in lattice mode units, put s=P−i, t=P−l and j=i−l. Retain two opposite tags. The two central sheets have equal diagonal energies d_i+d_s+Σ_i(d_i)+Σ_s(d_s), including the subtractions, and a common static interaction −A_j R⁺_il R⁺_st. In each sheet for each ordered i,l and transverse photon momentum with positive weight add an auxiliary oscillator with energy d_l+d_s+Ω and column

    √b_q ( J_il |i⟩ − J_ts |l⟩ ).

Use signed j for both emissions, with the opposite orientation for absorption. At the Nyquist frequency change both signs together, leaving the product invariant. At j=0 add the two amplitudes before squaring. Add two independent stimulated columns √b_q J_il |i⟩ and √b_q J_ts |l⟩ with energies higher by 2d_i and 2d_t respectively. These are effective channels. They do not span all four-particle scattering states. Connect the two central sheets by the anomalous matrix

    V_il = −A_j R⁻_il R⁻_st + J_il J_ts [F_j(d_i+d_l)+F_j(d_s+d_t)] ,
    F_j(x) = Σ_q b_q/(Ω_q+x).

This retains the earlier vacuum vertex at a fixed reference and includes both creation orders. It is a static interaction between sheets. The photon bath above mediates scattering within each sheet. No extra energy-dependent dressing of V is claimed.

## Elimination and control

**Proved finite algebra, certified inequalities.** The Schur complement in each sheet is H(z), with z=E or −E. Its diagonal self terms for charge i become Σ_i(d_i)−Σ_i(z−d_s), and similarly for s. The exchange is +J_il J_ts [F_j(d_l+d_s−z)+F_j(d_i+d_t−z)]. Both emission orders are required. Below the free radiation threshold, −H′(z) is a positive Gram sum. With the mutual interactions removed and the two emissions distinguished, the diagonal self terms vanish at z=d_i+d_s. The derivative there is exactly the sum of charged normalization corrections. Exact tensor-product residues would additionally include a two-photon term.

The mixed control drops both diagonal differences and keeps the same exchange, charged energies and V. In particular it drops the normalization slope. The individual exchange-only cross term is indefinite when the two emitters are independent. It cannot by itself be the square of a passive bath column. In the 384, g=1 comparison the old 1.03223 used w instead of d in the intermediate denominators. The controlled change at fixed d is **1.01688 to .99490**. The analogous g=2 change is **1.04213 to 1.00202**. Neither result establishes convergence of a photon-number expansion.

The supplied charged pole alone cannot identify an off-shell derivative. The [solver witness](z3.log) adds an auxiliary pole at 4 to a charge at 2, with unit coupling and a 1/2 central subtraction compensation. The charged pole stays at 2, but the derivative normalization becomes 1.25. Measuring the central weight distinguishes this rival. More generally an unretained positive block at distance at least δ coupled by norm b changes the Schur complement by at most b²/δ. The scalar inequality is checked by Z3. No bound on b for the unrestricted theory is supplied.

## Certificate and replay

**Certified in the finite reduction with IEEE arithmetic assumptions.** The energy tables [main](levels.csv) and [width](width.csv) give L, W, g, P, common switch, lower and upper T, lower and upper E, and derivative ceiling η. Energy ticks are 10⁻¹⁰ and derivative ticks 10⁻⁵. In the width files w2 indicates point and w1 thick at g=4. Score ticks are 10⁻⁷. The drive is (T−E)/(2−E₀). The norm floor is zero by convention for the mixed control.

- [Numerical proposals](propose.py) use splines and a secant solve. The [independent check](verify.cpp) shares the model and inherits the previous mesh, signed vertex and interval machinery, with new dressed denominators, weights, derivatives and sheet checks. Arb bounds all [inputs](mesh.py) within 10⁻¹⁴. C++ expands each operation by adjacent binary64 values with contraction disabled. The only grouped sums use 14 terms of a positive geometric series at checked ratio ≤.16. At most 100 groups and 14 Horner steps are covered by a relative allowance of 10⁻¹¹ for rounding plus 2×10⁻¹¹ for the upper tail. The differentiated series has relative tail ≤15×.16¹⁴ with total upper slack 10⁻⁸. In either case the denominator minimum is positive.
- At every charge momentum the checker bounds d_i−d_l strictly below the minimum free photon cost for i≠l. Successive free photons cannot lower T. [Radiation logs](bath.log) and [width logs](width.log) report work at g=1 in ticks of 10⁻¹⁰. Spectral rows encode L followed by the digits g,P,common. The radiation margin in 10⁻⁶ ticks bounds the lowest positive-weight scattering oscillator above T. Stimulated columns are higher. This protects against free radiative escape in the finite star. Interacting radiative channels and finite lifetimes are open.
- To bound ‖H′‖ on [−T,T], sum absolute derivatives of the two exchange orders at the upper threshold and add the two diagonal derivative ceilings at isolated charge poles. The latter dominate since z−d_s≤d_i. The [matrix check](poles.py) certifies η≤.7, H(z)>I by diagonal dominance plus derivative slack, and ‖V‖ below .099 times the certified uniform floor for H. Eliminate the negative central sheet. Its positive-sheet Schur complement S(E)=H(E)−E−V(H(−E)+E)⁻¹V starts positive. Its derivative is bounded above by −1+η+.01(1+η)<−.28. Thus a bracket for the zero of the smallest eigenvalue isolates the first loss of positivity. In the common case this is also the first positive zero of the full affine pencil since all eliminated oscillators have positive denominators.
- At E* near the trial root the doubled central K has diagonal blocks H(±E*)∓E* and off-diagonal V. The verifier bounds K+2×10⁻⁹ I from below by a positive Cholesky residual margin including input radii, 10⁻¹² absolute and 10⁻¹²‖|L||Lᵀ|‖∞ rounding. It requires a trial with positive-sheet norm squared >.9 and K quadratic form below 2×10⁻⁹ including rounding and interval errors. These rounding allowances dominate the dot-product bounds at dimension ≤1536 and row norm <25. The minimizing negative-sheet vector has norm ≤.1 for a unit positive vector. Hence the smallest eigenvalue of S(E*) lies between −2.02×10⁻⁹ and 2×10⁻⁹/.9. The slope bound puts the true crossing within 10⁻⁸. The total squared projection onto both zero-photon central sheets for a Euclidean normalized star eigenvector is ≥1/(1+η), from the norms of its eliminated coordinates. This is not a lower bound on any specific local matrix element.
- [Independent Arb check](small.py) constructs every two-entry photon column and stimulated column explicitly at L=8 and carries out interval LDLᵀ after exact block elimination. Each sheet has 12,096 columns. All four momenta give inertia counts 0,0,1 at zero and at the bracket endpoints. An initial row initialization erased earlier column contributions. The symmetry test rejected it. Initializing both central blocks before adding any columns resolved the defect. The main verifier never uses the column implementation. Replay also requires rejection of a corrupted threshold.

Run bash replay.sh here with the study toolchain. This is a test of a selected compression with fixed work and charge inputs. No general derivation of a common light speed or full compact vacuum follows.

## Parent extension at fixed length after independent review

**Certified** with [additional cases](fine.md), [bounds](fine.csv) and [scores](fscores.csv). The original reviewer had tested W=12 at shorter length. At the same physical length 96π and P=2, S moves from .99490 through 1.00838 to 1.01312 as W goes from 8 through 12 to 16. At twice the strength the sequence is 1.00202, 1.01650, 1.02370. All W=16 P=3 scores miss. The .099 absolute off-diagonal budget was too tight in the finest strong rest case (about .105). Use the ratio to the verified uniform central lower bound instead. The lower bound there exceeds 1.44 and the ratio remains below .099. No spectral tolerance changed.

**Exact interpolation, numerical extrapolation.** [Rational polynomial intercepts](fit.log) in 10⁻⁷ ticks give 1.0192 and 1.0346 for the two strengths. Linear fits in 1/W² to the two finest points give 1.0192 and 1.0330. These agree on the direction of the residual. No estimate of the error of extrapolation follows. The [earlier](../../LAW-0198/pair/README.md) approximately 5% diagnostic residual has decreased, with no certified vanishing limit.
