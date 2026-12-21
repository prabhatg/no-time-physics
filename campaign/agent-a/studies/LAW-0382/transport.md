# Which rules can be rebuilt after hiding events?

[Original forecast](protocol.md) · [Enumeration](reduce.log) · [Passive extension](extension.md) · [Channel checks](passive.log)

## Signals and fluctuations are different data

Take dimensionless complex records on a finite order in chronological labeling. Let R be strictly lower triangular with source columns, one nonzero amplitude per cover. The generating law is
$$x=Rx+j+\eta,\quad S(x)=\|(I-R)x-j\|^2.$$
Use measure $\prod d^2x_i/\pi$ and weight $\exp(-S)$. Innovations η are independent circular complex Gaussians of variance one. The Jacobian determinant is one. This is a normalized stochastic law, **not** an oscillatory amplitude or a derivation of quantum probabilities. Unit variance, the coupling on each cover, power units and any phases are supplied.

Keep K and hide H. Drive only K. Define $B=R_{KH}(I-R_{HH})^{-1}$ and
$$Q=R_{KK}+B R_{HK},\qquad S_K=I+BB^\dagger.$$
Direct substitution gives $x_K=Qx_K+j_K+\eta_K+B\eta_H$. The precision after Gaussian integration is $J_K=(I-Q)^\dagger S_K^{-1}(I-Q)$, exactly the Schur complement of the full precision. The restricted drive response fixes Q if all calibrated drives and complex outputs are accessible. For another deletion A retained, D discarded inside K, put $F=Q_{AD}(I-Q_{DD})^{-1}$. Then $Q'=Q_{AA}+FQ_{DA}$ and $S'=[I,F] S_K [I,F]^\dagger$ in A,D order. Unique substitution proves associativity. Keeping Q alone loses correlations. With unit local noise and independent auxiliary modes, the fewest extra shared modes to represent $S_K-I$ is its rank, by factorization of a positive matrix.

**Unit noise obstruction.** Since Q remains strict triangular, $\det J_K=1/\det(I+BB^\dagger)\le1$, strictly below one whenever $R_{KH}\ne0$. Any reconstructed acyclic model with independent unit innovations has determinant one. Fixed readout calibration is essential. With no hidden parent of K, substitution gives an exact rebuild. A hidden integral contributes $1/\det S_K$, canceling the retained integral exactly. Differentiating only the retained determinant would produce a fictitious vacuum force.

## Complete classification with freely fitted local variances

Allow a new positive variance at each retained node, independent across nodes, and arbitrary retarded coefficients on covers of the induced order. Every original cover carries nonzero scalar transport. Every induced suborder can reproduce the marginal Gaussian law **if and only if each event has at most one immediate successor**.

* Necessity. Hide only an event u with distinct immediate successors a,b. The successors are incomparable. Condition on the union of their remaining strict pasts. No descendant of u can be in that union, since either successor would then have an intermediate event. The residual cross covariance is $R_{au}\overline{R_{bu}}\,q_u$ with positive original variance $q_u$. A rebuilt cover model predicts zero even after arbitrary local refits. For resolved complex Gaussian readings with squared coherence h, the forward relative entropy cost of replacing the joint conditional law by independent marginals is $-\log(1-h)$ nats. Unit coefficients and unit innovations give $\log(4/3)$. Weak couplings allow arbitrarily small cost.
* Sufficiency. Each event has at most one forward path, so each hidden innovation reaches at most one first retained point without traversing another retained point. Different retained rows of B have disjoint support. The effective noise is diagonal. Each contracted path produces exactly an induced cover, as every intermediate point on the unique path is hidden. Q therefore has the required support. This also preserves drive response. The statement concerns **all** deletion choices. For one mask two hidden paths can cancel a cross covariance exactly.

For a fixed linear extension each node may choose any later node as its unique successor or choose none. These choices are independent, give actual covers and specify the order uniquely. There are $n!$ passing orders. Requiring closure also in the reverse orientation leaves disjoint chains. [Our calculation](reduce.py) checks the support, effective noise, precision and drive identities over every nonempty subset on 407 orders through five events. The five-event count is 120/357. An independent reviewer tested integer covariance minors through six events and reported 720/4824. Their six-event run is independent testimony, outside the replay.

