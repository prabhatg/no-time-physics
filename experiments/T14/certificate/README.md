# Four-observable finite-receiver equality certificate

The independent verifier seeks an exact equality at the T14 gate for two physically different arrangements of the A and B contact sites. Its four equations match the receiver acceptance m, the unnormalized signed source–A quadrature s_A=−2 Im D[A,S], the accepted A population numerator n_A=D[A,A], and the A-analyzer zero-outcome numerator n_B=D[B,B]. These are expectations of four Hermitian operators of norm one. There is no signed source–B observable in any of the four equations. The root's common values need not be prescribed.

## Result

The four simultaneous equations have an exact continuous solution within ±10⁻¹³ of the A-only route lock for controls R1.a, R1.b, R2.a, R2.c, with the remaining two controls fixed. The contraction factor is below 2.372×10⁻⁸. The common mass is about 0.74638, Q_A about +0.07657, p_A about 0.15825 and p_B about 0.24094.

| Route | Conditional Q_B throughout the box | Unconditioned signed B numerator throughout the box |
|---|---:|---:|
| R1, B.A / AB. | [0.3992476810433, 0.3992476810674] | [0.2979902085057, 0.2979902085186] |
| R2, .BA / A.B | [0.3811777798878, 0.3811777799116] | [0.2845032081582, 0.2845032081711] |

The certified gap lies between **0.0180699011317** and **0.0180699011795**, below the frozen threshold of 0.02. The secondary exact comparison is positive. Every prediction from the common S+A marginal plus m incurs worst-case absolute B error of at least **0.00903495056588**. The raw per-launch signed B difference exceeds **0.01348700033475**. The route lock's SHA-256 is `5603905ee71e7672adb4236d33fd91019bd8a9c510d9665d1f740955c4960e06`, and the separate A-only marginal lock's SHA-256 is `924a3ef67b97e1f3a1f33ca7924748f5b9860e5cd932888fd0e0691dbf8a17cc`. The frozen protocol has SHA-256 `8598f73082d472ed585536244233b2279a2af921f93141e157ccfeeaf72547c8`.

## Model and exact state error

The independent [propagator](propagate.py) constructs the closed Hamiltonian in [the protocol](../T14_protocol.md). Its adjustable terms are −a,−b,−c on the launch–first-upper, launch–first-lower, and last-upper–reunion bonds. Each bond is symmetric and identical on all three internal states. Its derivative operator therefore has Euclidean norm one. The two arms contain three sites each, and the chain attaches to the reunion by a unit bond. Launch in S on the entrance site. The constraints retain fixed geometry, contact labels, source/receiver roles, chain length and readout gate.

Every decimal in the [A-only lock](../locked.csv) is interpreted as an exact rational. For each rational bond setting the state is propagated for 16 unit steps by a degree-48 Taylor action. When d clears the Hamiltonian denominator, repeated integer applications of −idH form the term numerators with denominator dⁿ n!. The polynomial is evaluated over the integers and each real/imaginary component is rounded once per step to the dyadic grid of spacing 2⁻¹¹². If h bounds the maximum absolute row sum of H, the integral remainder with unitary propagator bounds the one-step operator error by τ=h⁴⁹/49!. The Euclidean rounding error is at most D·2⁻¹¹² for state dimension D. Starting from unit norm, the state error after k steps is at most k(2τ+D·2⁻¹¹²) whenever that bound for k=16 is below 1. Induction keeps every computed vector's norm below 2. A state error e gives expectation error at most (2+e)e for each receiver observable.

## Proving a zero in four physical controls

Six distinct controls are available, three on each route. The verifier first uses only m, s_A, n_A and n_B. For a single control i, Duhamel's identity gives ‖∂ᵢψ‖≤t. Differentiating again gives two time-ordered integrals with total simplex area t², so ‖∂ⱼ∂ᵢψ‖≤t². For a norm-one observable, the two single-state second-derivative terms and two mixed first-derivative terms together give |∂ⱼ∂ᵢ〈O〉|≤4t²=1024. Cross-route derivatives vanish because the route evaluations are independent.

At the rational center, estimate each column of F's derivative by a symmetric secant of step h=10⁻¹². The mean of the derivative over [−h,h] differs from its center by at most 1024h/2. Add the two propagated endpoint expectation uncertainties divided by 2h. The sign of route 2's column is reversed in F. All secants, inverses and bounds in [the verifier](certify.py) are rational.

Invert each nonsingular four-column secant matrix over the rationals. Choose the one whose inverse C has the smallest maximum absolute row sum. Freeze the two other controls at their lock values. On the selected four-dimensional box of equal radius r, bound each active column's derivative error by its central secant error plus 1024 times the sum of the radii of the free controls on **its own** route. Let q be ‖C‖∞ times the sum of those four column-error bounds. Because C times the selected central secant matrix equals I, this bounds ‖I−C DF(x)‖∞ everywhere in the box. Evaluate η≥‖C F(center)‖∞ including both routes' propagation error. Choose the first radius among 10⁻²⁴,…,10⁻² satisfying q<1 and η+qr<r.

