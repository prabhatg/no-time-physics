# Simultaneous equality certificate for T13

At the fixed external gate 16 ℏ/J, define three receiver observables on each unitary route. Let m be the probability of occupying the 32-site chain, s=−2 Im D[A,S] its unnormalized signed A quadrature, and n=D[A,A] its A population before conditioning. Each is a real expectation value of a Hermitian operator of norm one in the full position plus internal-state space. The certificate seeks a zero of the three-vector F=(m₁−m₂, s₁−s₂, n₁−n₂). At a zero with positive mass the accepted ensembles have identical triples (Q_A,p_A,m)=(s/m,n/m,m). The root need not have a prescribed common numeric triple.

## Certified result

A root exists with R1.a, R1.b, and R2.a inside ±10⁻¹⁴ of the locked settings. R1.c, R2.b, and R2.c have exactly their locked values. The Newton displacement at the center is at most 2.513×10⁻¹⁵ and the contraction factor is below 9.038×10⁻⁹. The common acceptance is about 0.728295346546, the common signed Q_A about 0.419071530729, and the common p_A about 0.170575783587.

| Route | Conditional B reading throughout the certified box | Signed B numerator per launch throughout the box |
|---|---:|---:|
| R1, AB. / BA. | [0.2510399113795, 0.2510399113818] | [0.1828311992551, 0.1828311992565] |
| R2, .AB / B.A | [0.2966007163602, 0.2966007163615] | [0.2160129215074, 0.2160129215082] |

The exact rational calculations give lower bounds of **0.04556080497856447744** on conditional B separation and **0.03318172225103071930** on unconditioned signed B separation. Every predictor of the form f(Q_A,p_A,m) has absolute error of at least **0.02278040248928223872** on at least one of the two routes at the exact root. The lock used has SHA-256 `b31f6511a57bc51f9be7da543fcd375ae2573462aa9ccb02e9bfefa4258a383e`.

## Model and exact state error

The independent [propagator](propagate.py) constructs the closed Hamiltonian in [the protocol](../T13_protocol.md). Its adjustable terms are −a,−b,−c on the launch–first-upper, launch–first-lower, and last-upper–reunion bonds. Each bond is symmetric and identical on all three internal states. Its derivative operator therefore has Euclidean norm one. The two arms contain three sites each, and the chain attaches to the reunion by a unit bond. Launch in S on the entrance site. The constraints retain fixed geometry, contact labels, source/receiver roles, chain length and readout gate.

Every decimal in the [A-only lock](../locked.csv) is interpreted as an exact rational. For each rational bond setting the state is propagated for 16 unit steps by a degree-48 Taylor action. When d clears the Hamiltonian denominator, repeated integer applications of −idH form the term numerators with denominator dⁿ n!. The polynomial is evaluated over the integers and each real/imaginary component is rounded once per step to the dyadic grid of spacing 2⁻¹¹². If h bounds the maximum absolute row sum of H, the integral remainder with unitary propagator bounds the one-step operator error by τ=h⁴⁹/49!. The Euclidean rounding error is at most D·2⁻¹¹² for state dimension D. Starting from unit norm, the state error after k steps is at most k(2τ+D·2⁻¹¹²) whenever that bound for k=16 is below 1. Induction keeps every computed vector's norm below 2. A state error e gives expectation error at most (2+e)e for each receiver observable.

## Proving a zero in three physical controls

Six distinct controls are available, three on each route. The verifier first uses only m, s, and n. For a single control i, Duhamel's identity gives ‖∂ᵢψ‖≤t. Differentiating again gives two time-ordered integrals with total simplex area t², so ‖∂ⱼ∂ᵢψ‖≤t². For a norm-one observable, the two single-state second-derivative terms and two mixed first-derivative terms together give |∂ⱼ∂ᵢ〈O〉|≤4t²=1024. Cross-route derivatives vanish because the route evaluations are independent.

At the rational center, estimate each column of F's derivative by a symmetric secant of step h=10⁻¹². The mean of the derivative over [−h,h] differs from its center by at most 1024h/2. Add the two propagated endpoint expectation uncertainties divided by 2h. The sign of route 2's column is reversed in F. All secants, inverses and bounds in [the verifier](certify.py) are rational.

Invert each nonsingular three-column secant matrix over the rationals. Choose the one whose inverse C has the smallest maximum absolute row sum. Freeze the three other controls at their lock values. On the selected three-dimensional box of equal radius r, bound each active column's derivative error by its central secant error plus 1024 times the sum of the radii of the free controls on **its own** route. Let q be ‖C‖∞ times the sum of those three column-error bounds. Because C times the selected central secant matrix equals I, this bounds ‖I−C DF(x)‖∞ everywhere in the box. Evaluate η≥‖C F(center)‖∞ including both routes' propagation error. Choose the first radius among 10⁻²⁴,…,10⁻² satisfying q<1 and η+qr<r.

The Newton map x↦x−C F(x) then maps the closed box into itself and contracts distances by at most q. Banach's fixed point theorem gives one root of F in this box with the other three controls held fixed. C is invertible by exact rational elimination. This establishes local existence and uniqueness in that slice of parameter space. The argument permits additional solutions elsewhere. The certificate also verifies the protocol's guard bounds for the entire box.

## Bounding the held-out B reading

Once the A-only box and proof of existence are fixed, compute B's raw signed numerator at the center. Unitarity bounds state variation throughout the box by t times the sum of the free-control radii for that route. Add the propagated state error, enclose each raw observable with the norm-one error bound, and divide by the positive acceptance interval with sign-aware interval arithmetic. The rows of [bounds.csv](bounds.csv) enclose each route's m and conditional A/B observables everywhere in its box. Positive separation of the B intervals applies to the exact root in particular. Half this separation lower-bounds the worst absolute error of every single-valued prediction B(Q_A,p_A,m) on the two routes. A complete three-outcome analyzer distribution contains further information beyond the matched triple.

## Replay

From this directory run the following with Python 3. No third-party packages are required. [Contraction, inclusion and gap](contraction.csv) · [Controls and box](boxes.csv) · [Secant diagnostics](center_jacobian.csv)

```sh
mkdir -p /tmp/T13-certificate
PYTHONDONTWRITEBYTECODE=1 python certify.py --out /tmp/T13-certificate
for name in bounds.csv boxes.csv contraction.csv center_jacobian.csv; do cmp "$name" "/tmp/T13-certificate/$name"; done
```

The local existence argument uses a preconditioned contraction. The specific rational residuals, derivative enclosures, box and finite-receiver dynamics are given above. For background on interval methods for nonlinear equations, see [Schwandt (1985)](https://doi.org/10.1137/0722048).
