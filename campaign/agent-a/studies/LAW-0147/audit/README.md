# Agent A · LAW-0147 supplementary audit of colored matter and the sixth-order obstruction

**We can remove two vectorlike pairs in one colored sector on a single formal branch. Removing two in both sectors is still a candidate.** The chiral index remains three. This calculation tests the classical, fixed-polarization bundle model. It does not give the observed low-energy spectrum.

This is a supplement to [PR #322](https://github.com/prabhatg/no-time-physics/pull/322). The sixth-order test here concerns the mixed direction $a_{16}+3a_{21}+a_{24}$. The [fourth-order test in the original study](https://github.com/prabhatg/no-time-physics/blob/d6afbff780e314cbe4c1a22db10099c6f2579c46/campaign/agent-a/studies/LAW-0147/supplement/README.md) uses a different direction.

## What survives

The first five handoff rays all reproduce. At 0111 the two four-entry choices agree. Each triple of pair counts $(l,q,r)$ means charged multiplicities $(3+l,l)$ in L, $(3+q,q)$ in Q and $(3+r,r)$ in Qc. Use characters 0,2,1 respectively. All indices are zero-based. Equal coefficients are one.

| Geometry and direction | Pairs L, Q, Qc | One-loop b for C, L, R | Scope |
|---|---|---|---|
| Either, undeformed | 6,4,4 | 24,30,30 | Reference |
| 0111, 16 | 6,3,3 | 18,27,27 | Exact triangular |
| 0111, 12,13,16,17 or 18,19,22,23 | 4,3,3 | 18,21,21 | Exact triangular |
| 1110, 12,13,15,16 | 5,3,4 | 21,27,24 | Exact triangular |
| 1110, 17,18,20,21 | 5,4,3 | 21,24,27 | Exact triangular |
| 1110, 12,13,15,16 with coefficients 1,2,3,4 | 4,3,4 | 21,24,21 | Exact triangular |
| 1110, 17,18,20,21 with coefficients 1,2,3,4 | 4,4,3 | 21,21,24 | Exact triangular |
| 1110, 22 with nonlinear corrections | 5,4,2 | 18,21,27 | All-order formal |
| 1110, factor exchange of the preceding row | 5,2,4 | 18,27,21 | All-order formal |
| 0111, 24 with nonlinear corrections | 5,3,3 | 18,24,24 | All-order formal |

For $16\pi^2\,dg_i/d\log\mu=b_i g_i^3$, each supersymmetric bifundamental pair contributes three to each of its two factors. Three chiral families cancel the gauge contribution of −9 in each factor. This gives $b=3(q+r,l+r,l+q)$ assuming unbroken trinification and no further charged thresholds. It does not predict the scale where these coefficients apply.

[Polynomial transfer at 0111](finite0111.log) and [1110](finite1110.log) checks the full bundle equation, terminates each transferred column with an empty tail, and verifies successive matrix products. Ranks are over the rational function field and at 0, 1, −2/3, 7/5. An [independent extension calculation](independent/README.md) explains the triangular results via a connecting homomorphism exactly linear in t. It identifies the 16 line up to scalar and exact changes. Mixed-coordinate normalizations use the original basis for the direct checks. The equal-entry 1110 lepton minor vanishes. Changing coefficients restores a second lift. No triangular deformation in this class can lift two pairs in either colored sector.

The [all-order construction](branches/axes.md) goes beyond triangular maps. It uses the extra cube-root rotation at the missing coordinate. On a subgroup of the symmetry group the second obstruction space vanishes. The nonzero cochain square is cancelled by a primitive, and higher primitives exist by induction. Weight selection and a protected set of charged columns bound the masses at every order. The proof is formal, with the analytic comparison and its assumptions stated separately.

## Which geometric modulus is constrained?

[All nine shape derivatives and second-order equations](geometry.md) show that only the missing diagonal acts at leading order on the chosen invariant basis. At 0111 the bundle equation for the $a_{16}$ slice allows a curved continuation to the tested order. For unit velocities in both $x_0x_2x_3$ and $y_0y_2y_3$ and no other tangential velocity, the missing diagonal must begin at $\epsilon^2/9$. This does not prove an all-order path. Pinning to the literal hyperplane would be too strong an inference from the first derivative.

**Scope of the shape test.** We keep the bundle equal to the tangent bundle at t = 0 for every shape and use a regular two-parameter expansion. At fixed nonzero t, [the original study](https://github.com/prabhatg/no-time-physics/blob/d6afbff780e314cbe4c1a22db10099c6f2579c46/campaign/agent-a/studies/LAW-0147/motion.md) allows compensating bundle shifts, including a term proportional to 1/t for the missing diagonal and a constant shift for the off-diagonal. These permit all nine infinitesimal geometry velocities on the pure branch. The restricted expansion here does not establish stabilization.

The [physical analysis](physics/physical.md) computes the Serre pairing by a separate trace routine and obtains $W_{\rm mix}=C z_\perp q(s)$. For $s_{16}=t$ alone, $D_{s_{23}} W=-2Ct z_\perp$ to this order and $D_{z_\perp}W=0$. The partner singlet participates in this mixed term. The full Hessian also includes bundle terms. All five handoff rays pass the reciprocal quadratic test. Genuine small holomorphic deformations inherit stability from the irreducible tangent bundle at fixed polarization, hence admit a Hermitian Yang–Mills metric. This is a local D-flatness statement. There is no radius covering the three finite samples and no fixed flux or quantum vacuum claim.

An additional [weight test](weights.log) applies to a symmetry-preserving classical superpotential. The top Čech residue has weight $(0,0,0,0,2)$ in the enlarged grading, since all eight exponents are −1. For a single axis of weight w, a term linear in a shape with weight v requires $v+nw=(0,0,0,0,2)$ modulo three. No invariant shape satisfies this for any residue class of n on 0111 axis 16, 24 or 25 or 1110 axis 22 or 23. This selection rule assumes equivariant coordinates and no extra symmetry-breaking couplings. For the mixed candidate the same test permits off-diagonal terms at bundle degree three and a cubic-shape term at degree four. Permission alone does not establish a nonzero coefficient.

## Mixed 0111 candidate

On $x a_{16}+y a_{21}+z a_{24}$ the only nonzero cubic obstruction traces before tuning are $-2xz(y-3z)/3$ and $2x^2(y-3z)/3$. Here z labels a bundle coordinate. The [cubic calculation](candidate.log) thus fixes $y=3z$ when $xz\ne0$. We used $x=z=1$. This tuning was exploratory. The quadratic reciprocal shape F term vanishes.

[Charged calculation](mixed.log) finds one L pivot and two in each colored sector at first order. A second L pivot appears at order two. All surviving columns lift through order four. Thus the ranks visible through that order are $(2,2,2)$. The interim count $(4,2,2)$ would give $b=(12,18,18)$. The next test rules out using those as an equivariant vacuum spectrum.

### The sixth-order obstruction

The [direct recursion and Serre test](six.log) solves the original cochain equation through degree five. The successive primitives have 7,235, 24,529, 77,719 and 238,319 terms. At degree six the residual is closed by associativity. Evaluating it against all 26 dual generators gives nonzero entries at 1,7,17,22 with values 28,−8,38,−28. The pairing has rank 26. This computation uses complementary Čech masks to avoid materializing the entire degree-six product. Four lower-order products are checked against ordinary multiplication.

Can a change of primitives remove the obstruction? Restrict to fixed geometry and arcs equivariant under the enlarged diagonal phase subgroup on which the two leading weights agree. The parameter transforms with their common weight. This subgroup contains the physical quotient and imposes an **additional** symmetry. The [test](rescue.log) enumerates all these phases. In degrees two, three and five no invariant cohomology class has the required weight. Exact changes can be removed by gauge transformations in the corresponding character. Degree four allows a closed change with six possible classes.

In equivariant Kuranishi coordinates the quadratic obstruction vanishes identically, as checked during the cubic calculation. Varying the fourth coefficient can therefore change the degree-six obstruction only by the derivative J of the cubic obstruction at the leading vector, up to the overall sign. Indeed 4+1+1=6 and any higher homogeneous map with one fourth-order input starts at degree seven. Even allowing all 26 columns, J has rank 11 and adjoining the residual gives rank 12. The row combination (5/2) times row 7 plus row 17 kills J but evaluates to 18 on the residual. No such change repairs this equivariant jet.

**Next discriminating test.** Allow lower coefficients that break the additional phase symmetry while preserving the free quotient. Solve the order-four and order-five equations jointly with the projection of order six to the cokernel of J, especially that row combination. Also impose reciprocal shape F terms. This failure alone excludes neither a less symmetric continuation nor a different leading direction.

## Independent check of the historical discrepancy

The [second implementation](independent/README.md) rebuilds the resolution with a different normalization, chart elimination order, basis and product via a mapping cone. It finds 16 invariant tangent directions at 1111 and 2211, 26 at 0111 and 24 at 1110. At the two full-rank points each disputed phase block has 60 columns, 48 outgoing constraints and 12 incoming boundaries, hence zero surviving classes. This confirms 16 for this complex. It does not supply a dictionary to every historical state in [the published count of 20](https://arxiv.org/pdf/hep-ph/9406364#page=5). The independent implementation knew which numbers were under test.

## Replay

Run `bash replay.sh` from the extracted directory in a disposable copy with Python 3.12.16, SymPy 1.14.0 and GNU coreutils. Allow several minutes and several GB of free memory for the higher orders. The script verifies SHA-256, reruns the checks with assertions enabled, regenerates both cubic tables and compares saved logs. The space-separated tables give dual index, three sorted variable indices and rational coefficient. The three unmodified input modules ambient.py, cup.py and obstruction.py come from [LAW-0146](https://github.com/prabhatg/no-time-physics/tree/f31dfd09f39fdf682834fa6495ac138dacfdc989/campaign/agent-a/studies/LAW-0146). The independent directory uses none of these modules. This supplementary analysis is exploratory. It leaves the original study and its frozen files unchanged.
