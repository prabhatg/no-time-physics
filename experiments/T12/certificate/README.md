# Exact crossing certificate for T12

This verifier reads the two previously selected hopping intervals from [the A-only lock](../locked.csv). It neither chooses the arm families nor searches for a B separation. It encloses the exact continuous-time finite-unitary prediction at the externally supplied gate t=16 ℏ/J. The receiver is the entire attached open chain of 32 sites. The rest calibration and the selection algorithm are documented in [the frozen experiment](../T12_protocol.md).

## Certified readings

Each route has an exact root of Q_A(v)=1/5 inside its original A-only bisection bracket. At both roots R2 gives a larger conditional B reading than R1. The following shorter intervals round outward.

| Route | Acceptance throughout the bracket | Conditional Q_B throughout the bracket |
|---|---:|---:|
| R1, A.B / AB. | [0.36371669250, 0.36371669260] | [0.44305346694, 0.44305346732] |
| R2, A.B / .BA | [0.77134714205, 0.77134714215] | [0.47168106029, 0.47168106047] |

The full enclosures give a difference of at least **0.028627592974049677**. Any single-valued B(Q_A) assigns one number to 1/5. By the triangle inequality, its absolute error on at least one route is at least half the separation, **0.0143137964870248385**. This statement permits arbitrarily steep and discontinuous candidate functions. It follows from the exact equality of their arguments. The selected route lock has SHA-256 `f74e0fc33660182d8a984006218da040427e96425ff60fee6c66f3c66ff58d4c`.

## Replay

From this directory run the command below with Python 3. It needs only the standard library. The output can be compared byte for byte with [bounds.csv](bounds.csv).

```sh
python certify.py --out /tmp/T12-bounds.csv
cmp bounds.csv /tmp/T12-bounds.csv
```

The interval endpoints are the exact rational values of the decimal strings in the lock. Every integer, sign check, bound and outward decimal rounding in [the calculation](certify.py) is exact, including the propagation error estimates.

## Unitary propagation

The verifier independently constructs the dimensionless Hermitian Hamiltonian on position and the internal states S, A, B. The signed hopping equals −1 except at the upper launch edge where it equals −v. An A or B site has a real on-site exchange of +2/3 or +1 respectively. The open chain is attached by a hopping of −1 with no sink. Start the carrier at the entrance in S.

Propagate for 16 unit steps using the Taylor polynomial of degree 48 for exp(−iH). For a Hermitian H, the integral remainder and unitarity of exp(−isH) bound its operator-norm error per step by τ = h⁴⁹/49!, with h the maximum absolute row sum of H. The Euclidean operator norm of a Hermitian matrix is bounded by this row sum. The step is a unit of ℏ/J.

The step polynomial is evaluated by integer matrix-vector products. If d clears the rational denominator of H, its nth term numerator obeys Tₙ = (−i d H)Tₙ₋₁, and its partial sum numerator obeys Sₙ = (nd)Sₙ₋₁ + Tₙ. The common denominator of the partial sum is dⁿ n!. The initial vector for each step lies on a dyadic grid of spacing 2⁻¹¹². Round its real and imaginary components to this grid once after evaluating the whole polynomial. In dimension D, the Euclidean rounding error is at most D·2⁻¹¹².

Let η denote that rounding bound. Starting from an exact unit vector, the drift after k steps is at most k(2τ + η) whenever 16(2τ + η)<1. To see this, each previously computed vector has norm below 2 by induction, so application of the polynomial instead of the true unitary contributes at most 2τ. The exact unitary preserves the preceding error. The code checks this inequality at every rational endpoint.

## Continuous crossing and normalized readout

For the exact state ψ and computed state y with ‖ψ−y‖≤e, any Hermitian observable O with ‖O‖≤1 satisfies

$$
|\langle\psi,O\psi\rangle-\langle y,Oy\rangle|\le(2+e)e.
$$

Use this for the receiver projector and for each phase observable on the chain. Each phase observable acts on its source–material two-level subspace with eigenvalues ±1. It gives the signed **unnormalized** numerator −2 Im D[j,S]. The receiver projector gives m=Tr D. Divide their sign-aware enclosures only after bounding m strictly away from zero. This treats the route-dependent conditioning denominator explicitly.

Changing v by Δv changes only a single symmetric bond replicated diagonally in the three internal levels, whose perturbation has operator norm |Δv|. The unitary Duhamel identity bounds the state change at the gate by 16|Δv|. Thus the left endpoint's state approximation encloses **every** state across the locked interval if its error is increased by 16(v_right−v_left). The verifier recomputes the acceptance and B intervals using this enlarged error. The positive acceptance preserves continuity of each conditional reading. The endpoint sign inequalities then prove an exact Q_A=1/5 crossing on each selected route by the intermediate value theorem. The B bounds hold for every such crossing on its interval. No uniqueness of a root is required.

The two readings use different analyzer settings on repeated preparations. This proof concerns the T12 simulated receiver at the supplied gate, the displayed signed A scalar and fixed Hamiltonian. It gives no identification of a traversal duration, microscopic event order, or common clock for other apparatuses.
