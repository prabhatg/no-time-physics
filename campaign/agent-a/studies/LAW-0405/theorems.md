# Which hypotheses force a common conversion?

Use angular wave number k and angular frequency ω. Write changes in momentum and energy as $dp=\kappa_p\,dk$ and $dE=\kappa_E\,d\omega$ along calibrated branches. Both coefficients have dimensions of action. The question concerns their ratio, independent of the action unit. Assume calibrated, unwrapped measurements. Calling the wave generator energy, or already taking $\Delta p=\hbar q$ and $E=\hbar\omega$ with the same constant, would settle the question by definition.

[Formal identities](Work.lean) · [Z3 controls](controls.py) · [Finite contact calculation](exchange.py) · [Results](exchange.log)

## 1. What exchange conservation actually forces

Let the rows of A be the signed wave-number changes across n ports for all admitted local exchanges in one direction. Require separately that they sum to zero and that a mechanical balance establishes $A\kappa_p=0$. Allow positive, port-dependent conversions that are constant across these settings. Then all such conversions coincide **if and only if** rank A is n−1. The constant vector is in the kernel. A second independent vector can be added to a positive constant with sufficiently small amplitude to give a positive, nonconstant solution. The same argument applies to the frequency-transfer matrix and energy conversion. An open port adds a column or an unknown residual. Graph connectivity alone suffices only for independently accessible pair transfers or an equivalent spanning set.

For centred errors on the full-rank contrast subspace with a fixed matrix,

$$
\|\kappa-\bar\kappa{\bf1}\|_2\le\|A\kappa\|_2/\sigma_{\min}^{+}(A).
$$

This follows by expanding in right singular vectors. It requires rank n−1 to bound the whole contrast. A noisy design matrix incurs a further term bounded by $\|\delta A\|\,\|\kappa\|$. Normalize and whiten actual rows in common units before treating this as a precision forecast. For the two transfers below and an added first-pair row scaled by ε, the inverse singular value grows from 2.84 at ε=1 to 224 at .01 and 2236 at .001. A very weak exchange can fix exact rank while giving poor transfer. This extends the finite-precision caution of [0104](../LAW-0104/README.md).

## 2. A local stationary counterexample with real transfers

This exploratory finite model implements the failed-rank alternative with nonzero dynamics. It tests sufficiency of the balance axioms only. Consider a single interaction cell with four distinguishable modes numbered 0–3, two quanta total, ten occupation states. Mode labels can represent internal ports. All quanta have the same bare phase frequency and translation label, each one in its own units. Reversible conversion moves are

$$
(1,-2,1,0),\qquad(0,1,-2,1).
$$

Let B be the symmetric adjacency matrix of the allowed moves, D the diagonal occupation cost with weights (1,2,3,4), I the identity and g=1/5. Take

$$
K=2I,\quad G=2I+gB,\quad P=D,\quad H=2D-2I+gB .
$$

K and G generate spatial phase and time evolution respectively in this sector. P and H are independent conserved labels offered as mechanical momentum and energy. G generates $e^{-itG}$. Each move preserves D. Thus G commutes with P, K and H, and H and G are positive definite. This is an autonomous finite Hilbert-space model with all modes at the same cell and no pump needed during the exchange. From occupation (0,2,0,0) the probability of (1,0,1,0) is $\sin^2(gt)$ by the isolated two-state block. It reaches one at π/(2g). Total energy, assigned momentum and packet count remain constant. Both assignments agree on the first mode. The other bare energy weights are (3,5,7) and the other momentum weights (2,3,4).

The interaction energy is explicitly included. The model has an extra conserved population moment and a trivial common translation in the chosen sector. Offsets proportional to that moment are invisible within its eigenspace. It is **not** a moving relativistic atom or a fully realized violation of the action law. It explains why even exact transfer data under incomplete exchanges cannot establish that law.

Now require the extra reversible conversion (1,−1,0,0), keeping the same diagonals and adding g times its adjacency to both H and G. It preserves the wave label. The old assignment fails with maximum absolute commutator entries 1/5 for P and 2/5 for H. The uniform assignment survives. The two original constraints imply affine weights, and the new independent row forces zero slope. The extra channel must itself be physically available without external compensation. No claim of a blind measurement.

