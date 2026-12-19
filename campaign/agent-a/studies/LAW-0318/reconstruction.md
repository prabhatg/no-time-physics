# Predicting a source spectrum from a neutral state

## One constrained graph

Orient a finite spatial graph, with incidence B positive at each tail and negative at its head. Given integer link flux E and external charge vector s of sum zero, dynamical integer charge is $n=BE-s$. The companion charged rotor at a vertex makes an open shift of the electric field physical by changing the two end charges. Eliminate n only after imposing Gauss. In units $e=\hbar=1$ take

$$H_s(E)=\tfrac12 E^T wE + m\|BE-s\|^2 + K.$$

Here w is positive diagonal and m positive. K is a bounded real even translation convolution independent of s. The numerical example uses −t times each unit shift and its inverse, plus −g times the fundamental cycle shift and its inverse. $t=.5,g=.4$; g in this document is a loop coefficient. Integer-charge rotors do not have the binary occupancy constraint of [staggered matter](cuts.md). All energies below are deterministic, in the model's energy unit, with no sampling uncertainty.

## The matrix identity

Write $T_P\psi(E)=\psi(E-P)$, with $\psi$ the normalized real even ground state of $H_0$ and energy $E_0$. Define $G_{PQ}=\langle T_P\psi,T_Q\psi\rangle$, $d_P=(P,BP-s)$, and use metric $M=\mathrm{diag}(w,2m I)$. Then

$$\boxed{\langle T_P\psi,(H_s-E_0)T_Q\psi\rangle = \tfrac12 (d_P^T M d_Q)G_{PQ}.}$$

**Analytical derivation with Lean-checked algebra.** The K term commutes through the shift. Use the neutral eigenvalue equation at E−Q. With $X=(E,BE-s)$, the remaining multiplier is $[\|X\|_M^2-\|X-d_Q\|_M^2]/2$. Pair E with P+Q−E. The wavefunction product is unchanged, while X goes to $d_P+d_Q-X$. The two multipliers sum to $d_P^TMd_Q$. [Bridge.vector_pair and Bridge.infinite_entry](Bridge.lean) prove the vector and summation steps for an equivalence and summable entries. [Gram.matrix](Gram.lean) proves the finite reflected sum. The eigenvalue equation, common domain, positivity and spectral limit are analytical. The confining quadratic diagonal plus bounded K gives the required second moments and convergence by Cauchy–Schwarz. An arbitrary phase, one-sided boundary or projection to a finite flux box can spoil the cancellation.

Equivalently, on the compact angle torus a shift multiplies by a character. For the finite harmonics used here the neutral Hamiltonian is uniformly elliptic with smooth real potential. Its real ground amplitude f is smooth and strictly positive by the ground-state positivity principle. Both f and 1/f are bounded with bounded first derivatives. Multiplication by f therefore maps the dense trigonometric polynomials to a form-dense family in the first Sobolev space. Distinct translates are linearly independent, since a finite sum of different characters vanishing times f must vanish identically. Thus the generalized Ritz problems $Ac=\lambda Gc$ converge to **all** charged levels relative to the same vacuum energy. Each ordered level is bounded above for an exact finite Gram set. A difference of levels need not be an upper bound. The complete-data statement also applies with less regular K if this positive multiplier property is verified. No continuum gauge theory limit is used.

## Two arms and the hidden cost of locality

Two disjoint links run from x to y. Each has cost R, $s=(1,-1)$, and the neutral energy is measured separately at each R. The trial shifts $0,e_1,e_2$ screen with matter or run unit flux down an arm. The energy matrix is diagonal with entries $2m,R/2,R/2$. These are competing physical branches. The Gram matrix is not diagonal. Put $S=G_{0,e_1}=G_{0,e_2}$, $V=G_{e_1,e_2}$. The even-sector equation is

$$(2m-U)\,[R/2-(1+V)U] - 2 S^2 U^2=0.$$

For nonnegative overlaps the smaller root bounds the source energy from above. Ignoring the screened state gives $U\le R/[2(1+V)]$. The simple bare estimate is $\min(2m,R/2)$. These predictions require a mixed charge and field measurement S and a loop measurement V, not just the probabilities of flux configurations.

[Direct solver and assembly](spectra.py) · [Full table](spectra.log) · [Exact intervals](certificate.log)

| m | R | Direct U | Three shifts | Radius four | Mean sum of fields |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | .251962 | .288766 | .254622 | .92954 |
| 1 | 3 | .899722 | .955845 | .900136 | .77884 |
| 1 | 5 | 1.471793 | 1.518263 | 1.471844 | .48577 |
| 1 | 9 | 1.887127 | 1.908345 | 1.887128 | .08819 |
| 2 | 1 | .274289 | .305552 | .277716 | .98338 |
| 2 | 7 | 2.770912 | 2.800925 | 2.770951 | .77113 |
| 2 | 9 | 3.395933 | 3.422723 | 3.395944 | .47904 |
| 2 | 11 | 3.714988 | 3.737133 | 3.714990 | .20402 |

The 12 tests cover all odd R through 11. U is the difference between ground energies. The first gap is the separation between the two lowest levels with sources. The mean field crosses half in the forecast 3–5 and 7–9 cost intervals. These are finite resolution brackets. The primary three-state maximum error .056123 passes .10. Radius four misses .001 at worst .003427, while the gap error .008921 passes .01. Exploratory radius five brings the U error to .000872 and radius eight to .000057. The source-free wavefunction was recomputed at each cost. This tests transfer across source sectors, not extrapolation from one R.

