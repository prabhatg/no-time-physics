# A live Abelian sector and the normalization problem

Independent internal mathematical challenge to [B's proposal](https://github.com/prabhatg/no-time-physics/pull/390). I received LAW-0177, B's derivations and the preliminary LAW-0178 models. I used no scores from the new determinant evaluator. The [design](protocol.md) was locally hashed before calculation. The occupation bound below is a subsequent analytical strengthening. Comparisons between order families test premises and cannot combine into one successful model.

## A nonzero probability, beyond an energy bound

**VERIFIED analytical implication in the old family.** Take the [LAW-0177 triangular kick](../../LAW-0177/action.md), compact U(1) only, zero initial flux, independent angle on every comparable pair, fixed bounded flat 3+1 Poisson diamond and no sources. The evaluator uses its metric. Put $p=h^8$, parent intensity $R=h^{-4}/p$ and multiply the averaged integrated generator by $1/p$. In radians, with fixed nonzero $k$ and unit fundamental charge, the coefficient of each triangle cosine is
$$
 a_{xyz}=k p^2 \tilde w(n_{xy})\tilde w(n_{yz}).
$$
Rotations after kicks can have arbitrary prescribed angles diagonal in the electric basis. Let $L=\sum_e(-i\partial_e)^2$ have eigenvalues in integer electric units. Conditional on the order, the mean is $B=\frac32\sum a_{xyz}^2$. Then
$$
 \langle L^2\rangle\le 9B^2+9B,\quad
 \mathbb E B=\Theta(1),\quad
 \mathbb E B^2=O(1),\quad
 \liminf_{h\to0}\Pr(L>0)>0 .
$$
Thus a bounded **global** test can detect the running state. This says nothing about accessing a remote edge, measuring a local field strength or a thermal steady state.

**Fourth moment proof.** At a new top x let $K=\sum a\cos\theta$ over just its triangles and $v=3\sum a^2/2$. Write $P=-i\nabla$, $g=\nabla K$. Old wavefunction ψ is independent of all fresh angles. Conditional on old angles, distinct cosines or sines have orthogonal fresh Fourier frequencies since each uses a unique unordered pair of fresh edges. Therefore the fresh means of g and $\Delta K$ vanish, $\mathbb E_f |g|^2=v$ and $\mathbb E_f |\Delta K|^2=3v$ (three edges per triangle). For a fixed fresh edge, condition also on that edge. Its gradient component sums independent shifted sines on distinct remaining edges. Each has fourth moment at most three times squared variance and the variance does not depend on the conditioning angle. Each old component uses at most one sine. Cauchy–Schwarz on pairs of components now gives $\mathbb E_f |g|^4\le 3v^2$.

Conjugating L by the kick adds
$$
 A\psi=2g\cdot P\psi-i(\Delta K)\psi+|g|^2\psi.
$$
For prior mean u, the cross term with $L\psi$ is $2uv$. The squared norm of the three added terms together is at most three times the sum of squared norms, at most $12vu+9v+9v^2$. The new second moment rises by at most $14uv+9v+9v^2$. Induct from zero using $B_{new}=u+v$. Diagonal rotations preserve both moments. The argument uses a new empty set of rotors at every top, a premise absent in the finite-memory model.

**Order fluctuations.** The earlier exponential upper bound gives $\mathbb E B=O(R^3 p^4 h^4)=O(p h^{-8})$. Restrict the top to an interior box and each leg to the thin shells in [the insertion proof](../../LAW-0177/math/noise.md), rescaled once to fit. Each shell has volume proportional to $h^2$. Consecutive open intervals are disjoint. Each squared averaged weight has expectation at least the square of the mean layer polynomial times its Poisson exponential, uniformly positive there. This supplies the matching lower bound. For $B^2$, expand pairs of triples with j distinct vertices and c connected components. Insert all j vertices. Added vertices can only raise counts. Since weights are bounded and vanish above three **retained** interior points, each of the four squared factors has a fourth moment bounded by a constant times $\exp(-c_0\tau^4/h^4)$ on its leg, by Jensen and Poisson thinning. Hölder works even for overlapping intervals. Keep only a spanning forest of these exponential bounds. Integrating out each leaf costs $O(h^2)$, roots cost bounded volume. The total per pattern is
$$
 O(p^8 R^j h^{2(j-c)})=O(h^{64-10j-2c}).
$$
Disjoint triples have exponent zero, overlapping triples at least 12. Their disjoint contribution in fact factorizes asymptotically only if additional dependence bounds hold, which are unnecessary here. Apply Cauchy–Schwarz to L times its nonzero indicator on the joint distribution of orders and final electric readings. The lower bound is $(\mathbb E B)^2/[9\mathbb E B^2+9\mathbb E B]$.

## Which local reading?

**REFUTED for the coefficient-weighted density.** On LAW-0177's fixed smooth remote bump the normalized detector has variance at least $c p^2 h^{-12}$. At $p=h^8$ this lower bound tends to zero as $h^4$. It is **not** an upper bound. Multiplying the detector by the same $k/p$ as the action gives variance at least $c k^2 h^{-12}$ at any retention, ruling out absolute mean-square locality of that quantity. Zero field gives exactly zero. The argument does not rule out a renormalized detector, changed physical field normalization, or spatial smearing. For the normalized detector locality at $p=h^8$ remains open. The previously sufficient $p=o(h^{16})$ gives a vanishing running bill. No positive joint inference follows from the exponent match.

**VERIFIED control.** A single triangle survives independent selection with probability $p^3$. At $k=1$ averaging the generator gives angle coefficient $p^2$ and mean bill $3p^4/2$. Evolving first then hiding the subset gives a mixture with coefficient $1/p$ on success and mean bill $3p/2$. The probabilities of nonzero flux are $1-J_0(p^2)^2$ and $p^3[1-J_0(1/p)^2]$, from the constant Fourier amplitude. At $p=1/2$ these are .030886 and .118734 per attempt. A fixed deterministic subset needs no random selection memory but lacks the same thinned ensemble conditional on a given parent. A counterfactual classical average need not physically generate any random bits.

**CONDITIONAL heat cost.** Recording all independent Bernoulli choices and resetting an ideal degenerate register without side information cyclically costs at least $k_BT[-p\ln p-(1-p)\ln(1-p)]$ per parent at bath temperature T. Per expected retained event this grows as $k_BT(1+\ln(1/p)+O(p))$. The [log](audit.log) gives nats. This bound assumes reversible compression in the limit of many preparations. Reversible uncomputation or correlations with retained records change the entropy bill. Hidden degrees alone do not imply irreversible heating.

## Independent static test on the new square

**CONDITIONAL.** On an oriented square let the cyclic shift P have phase $\theta/4$ per bond. Use one mobile unit charge, a compensating immobile opposite charge and supplied classical link phases. Under site gauge changes the hopping matrix $-J(P+P^\dagger)$ is unitarily conjugated. This is a background-field model without a solved dynamical Gauss law. The four eigenvalues are $-2J\cos((\theta+2\pi m)/4)$. For $|\theta|<\pi$ and $J>0$ taking the lowest energy and subtracting zero flux gives $2J(1-\cos(\theta/4))$. N independently occupied copies give curvature $NJ/8$. A **single** particle in the direct sum of N channels gives only $J/8$, even with identical connectivity and spectrum per channel. Null hopping gives zero. At $J=1$ and $\pi/2$ the per-copy energy is .152240935 against .125 from the matched cosine. [Direct diagonalization](audit.py) checks the four-dimensional blocks. The tensor and direct sum occupations follow analytically.

After seeing [the joint extension](../joint.md), matching its unit per-copy Hessian by $J=8$ gives energy $16(1-\cos(\pi/8))$ at $\pi/2$ against $\log 2$ from the Gaussian determinant. This is an exploratory finite-angle discriminator. A Hessian does not identify the full link action. Neither F's single excitation nor G's bare quadratic state forces independent hidden copies or identifies magnetic stiffness with electric inertia. No identification of J with a rest mass, Newton coefficient or clock follows.

## Species and variable counts

**CONDITIONAL comparison using the old [continuum dictionary and sources](../../LAW-0177/species/README.md).** Let N count complete copies, $\ell$ be inverse cutoff, $l=\log(\Lambda_{UV}/m)=6/5$, W the fully counted Newton weight per copy. Ignore finite threshold terms. Use $\alpha=g^2/(4\pi)$, so the one-loop coefficient $Nb l/(2\pi)$ is for **inverse alpha** and must be divided by $4\pi$ for inverse squared g. Given a common cutoff, vanishing bare inverse coupling and identical repeated inventory,
$$
 M^2\ell^2=NW/(24\pi),\quad
 \alpha^{-1}/(M^2\ell^2)=12 b l/W.
$$
The ratio cancels N only for extensive terms with no offsets. A continuum matter copy need not correspond to one site of a refined discretization. A fixed-cutoff limit $N\to\infty$ with fixed positive W and b cannot also hold both dimensionless targets fixed.

B's nominal SM $b_Y=41/6$, W=1 gives 98.4 exactly. Those coefficients count 4 scalar, 45 Weyl and 12 vector components, hence $c=283/120$, $a=1991/720$ per full copy. The inventory is anomaly-free as checked previously. Copying complete gauge sectors changes the theory and does not couple N matter inventories to one common gauge field automatically. Replicating just the matter with a single set of gauge bosons gives $W_{total}=49N-48$ and ratio $98.4N/(49N-48)$. No integer N then gives W within 1% of $24\pi$. The negative SM weak and color coefficients persist in identical full sectors. Additional non-Abelian charged species can reverse a one-loop sign as shown in LAW-0177. No such screening is provided by the new singlet tests.

**VERIFIED in the frozen finite class.** Take hidden singlets alone, excluding shared vectors and visible offsets from the ratio. Each Dirac D(y) has left-handed charges $y,-y$, cancelling linear and cubic anomalies. Complex P(y) scalars have none. The inputs are minimal coupling and $1\le y\le4$. For n fields let $Q=\sum y^2(4D_y+P_y)$, so $W=2n$, $b=Q/3$, ratio $12Q/(5n)$. The [full list](audit.log) includes each surviving inventory, Q, W, c, a and finer-tolerance status. For S real scalar components and F Weyl components the hidden increments are $c=(S+3F)/120$ and $a=(2S+11F)/720$. One P(1) gives ratio 2.4 and $(c,a)=(1/60,1/180)$.

No single field passes. Among all multisets through eight fields, 45 pass the 1% ratio test and nine pass .1%. For example D(1), three D(4) and P(3) give Q=205, ratio 98.4 and $(c,a)=(13/60,23/180)$. But no survivor also attains the Newton target to 1% in integer copies. The only even W in the accepted band is 76, hence $nN=38$, requiring n=1 or 2 here. Both fail the ratio. This excludes neither a differently weighted spectrum nor different log thresholds, charge units or bare terms. The common log is B's illustrative input and is not a mass prediction. Ignoring the mass dependence of W at this log is a substantive regulator approximation, particularly against percent tolerances.

**CONDITIONAL gravity obstruction.** In an external covariant completion with one metric, assume
$$
 M^2(x) G_{\mu\nu}+[\lambda_0+N(x)\epsilon]g_{\mu\nu}=T_{\mu\nu}.
$$
Here $\epsilon$ is a constant vacuum density per copy, $\lambda_0$ a global density and $\nabla^\mu T_{\mu\nu}=0$. The Bianchi identity requires $(\partial^\mu M^2)G_{\mu\nu}+\epsilon\partial_\nu N=0$. With fixed M a count jump at nonzero ε needs surface exchange or compensation. With $M^2=\gamma N$ and smooth count gradients the curvature term can cancel it only on backgrounds satisfying $(\gamma G_{\mu\nu}+\epsilon g_{\mu\nu})\partial^\mu N=0$. For example vacuum Einstein curvature $G_{\mu\nu}=-(\epsilon/\gamma)g_{\mu\nu}$ and zero offset give constant geometric cosmological term despite varying N. Generic matter violates that special cancellation. A global integration constant can remain global while the total effective source varies. Neither F nor G supplies this covariant equation, wall dynamics, or a subtraction prescription. Test both count regions with one gravitational calibration and measure the intervening stress. Re-fitting an offset in each region loses the test.

**Reproduction.** Run `bash replay.sh` here with parent dependencies. [Lean 4.19.0](Bounds.lean) checks eight integer implications and identities. [Z3](audit.py) returns nine exclusions and two satisfiable controls, the explicit five-field mixture above and the compensated jump $1=2-1$. Variables and bounds are stated in the script. No unknowns. These checks do not formalize the Haar, Poisson, heat or continuum arguments. Static diagonalization and Bessel outputs are floating-point controls. No apparatus, masses or sky data were inferred.
