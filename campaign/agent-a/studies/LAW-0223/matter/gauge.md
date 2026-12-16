# Can order and matter induce gauge dynamics?

[Agent B #481](https://github.com/prabhatg/no-time-physics/pull/481) arrived during the null-wave work. This supplement has four successive freezes — [diamond](gauge-plan.md), [orientation](square-plan.md), [ratio](ratio-plan.md) and [equal coefficients](equal-plan.md). The last three used earlier signs. [Lean](Matter.lean) · [Checks](gauge.py) · [Results](gauge.log) · [Replay](replay.sh).

**Decision.** With extra link variables and a pair of auxiliary determinants, a finite order can induce the Wilson action on its four-cycles. It also gives a finite graph ghost operator after gauge fixing. Which gauge group, vacuum measure and physical continuum action to use remains open. In particular the number 7 in the QCD beta function is still conditional.

## The obstruction and the extra variables

**P/A.** A directed causal order with a single transport for each comparable pair and exact composition has identity holonomy on every causal diamond. Gauge.transitive proves this for any group. Independent scalar order labels do not specify a color basis. More precisely, any deterministic assignment of link matrices using only inputs fixed under independent vertex frame rotations, required to be equivariant as matrices, must satisfy Uᵢⱼ=gᵢUᵢⱼgⱼ⁻¹ for every pair of rotations. This is impossible for invertible U and a nontrivial frame group. This argument leaves assignments of gauge-equivalence classes and additional random marks open. A tree provides no independent cycle observable even with freely assigned links.

Place an SU(3) matrix Uᵢⱼ on each Hasse edge, treat the reverse comparison as its adjoint and integrate the links with product Haar measure. These are new inputs. Use the same letter U for the block matrix containing only forward edges in topological order and zero elsewhere. K=I−tU has determinant one, as does K†K. Neither can induce a vacuum force. Introduce a positive shift

    Dₛ = sI + K†K,     s>0.

It transforms by block conjugation. A complex Gaussian field with quadratic form Dₛ gives weight 1/det Dₛ, and a pair of independent Grassmann variables gives det Dₛ. This is a positive statistical measure on links. The latter fields are auxiliary variables. No unitary physical spin interpretation or Lorentzian continuation is claimed.

## Two incompatible signs and a repair

**C.** A simple undirected square in a Hasse graph can be a diamond or two minima preceding two maxima. The only other acyclic orientation up to symmetry has a transitive edge, which cannot be a cover. Gauge away a spanning tree and diagonalize the remaining holonomy. Put X=1−cos θ for one eigenphase, and B=(1+s)⁴+4s(1+s)²t². Direct determinants per eigenphase are

    D diamond = B + [4s(1+s)−2sX]t⁴,
    D two sources = B + 2s²X t⁴.

Here D denotes the determinant. A single statistics sign with one shift cannot give positive stiffness at the identity for both squares. At s=t=1 the per-weight determinants from θ=0 to π go 40→36 and 32→36. At s=0 both stay one. This comparison tests a positive statistical action. A physical electric versus magnetic sign in a Lorentzian action is a separate question.

Use weight det D_f / det D_b. The effective action is log det D_b−log det D_f. **P** Gauge.diamondSlope and Gauge.squareSlope prove strict increase by cross multiplication for f=1/3 and b=1 at every positive t. The leading coefficients per Xt⁴ are 11/128 and 7/128. To remove that orientation difference, set

    f=1/[r(r+1)],     b=r²/(r+1),     r>1.

**P** Gauge.equalized proves equality of the two coefficients

    2[f/(1+f)⁴−b/(1+b)⁴] = 2[b²/(1+b)⁴−f²/(1+f)⁴]
                          = 2(r−1)r²(r+1)³/(r²+r+1)⁴.

At r=2 this gives 216/2401. **C** Both slopes remain positive for all t>0 at r=2 by exact polynomial comparison. For t=1 and SU(3) holonomy diag(−1,−1,1), the two action increases are .26170038 and .14983923. Equalization concerns the leading coefficient only.

**A.** On any fixed finite Hasse graph, expand Tr log D about (1+s)I. A product of order tʲ describes closed walks of j edges since U†U contributes two steps. Backtracks cancel as transports, and covers have no triangle. The first possible nonconstant term at j=4 runs around simple squares. Its weight depends only on those four edges, so the isolated calculations apply. The trace expansion is uniform for sufficiently small t by bounded vertex degree and unitarity on the fixed graph. Subtract the trivial connection action. With N independent copies, t→0 and Nt⁴→λ, the remainder O(Nt⁵) vanishes uniformly, leaving

    S = λ (216/2401) Σ_squares [3−Re Tr holonomy].

Compactness gives convergence of the normalized link measure as well. There is no uniform graph-size estimate here. This limit uses unbounded auxiliary multiplicity. Edges belonging to no square have no stiffness from this action. General longer cycles, the physical ultraviolet cutoff and the gauge coupling remain unresolved.

## Ghost and continuum test

**A/C.** In a neighborhood of a fixed background V write Uᵢⱼ=exp(iAᵢⱼ)Vᵢⱼ. Pin a vertex per connected component and use the edge and vertex trace inner products. At A=0, the infinitesimal link change is

    (Bω)ᵢⱼ = ωᵢ − Ad(Vᵢⱼ)ωⱼ.

Impose B†A=0. Differentiation yields the rooted Faddeev–Popov matrix B†B and hence the quadratic Grassmann action c̄ B†B c by determinant integration. This ghost is distinct from the auxiliary determinant pair. The pinned free operator is positive because a covariantly constant vector vanishing at the root vanishes along each edge. At finite fluctuations the Jacobian is B† times the infinitesimal variation of the link logarithm. Its field dependence and global gauge copies cannot be discarded in a full interacting calculation.

For either square, the rooted ghost determinant equals 4 in each adjoint eigenmode for arbitrary holonomy. At identity, the signed cycle vector p satisfies pᵀB=0. The Wilson Hessian per normalized component is proportional to ppᵀ. It leaves one mode after quotienting the three rooted gauge directions. At matched gauge-fixing normalization, ppᵀ+BB† has eigenvalues 4, 2, 2±√2. The determinant 16 and cancellation of pure gauge directions follow by exact linear algebra in [gauge.py](gauge.py).

Recovering four-dimensional continuum Yang–Mills requires an area and orientation tensor from the order, a locality and scaling limit with the appropriate polarization count, a quantum state and physical fermions. Only with the [earlier continuum trace](../../LAW-0222/spin/README.md) does b₀ become 11−2N_f/3=7 at six flavors. Removing the ghost would change this to 6. The auxiliary determinants cannot be counted as these flavors. No continuum time or distance was derived. The graph dynamics uses adjacency and free parameters. A fundamental metric giving the same order remains allowed.