The Newton map x↦x−C F(x) then maps the closed box into itself and contracts distances by at most q. Banach's fixed point theorem gives one root of F in this box with the other two controls held fixed. C is invertible by exact rational elimination. This establishes local existence and uniqueness in that slice of parameter space. The argument permits additional solutions elsewhere. The certificate also verifies the protocol's guard bounds for the entire box.

## Why all accepted source–A measurements agree

At positive acceptance define Q_A=s_A/m, p_A=n_A/m and p_B=n_B/m. The single-excitation preparation and conservation leave no joint S-and-A excitation. Tracing position and B removes all coherence between the S+A vacuum and its single-excitation sector. The vacuum probability is p_B. Real bipartite symmetry fixes the remaining unmeasured real S–A quadrature exactly. In the full position/internal graph the verifier assigns opposite colors to the endpoints of every nonzero Hamiltonian edge. At any site the S color is opposite that of both A and B. All allowed positive bond settings in the box retain this graph. With a real localized launch, even powers of H reach only the launch color and multiply real coefficients in exp(−itH); odd powers reach only the other color and multiply imaginary coefficients. Thus Re D[A,S]=0 at every gate, including after position is traced over the chain.

In the basis (vacuum, S-only, A-only, S-and-A), the exact accepted marginal is

$$
\rho_{SA}=\begin{pmatrix}
p_B&0&0&0\\
0&1-p_A-p_B&iQ_A/2&0\\
0&-iQ_A/2&p_A&0\\
0&0&0&0
\end{pmatrix}.
$$

All entries coincide at the root. Every measurement acting only on the two internal modes after selection therefore has identical probabilities, including all outcomes of both A analyzers. The all-launch readout that labels rejected trials with a failure flag also agrees: it has weight 1−m on failure and the same subnormalized accepted marginal mρ_SA. This argument allows unobserved states outside the chain to differ. Even the single B-mode population is common. A difference in the signed B quadrature measures a relation between S and B that these marginals do not record. [Enclosed marginal entries](marginal.csv)

## Bounding the signed B comparison

The signed B numerator is evaluated after root certification. The state-motion bound at a displacement inside the box is gate time times the sum of that route's variable radii. Combine it with the state-propagation error to enclose each numerator and m, divide by a strictly positive mass interval, and round every decimal outward. Separate bounds on unconditioned s_B and conditional Q_B appear in [the reading intervals](bounds.csv). Half any certified conditional gap bounds the worst error of every single-valued predictor using the common accepted S+A state and acceptance. The gate, Hamiltonian, postselection, preparation and analyzer sign are fixed.

## Distinguishability of the accepted states

Write D(ρ,σ)=‖ρ−σ‖₁/2 for trace distance. At the exact root the S+A states have distance zero. The S+B marginals agree on all populations and differ solely in an imaginary S–B coherence. Their distance equals |ΔQ_B|/2. The B analyzer on accepted trials has zero-outcome probability p_A on both routes and ± probabilities (1−p_A±Q_B)/2. Its classical total-variation distance also equals |ΔQ_B|/2, about **0.009034951**.

In the full three-level density difference at the root, all diagonal entries and the S–A pair vanish. S–B is purely imaginary and A–B purely real by bipartite parity. With X_AB=2 Re ρ[A,B], the three eigenvalues are 0 and ±√((ΔQ_B)²+(ΔX_AB)²)/2. The full internal-state trace distance is therefore about **0.0202122660**. This supplemental quantity answers a different measurement question from the frozen signed B threshold.

At the exact decimal lock, before moving to the certified equality root, the S+A trace distance is about **2.31569438925×10⁻¹⁵**. The [distance calculation](distance.py) evaluates the vacuum diagonal and the two eigenvalues of the remaining Hermitian two-by-two difference. For a propagated vector with error e and δ=(2+e)e, the unconditioned rank-one projector has trace-norm error at most δ. Chain projection and partial trace contract that norm on Hermitian inputs. Normalizing gives a trace-distance error at most δ/m_lower for each route. The two errors and outward rational square-root bounds enclose the exact decimal-lock value. [Distances by subsystem and measurement](distance.csv)

## Replay

From this directory, use Python 3 with the standard library. [Contraction and gap](contraction.csv) · [Root box](boxes.csv) · [Center secants](center_jacobian.csv) · [Frozen protocol](../T14_protocol.md)

```sh
mkdir -p /tmp/T14-certificate
PYTHONDONTWRITEBYTECODE=1 python certify.py --out /tmp/T14-certificate
for name in bounds.csv boxes.csv contraction.csv center_jacobian.csv marginal.csv distance.csv; do cmp "$name" "/tmp/T14-certificate/$name"; done
```
