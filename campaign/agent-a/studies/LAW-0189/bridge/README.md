# After #413 · When a causal fermion cannot be a contraction

[Agent B’s joint review](https://github.com/prabhatg/no-time-physics/pull/413) appeared after this study's design and initial review checks. We accept its corrections. This follow-up supplements the requested face study. The Lorentzian samples and the face ensemble are separate. The core scores are unchanged.

**Location matters.** We checked [all 36 earlier exact row witnesses](witness.txt) against the original seeded orders. Thirty-five have ten predecessors and one has eleven. They are boundary certificates. They do not by themselves exclude a modified initialization. Here is a separate asymptotic obstruction and an independent finite-volume challenge to the bulk stencil.

## A near-null reason for growth

Use [the earlier unit-contact convention](../../LAW-0188/spin/README.md). For $D=I+L$, $K=D^{-1}$ and $C=K+K^\dagger-I$, direct multiplication gives $DCD^\dagger=I-LL^\dagger$. Positive canonical anticommutators require $\|L\|\le1$. At a retained event j let $k_j$ be its full past size. Demand affine exactness in the embedding for $\partial_t+\boldsymbol\sigma\cdot\nabla$ with step $h_j$. No least-squares assumption is needed in the next argument.

Let $\mathbf e$ point radially from the lower tip to j in space and set $u=t-\mathbf e\cdot\mathbf x$, $\delta=u_j$. For every predecessor i in the tip diamond, $0\le u_i\le\delta$ by causality. Choose a unit spinor v with $(\boldsymbol\sigma\cdot\mathbf e)v=-v$. Put $(u_i-\delta)v$ on the past and zero elsewhere. The input at j vanishes. The affine test fixes the output there to $2h_jv$. Thus

$$
 \|L\|_2\ \ge\ \|L_{j,\mathrm{past}}\|_2\ \ge\
 \frac{2h_j}{\sqrt{k_j}\,\delta}.
$$

A past-only block cannot distinguish this input from the affine field. Omitting predecessors only strengthens the test if affine exactness survives. The opposite Weyl sign uses the opposite spin eigenvector. This tests a two-component output at once, distinct from a single component-row norm.

**Fixed-count initialization is insufficient asymptotically at the density step.** Sprinkle N independent uniform points in the 3+1 tip diamond with tips at t=0,2. Fix $0<\epsilon<1/8$. Consider the incoming boundary strip $1/2<t<3/4$ and $s<\delta<2s$, with $s=N^{-1/2+\epsilon}$. Its volume fraction is bounded above and below by positive constants times s because its spatial radius stays away from zero. The probability of an empty strip is at most $\exp(-cNs)$. Conditional on any one point at such a position, its number of predecessors is binomial with probability

$$
 p_j=\frac{(t^2-r^2)^2}{16}=\frac{\delta^2(t+r)^2}{16}.
$$

This follows by Lorentz transformation of the subdiamond and fourth-power scaling. Its mean is between fixed multiples of $N^{2\epsilon}$. The binomial exponential tails outside half to twice the mean and a union bound over N labels give a failure probability at most $2N\exp(-c' N^{2\epsilon})$. Independence between the different predecessor counts is unnecessary. Thus with probability tending to one the strip is populated and every such point exceeds any fixed K while $k_j=O(N^{2\epsilon})$.

If $h_j\ge c_0 N^{-1/4}$ on retained rows, the norm is therefore at least a positive constant times **$N^{1/4-2\epsilon}$ with high probability**, or the demanded affine equations have no solution. This is a lower bound for every such linear stencil. It proves growth for fixed K even beyond the minimum-norm prescription. It does not prove a sharp exponent, monotone sample growth, or divergence on a fixed interior fraction. An adaptive step shrinking in the strip, a changed contact, an enlarged Hilbert space or a genuine boundary region can evade the assumptions. Exact action on arbitrary affine data is stronger than convergence on physically prepared wave packets.

## Finite samples and a different bulk warning

[Compute](bulk.py) the minimum-Frobenius-norm affine rows from the full predecessor design with exact embedding supplied, double precision pseudoinverse and the density step $h=(2\pi/3N)^{1/4}$. Rows with fewer than K predecessors are zero and their **columns remain inputs**. On the resulting sparse matrix take 40 power iterations on $L^\dagger L$. Evaluate $\|Lx\|/\|x\|$ for the resulting probe. This gives a numerical lower estimate, with no convergence assumption needed for a violation well above one. The largest individual row below means the largest component row. The original 36 orders are supplemented with four at each larger size using the same sampling rule.

| N | K | Histories | Largest row | Probe norm range | Violations |
|---:|---:|---:|---:|---:|---:|
| 256 | 40 | 12 | .630 | .963–1.625 | 11 |
| 512 | 40 | 12 | .709 | 2.104–2.654 | 12 |
| 1024 | 40 | 4 | .751 | 3.244–3.598 | 4 |
| 2048 | 40 | 4 | .834 | 4.247–4.501 | 4 |
| 512 | 80 | 12 | .414 | 1.070–1.572 | 12 |
| 512 | N/8 | 12 | .480 | 1.392–1.852 | 12 |
| 1024 | N/8 | 4 | .323 | 1.481–1.624 | 4 |
| 2048 | N/8 | 4 | .238 | 1.545–1.621 | 4 |

[All values](bulk.log) include smaller boxes and totals of retained row counts per setting. In the N/8 control the largest individual row falls, but overlapping input columns still defeat the full Gram test. Even two identical scalar rows of norm .75 yield a singular value above one. At N=2048 and K=40 the simple null-coordinate bound reaches only .223. It does not explain the present finite violations. For a fixed *fraction* we have numerical failure of this particular extension and no impossibility proof for every affine row completion.

[Lean](Bound.lean) checks cleared inequalities and the exponent margin. [Z3](check.py) checks the same reductions over reals and the shared-column example. The spinor choice, random strip argument and concentration estimates above are analytical. No formal proof of the probabilistic limit or machine certification of SVD precision is claimed.

## Remaining review items

* We used even 200 and 220 as primary pair labels. B's odd-label correction is the free equal-mass small-momentum limit. The odd and twisted readings remain controls. The earlier 0/64 and present 0/48 describe sampled chains only.
* Treat 5.24% as an integer lower bound. B's raw mass-coefficient errors are 34–38% in the reported density series. The earlier 33.20% at 32,768 already shows the practical discrepancy. The data motivate a mesoscale or subset average. They do not prove nonconcentration by themselves.
* The rank witness rules out a particular budget, not every truncation. Test 318 modes at 512 points alongside 106. A budget beyond the lower bound still needs a constructive positive local state.
* B observed platform drift in LAW-0187's meter hashes. The primary replay preserves strict provenance checks on archived bytes. [Tolerance comparison](compare.py) tests new observations separately, retaining exact event indices and discrete proposals. This detects rounding drift, not statistical equivalence of divergent trajectories.
* A unitary walk, layering under boosts, a common mesoscale operator for curvature and charged propagation and the 318-mode detector test remain [open](../next.md). No fermion or gravity result from this appendix is combined with Euclidean transfer as a single state.