The cutoff check increases each absolute electric bound from 6 to 10, with changes below 5×10⁻¹³ in U, gap and summed field. On a four-edge ring at m=.7 and unit costs, U is .365069 for adjacent and .503643 for opposite sources. Radius three predicts .375357 and .522894. Cutoffs 3 to 4 shift U by at most .000015. Matrix discrepancies on basis radius one are below the neutral residual in a larger box plus 1e−9. These are numerical estimates.

**Correction.** [Pilot](pilot.log) ARPACK skipped an isolated zero in the diagonal zero-hopping vacuum, yielding an impossible −1.5. The [revised run](spectra.log) uses dense diagonalization on the two arms and explicit sorted diagonal entries when hops vanish. U is +1.5. At nonzero hopping the four lowest dense and sparse levels agree within 1e−8. Reversing the sign of the unit hops at R=3 leaves U invariant. The pilot is archived for diagnosis and excluded from scored replay.

**Exact independent check.** [Rational inertia](certificate.py) on five selected cases brackets the infinite two-arm operator, including the worst radius-four miss. In a box of radius N, every omitted configuration has diagonal at least $R(N+1)^2/2$. The sum of absolute hopping weights is 2.8. For test energy x let $b=R(N+1)^2/2-2.8-x>0$. Eliminating the exterior subtracts a positive matrix bounded above by $2.8^2/b$ times the boundary projector. This follows by completing the square and the norm bound. Count negative pivots of the finite block with and without that subtraction to bracket the number of eigenvalues below x. Nonzero pivots tested, all arithmetic rational. At m=1,R=5 this gives $1.4717930\le U\le1.4717936$ and $1.4969671\le\mathrm{gap}\le1.4969677$. The certificate covers levels, not the accuracy of sampled overlaps.

## When two neutral readings suffice

**Analytical.** Suppose two candidate hopping functions are linear combinations of the same prescribed finite set of real harmonics. Assume the same charging law. If every corresponding neutral expectation agrees, the Rayleigh upper bounds obtained by exchanging the two ground states sum to equality. Both ground states minimize both operators. For a common positive ground amplitude f the difference potential satisfies $(K_1-K_2)f=(E_1-E_2)f$ in the angle representation. Thus only a constant can differ. This is a variational argument of Hohenberg–Kohn type. [Gram.uniqueness](Gram.lean) checks the scalar equality step. No general conditioning guarantee follows.

**Exploratory numerical inversion.** [Inverse code](inverse.py) uses exchange symmetry and only S,V at each R,m, the known electric diagonal and the known two types of hopping. Starting from .22,.20, numerical inversion recovers .5,.4 and predicts both charged readings to within 4×10⁻¹³ on the same reference discretization. Rounding the neutral inputs to .001 gives maximum errors .000643 for U and .004874 for the gap. No energy miss above .001 in these 12 cases. This is a model identification test, not a blind laboratory measurement. See [all coefficients and residuals](inverse.log).

**Adversarial alternative.** Let the apparatus modify only charged-sector hopping. At R=5,m=1 the exact same neutral inputs allow U of 2.26936, 1.47179 or .42140 for charged t=0,.5 or 1. This adds a source-sensitive parameter. A source-only constant can shift all static energies without changing any neutral observation. The common Hamiltonian is a testable premise.

## Why arbitrary finite observations do not fix an unrestricted Hamiltonian

The independent mathematical review supplied this stronger rival. On one edge take w=4,m=1 and unit external charges. The charged quadratic is $4(E-1/2)^2+1$. On the angle circle use normalized integration and take a positive amplitude
$$f(\theta)=\sum_{n\in\mathbb Z}2^{-|n|}e^{in\theta}+\sum_{j=0}^2 a_j\cos((5+6j)\theta).$$
With potential $K=4 f''/f$ this is the neutral ground state at energy zero. Rotate $(1,1,1)/9$ about $(1,2^{-6},2^{-12})$ by rational Rodrigues parameters 2/5 and 1/10000 as in [rivals.py](rivals.py). Both coefficient triples are positive. The two invariants are their squared norms and dot products with the rotation axis. The monitored coefficients of $f^2$ through harmonic 4 depend only on those invariants since the high modes are spaced by six. The normalized overlap data agree exactly. For a longer finite band, choose the first odd mode and the even spacing both above the band, and use sufficiently small rotations.

The minima δ occur at π and equal $1/3-\sum a_j$. Writing a trial as f times a periodic function q, integration by parts gives charged excess over one as the infimum of $4\int f^2 |q'-i q/2|^2 /\int f^2 |q|^2$. The lower bound is $(\min f/\max f)^2$ by Fourier expansion. The first state gives excess above .000324. For the second, choose a pure phase with derivative $1/2-1/(2 f^2\langle f^{-2}\rangle)$. This yields excess at most $1/(\langle f^2\rangle\langle f^{-2}\rangle)$. Since $|f''|<128$, on a radius $\sqrt\delta/8$ about π the amplitude is at most 2δ. The excess is below $128\delta^{3/2}<5\times10^{-11}$. [Rational checks](rivals.log) cover rotations and endpoint inequalities. The integral argument is analytical. Both potentials are bounded individually, but they lack the common short-range restriction of the successful inversion.