## 3. One energy scale and one momentum scale still need a link

In a reference frame with $c=1$, assume increments $(\omega,k)$ and $(E,p)$ both transform as Lorentz vectors with identical boosts. Require the **same diagonal coefficients** before and after the boost. Equating the energy rows and cancelling the common gamma gives

$$
\kappa_E(\omega-u k)=\kappa_E\omega-u\kappa_p k.
$$

For $uk\ne0$ this forces equality. If k vanishes use the momentum row with nonzero $u\omega$. In physical units compare $(\omega/c,k)$ and $(E/c,p)$. The exchange theorem propagates equality across species only for a sufficiently connected set of transfers. In fact one full-rank exchange matrix suffices if the boost comparison applies to each port. Collinear nonzero transfers, an independently shared spacetime standard, an absence of extra vectors in the conversion and componentwise linear response are substantive assumptions.

This is a scoped rederivation. See [Logiurato](https://arxiv.org/abs/1208.0119) on relativity and proportionality, [Llanes-Estrada](https://arxiv.org/abs/1312.3566) on universality between particles, and [0130](../LAW-0130/README.md) for the earlier extra centre-of-energy premise. A preferred medium allows the explicitly covariant alternative in [the independent physical review](support.md). No new spacetime symmetry has been derived.

## 4. Does the original proposed test observe the link?

For an atom, a light recoil channel, a support and a pump, retain every q-dependent energy in the measured branch. If momenta obey $p_j(q)=p_{j0}+\xi_j\kappa_p q$ and velocities are mechanically calibrated $v_j=dE_j/dp_j$, then
$$
\Delta\omega=\frac{\kappa_p}{\kappa_E}\int_{q_1}^{q_2}\sum_j \xi_j v_j\,dq+\frac{\Delta E_{\rm other}}{\kappa_E}.
$$
Here q is an **external** signed angular transfer label, and ω is the measured excitation cost. A source gap paying for the final kinetic cost belongs on the left only once. The phase of the entire stationary on-shell process provides no such cost. Internal energies, pump work, light and binding contributions must be included once according to the measured branch. Variable transfer slopes require their actual derivatives inside the integral. A common velocity shift cancels when $\sum_j\xi_j=0$.

[Finite recoil partner](support.md) gives a complete local two-body example with an internal source. Omitting its motion changes the result by m/M despite exactly universal action. The independent [metrology audit](metrology.md) identifies a different problem. If q is the same wave packet's actual phase gradient and the velocity is its group velocity, integration returns one identically. A measurement of v obtained by differentiating those same phases provides no mechanical comparison. A complete answer needs an independently read mechanical exchange, e.g. calibrated impulse on the emitter and support with the outgoing radiation included. No full atom–field–laboratory dynamics with independent mechanical transducers was established here.

**Finite samples.** Simpson integration of an illustrative branch $F(q)=q^2/2+.01q^6$ on [1,2] uses $v=F'$. The endpoint trapezoid gives 71/83 for the ratio. Composite Simpson errors at 64, 128 and 256 panels are −1.679, −.105 and −.00656 ppb. These are deterministic quadrature checks, not attainable instrument errors. To defeat any finite list of sampled velocities, add a small multiple of $\prod_i(q-q_i)^2$ to v between the first and last endpoint. It agrees at every node, changes the integral and preserves strict monotonicity for small enough amplitude on a compact interval. At nodes 1, 1.5, 2 and amplitude .01 the change is 1/84000. A compensating action ratio matches the endpoint frequency difference. Continuous phase tracking, extra independent data or a justified derivative bound are essential. If frequencies are measured on every subinterval, choose a smooth bump inside each with integrals proportional to the old increments.

**Proof boundary.** Lean covers scalar exchange, affine and third-row implications, the nonzero-k boost case, kinetic finite difference, scaling freedom, a bridge, recoil correction, crossed interaction, kinetic gauge invariance, trapezoid for affine velocity and an offset identity. The general rank proof, chain rule and analytic wave-packet argument are on paper. Z3 verifies finite polynomial negations and exhibits allowed counterexamples. SymPy checks the ten-state matrices. The physical applicability of those premises is not a solver conclusion.