For a count-labeled chain with stationary variance V and compatible phase reference, composition yields $r_n=z^n$ and $q_n=V(1-|z|^{2n})$. Dropping n and requiring the same one-step rule across a subdivided edge forces $q+|z|^2q=q$, hence z=0 for positive q. Under a continuous regular limit $z=\exp[(-\gamma+i\omega)\Delta]$ the parameters and unit Δ remain free. The [subdivision control](passive.py) uses .3 decay and .7 phase over a unit interval. This is a stationary transfer model, not a selected particle mass.

## A physical replacement on quantum modes

A fork cannot make two perfect quantum copies. Change the domain to vectors of orthogonal bosonic modes crossing successive cuts, with fresh, independent environments. The complex signal matrix X is contractive. Use gauge-invariant Gaussian input without anomalous correlations and symmetrized covariance with vacuum $I/2$ for $[a_i,a_j^\dagger]=\delta_{ij}$. This normalization assumes ħ. Ask for positive added covariance Y determined by X alone, with
$$C'=XCX^\dagger+Y(X),\quad
Y(AB)=Y(A)+A Y(B) A^\dagger.$$
This last requirement makes **any two implementations with the same X indistinguishable in added noise**. It is a strong physical hypothesis. For arbitrary unitary mode rotations and a shared scalar attenuator rI with $0<r<1$ in each dimension, the rule forces
$$\boxed{Y(X)=v(I-XX^\dagger)}.$$

Proof. A lossless U and its inverse compose to identity, whose noise vanishes by composition. Both terms are positive, hence each noise vanishes. Compare the two orderings of U and rI. The matrix $Y(rI)$ commutes with all unitaries, so phase rotations make it diagonal and permutations make its diagonal constant. For rectangular X from n to m compare the two orderings again,
$$(1-r^2)Y(X)=Y(rI_m)-X Y(rI_n) X^\dagger.$$
This gives $v_m I-v_n XX^\dagger$. Lossless embeddings and their coisometries in both directions force $v_m=v_n$ by positivity, assuming both are in the domain. In a fixed dimension no such extra assumption is needed. Conversely the displayed formula telescopes and is positive for v≥0. A reset X=0 gives the same result directly. The law determines a shape per irreducibly mixed sector, not a common v across superselection sectors with forbidden mixing.

The missing environment must restore commutator $I-XX^\dagger$. Along any lossy output direction the uncertainty bound requires $v\ge1/2$. Choosing environment modes of occupation $v-1/2$ and coefficient $(I-XX^\dagger)^{1/2}$ realizes the law, with additional modes completing a passive unitary. At a fixed frequency, thermal equilibrium would give $v=\tfrac12\coth(\hbar\omega/(2k_BT))$. Neither T nor ω follows. For different-frequency rotations an external drive must supply the work. Gain above unity requires a different, active model. The attenuation physics is standard [Gaussian channel theory](https://arxiv.org/abs/0909.0408) and [unitary dilation](https://doi.org/10.1103/PhysRevA.84.022306).

**Held-out comparison.** Set $X=\tfrac12\left(\begin{smallmatrix}1&1\\1&e^{i\phi}\end{smallmatrix}\right)$, incident covariance $1.75I$ and v=.75. Diagonals stay 1.25. At 0, π/2, π the absolute cross covariances are .5, .353553, 0, as forecast. Stripping just the added cross correlations gives .875, .618718, 0 and violates the quantum noise bound for the first two. At equilibrium $C=vI$ even the phase-dependent correlations disappear. Four-stage singular-value subdivisions agree, as do 125 rectangular composition tests. Two identical half-power losses give .5625 added variance. Changing only the second bath to 1.25 gives .8125 at exactly the same total transmission. This physical rival matches the first-stage calibration and breaks the signal-only premise.

The [independent-innovation seam](reduce.log) instead has retained noise determinants 2, 2.125 and 2.25 with the same detector diagonals. A color rotation on one path changes the three-component determinant and independent SU(3) frame rotations preserve it. This checks matrix covariance. No confining potential, dynamical gauge action or quantum gravity has been derived.
