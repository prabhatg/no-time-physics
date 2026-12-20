# A conserved current from two oriented diamonds

[Forecast](loop-plan.md) · [Independent evaluator](loop.js) · [Results](loop.log) · [Earlier links](../LAW-0345/charge.md) · [Review sequence](audit4.md)

A normalized doubled history can source a current even though its value on equal fields is one. The difference derivative has a causal response. Replacing that derivative by the gradient of a terminal observable would make an earlier assignment depend on a later input.

## The packet and the action

Use seven events. A source splits into two paths, they mix at event 3, and two further paths meet at event 6. Each path consists of two ordered edges. The initial packet occupies path 0 and has unit trace color state ρ. At the source, middle and sink apply the lossless mixer $H=2^{-1/2}\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)$ on paths. On each edge e use a unitary transport $U_e$ on color. The supplied equal arm labels tell the apparatus which channels meet. Disjoint arms commute as blocks under arbitrary scheduling before a merger. At a merger both inputs must be present.

Write M for the resulting isometry from the input color to both final paths and colors. The influence action near equal fields is

$$
 \Gamma=-i\log Z,\qquad Z=\mathrm{Tr}\left(M[U^+]\rho M[U^-]^\dagger\right).
$$

Use the branch of the logarithm continuous from zero action. For a Hermitian generator T at the tail of e, replace $U_e^\pm=U_e\exp(\pm i\epsilon T/2)$. Since the common evolution **after** e cancels by unitarity on the full output space,

$$
 Z[U,U]=1,\qquad
 \left.\partial_\epsilon\Gamma\right|_0
 =\mathrm{Tr}(T J_e),\qquad
 J_e=[M_{<e}\rho M_{<e}^\dagger]_{ee}.
$$

The prefix includes the mixer that launches e. The two half derivatives have the same sign after conjugation. Varying the common field along the diagonal would give zero. A single triangular determinant misses the current too. Distinguish this from a retarded elimination of a physical system with specified initial data.

A node rotation $R_x$ transforms a link $x\to y$ by $R_y U_e R_x^\dagger$. The mixers commute with the common color rotation at each vertex. Hence J transforms by conjugation at its tail, and

$$
 \sum_{e\,\mathrm{out}\ x}J_e=\sum_{e\,\mathrm{in}\ x} U_e J_e U_e^\dagger
$$

at each internal vertex. This follows by tracing over both path labels at the mixer, including interference in each separate output. The trace is conserved U(1) charge, the traceless part is SU(3) color current, and a common degenerate packet energy times the trace gives energy flux. All output probabilities sum to one. With the sink included the packet carries away all incident charge and energy. No work is assigned to a static degenerate mixer. A physical time-varying phase controller, free gauge field, reservoirs and their stress would require extra terms. Covariant matter-current conservation alone does not solve the field equation.

Run **node loop.js** with a modern JavaScript runtime. The recovered evaluator was tested with V8. It uses the color vectors before transport and finite differences on the full output overlap. The nine generators per edge span Hermitian matrices. At two noncommuting SU(3) rotations the 72 derivative comparisons, 45 interior conservation tests, frame covariance and equal trace check all passed at $10^{-8}$. Before an executor outage the original Python matrix test gave maximum error $3.41\times10^{-11}$ and internal divergence norm below $7\times10^{-17}$. Those specific residuals are historical diagnostics. Only the replacement threshold checks are replayed here.

## A falsifier using a late choice

For scalar upper arm phases φ and θ before the middle and final mixers, the middle upper current and final upper probability are

$$
 j=(1+\cos\phi)/2,\qquad P=(1+\sin\phi\sin\theta)/2.
$$

At φ=π/3, changing θ from −π/2 to +π/2 leaves j=.75, but $\partial_\phi P$ goes from −.25 to +.25. At θ=0 the mixed derivative of P is .25 in either order. In contrast a later link current responds to the earlier phase by $-\sqrt3/4$, while an earlier link current has zero response to the later phase. Differencing the outer response with step .001 multiplies a sine derivative by $\sin(.001)/.001$, which the evaluator checks. This asymmetry excludes identifying the full causal response with the Hessian of one scalar potential in the same phase variables.

The earlier readout must be made on separate preparations if it resolves the paths. An ideal irreversible path measurement at the middle destroys their relative phase and makes the final upper probability 1/2 at both settings. The coherent endpoint result and the earlier sharp reading cannot be combined as simultaneous records of one preparation. The endpoint gradient is a valid late statistic. Its dependence on θ would invalidate its use as a pre-existing current.

## Two center ensembles with identical single-diamond statistics

Use fundamental triplets and upper arm phases $z_i=\exp(2\pi i n_i/3)$ times the identity. These are genuine SU(3) center elements. Compare independent uniform integers 0, 1, 2 against one shared uniform integer. All adjoint links act as identity in either ensemble. Each separate fundamental diamond sees exactly the same marginal law. For a coherent packet traversing both, the correlation $\mathbb E[\sin\phi\sin\theta]$ is zero under independence and 1/2 under a shared center. Thus

$$
 P(\text{final upper}\mid\text{one injected packet, both outputs counted})
 =\begin{cases}1/2&\text{independent},\\3/4&\text{shared}.\end{cases}
$$

Exact enumeration uses nine and three cases, respectively. With independent repeated preparations and no loss, threshold 5/8 on the observed fraction makes either one-sided error at most $\exp(-N/32)$ by the bounded Bernoulli tail inequality, below 1% at N=148. Correlated trials or unequal path loss require a new calibration. The new observable is the correlation across two loops. The [previous static construction](../LAW-0345/charge.md) required extra hypotheses on the measure and spatial grid to infer tension. Neither adjoint data nor this finite packet predicts dynamical string breaking, a four-dimensional magnetic sector or nuclear binding.

The arrow here is determined by packet preparation and receipt. The causal graph supplies precedence. Equal-duration physical pulses, if required, and actual lengths would need independent calibrations. No spatial or temporal unit follows from the phase angles. An equivalent fundamental metric remains possible.
