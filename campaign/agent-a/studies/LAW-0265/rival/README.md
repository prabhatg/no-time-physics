# Pinning the chiral orientation can still leave the wrong force

**A counterexample to unavoidable realignment.** Off-diagonal masses of opposite winding allow a stable chiral orientation at negative X and preserve the cold anomaly. In a light example the net force still points away from zero. A heavier example recovers the signed source at a calculable curvature cost. The numerical trade uses conditional QCD matching. It imposes no bound on an independently adjusted physical mass.

[Prior design](design.md) · [Calculation](rescue.py) · [Results](rescue.log) · [Replay](replay.sh). This is an internal adversarial check using the [DUUQQL spectrum and threshold assumptions](../../LAW-0264/flavors.md). GeV units. Use the rounded parent calibration f²=.938272 M, M=2.435×10¹⁸, G=1555850, H²=G⁴/(3M²), target source T=2.0071×10⁻¹⁵ and tree magnitude .052662 H². The scalar field and clocks use the supplied metric.

## Change two masses without changing the cold spectrum

For each U pair of mass M_U=300 TeV and Q pair of mass M_Q=45 TeV, replace the diagonal matrix in the Dirac mass term by

    B_i = [[ y_i Φ,  h_i ],[ −h_i, y_i Φ* ]],  y_i²=(M_i²−h_i²)/f²,
    B_i† B_i = s_i² I,      det B_i=s_i²=h_i²+y_i²|Φ|².

Take 0<h_i≤M_i. Charges (0,+1) on the two left fields and (−1,0) on the conjugates suffice. Opposite winding is essential. Gauge representations coincide within a block. The equal coefficients and antisymmetric bare entries are extra texture assumptions. The unpaired D at 45 TeV remains linear, y_D=M_D/f. L is unchanged. The model pays two continuous parameters and correlations. A singlet odd-state splitting, SM mixing widths, and a mechanism protecting this texture are absent.

At the vacuum the inherited step gauge flow is unchanged. Its sensitivity to ignored Yukawa effects remains. The phase of each pair determinant vanishes for every Φ, leaving the color winding one and E/N=8/3. With the same cold matching the 52.32 μm force and photon target are unchanged. The log mass derivative of each paired state instead falls from 1 to 1−h_i²/M_i². The physical discrimination would require resolving this change, or testing the plasma free energy near the restored point. The examples below have changes below 4×10⁻¹¹. The phase rotation isolating s_i is nonanomalous for fixed background. For a time-varying field it generates derivative couplings. The following test assumes equilibration.

## Stable angles alone do not guarantee a forward slope

On the negative ray define d=y_D|X|. At fixed X, work in the rotated basis with six positive masses s_j and D mass −d. Assume a leading condensate Σ and anomalous energy χ_A(1−cos arg det W) for unitary W, θ_QCD=0. Define b=χ_A/Σ. The identity minimizes the energy whenever

    d C < 1,         C=2/s_U + 4/s_Q + 1/b.

For given eigenphases the diagonal of W is a doubly stochastic average of their exponentials. Extremizing the linear mass term permits a permutation, so diagonal tests suffice. The sine addition inequality bounds |sin(θ_D/2)| by the sum of |sin(θ_j/2)| and |sin(arg det W/2)|. Weighted Cauchy then bounds the D energy gain by d C times the total positive cost. Conversely d C>1 gives a negative quadratic direction by distributing the compensating angles inversely with their weights. Equality is marginal. Locking the anomalous phase sends b to infinity.

On this stable branch, at Y=0,

    V_ch=−Σ(y_D X+2s_U+4s_Q),
    −∂_X V_ch/(Σ y_D)=1+X (2 y_U²/s_U + 4 y_Q²/s_Q)/y_D.

Take h_U=h_Q=.9 keV and b=Λ₇=10.479 keV. At |X|=.002 the load d C=.391. An upper bound d(6/h_U+1/b)<1 covers the whole interval. All paired masses are below .1Λ₇. The normalized force is **−4.645** at X=−.002, and −2.048 and −.551 at the study's negative half and quarter points. It becomes positive only between X=−.0004 and −.0003. The sum of the paired masses increases on either side of the origin, overcoming D. Even at the most generous Λ₇ in the parent box, s_i≤.1Λ₇≤1.722 keV is incompatible with the required maximum s_i>5.475 keV at |X|=.002 on this branch.

With Σ=Λ₇³ the central source at zero is only .0000171 times T. Raising Σ to T/y_D at fixed b gives negative curvature magnitudes 18.72 H² along X and 19.95 H² along Y. The second includes the additional Σ y_D² C from minimizing the quadratic angular energy in the presence of the linear θ_D Y term. The source cannot be scaled independently of these costs in this toy.

## Decouple the pairs instead

For separated heavy thresholds, use the parent's one-loop matching with six flavor gaps, the same SM thresholds, and a one-flavor ansatz Σ=K Λ₁³ with 0<K≤10. Then

    Λ₁³¹=Λ₇¹⁹ h_U⁴ h_Q⁸,    h_g=(h_U h_Q²)^(1/3),
    h_g ≥ [(T/(K y_D))^(31/3) / Λ₇¹⁹]^(1/12).

The inequality requires the origin slope at least T. It assumes the SM Higgs is broken. The optimized examples have Λ₁ below all three light SM thresholds. For the remaining singlet mode use χ_A=Λ₁⁴ as a toy anomalous stiffness. At |X|=.002 its load T|X|/χ_A is below .0032 in both examples. The effective angular response at the origin is −T²/χ_A. Stability is conditional on this input. The toy recovers the D drive locally. Higher mass terms, the dependence of the vacuum energy on thresholds and departures from equilibrium have not been matched.

As in the [parent scale test](../../LAW-0264/spectral.md), isolate the explicit one-loop derivative of the X curvature per ln μ² at fixed renormalized inputs. With B₀=16π² the two blocks give

    U = 12[2 y_U² h_U² + 4 y_Q² h_Q²]/(B₀ H²).
    U ≥ 72 c [(M_U M_Q²)^(1/3) h_g/f]²/(B₀ H²)

when both y_i²≥c M_i²/f². This is weighted AM–GM. Use M_U h_U=M_Q h_Q to approach equality at small h_i. The color factor is three, the Q multiplicity includes its two weak components.

| Case | Λ₁ keV | h_U MeV | h_Q MeV | U | Lower bound for c=.5 |
|---|---:|---:|---:|---:|---:|
| Central Λ₇ and K=1 | 407.00 | 37.727 | 251.515 | 77.60 | 38.80 |
| Upper Λ₇=17.219 keV and K=10 | 188.91 | 2.366 | 15.775 | .3053 | .1526 |

The optimistic point survives a tolerance H² while failing the .052662 H² test. At c=.99 reaching the latter requires K≥27.58 even at the upper threshold box. As an exploratory partial-decoupling check, integrating out just n=2 U or n=4 Q flavors gives Λ_light^(19+2n)=Λ₇¹⁹ h^(2n). If the other pair is gapped but retained in the chiral potential it has zero first derivative at X=0. The identical D target then costs U>2.47×10⁶ or U>1.27 respectively at c=.5. A genuinely gapless second block, or an intermediate strongly coupled threshold, needs different dynamics.

The loophole h_i²>M_i²/2 suppresses y_i. In this case isolate just the two scalar insertions on D in the parent mixed color diagram with n spectators. Hold Yukawas fixed, change s=h_i² by ±1%, and allow a common affine subtraction across three samples. The residual in H² units is at least

    V = 192 (2 g₃⁴) y_D² n s [(1+r)ln(1+r)+(1−r)ln(1−r)]/(4 B₀³ H²).

At g₃=.797, r=.01 this exceeds 10,718 even for Q. This diagnostic varies the cold mass between samples. It excludes a shared affine fit for that isolated insertion only. A retuned theory, other insertions and additional particles could compensate it.

## Explicit breaking control

Give every colored mass the real offset δ=.003 by using M_i(Φ+δ)/(f+δ) or its conjugate. On the real segment |X|≤.002 every mass is positive and the leading chiral force points forward. At the central Λ₇ the largest shifted mass remains below .1Λ₇ on that segment. The slope still needs its missing normalization. This control cannot cover the full interval to X=−.004. At the cold radius the determinant phase derivative becomes f/(f+δ). The isolated one-loop log derivative of the angular curvature at θ=0 has magnitude

    12 (2M_U⁴+5M_Q⁴) f δ / [B₀ (f+δ)²] = 7.53×10¹³ χ_QCD

for χ_QCD=(.0755 GeV)⁴. A real offset gives no angular tadpole at zero, yet preserving the cold range now needs matching of this large curvature. The initial exploratory expectation above 10¹⁸ χ was too high. The script checks the corrected value.

**Evidence.** Arb encloses the expressions in the stated models. Z3 checks seven reduced exclusions and one witness, including column norms, the force sign, angular quadratic comparison, weighted AM–GM and the disjunction of cost bounds. The group minimization, decoupling formulas and loop reduction are analytical. The units, expansion, χ_A and hierarchy are supplied. A metric twin can reproduce the same records. A nonperturbative determination of the vacuum energy and its derivatives across the paired threshold could overturn the heavy-regime estimate.
