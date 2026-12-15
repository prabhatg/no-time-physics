# Noncommuting color on causal links

**Curvature and retarded influence are possible. A local propagating color field remains unproved.** The common-head commutator distinguishes SU(2) from a commuting model with the very same individual face characters. A larger loop can record an earlier intervention. Requiring an elementary receiver to lie wholly in the strict future leaves just **four** nonzero changes of its mean fundamental trace among 46,564 candidate source–receiver pairs at d=4, N=512. All four occur on one order. No linear potential, physical gluon pole, nuclear binding or QCD scale follows.

[Initial protocol](protocol.md) · [All-source extension](all.md) · [Sparse check](sparse.md) · [Doublet probe](probe.md) · [Scores](score.log)

## A normalized rule requiring no embedding

Take all 72 parent orders. E consists of **all** future covers. A candidate face compares two two-cover paths x→a→y and x→b→y. Write i,j,k,l for their links in that order. Use SU(2) with unit quaternions representing matrices $wI-i\mathbf v\cdot\boldsymbol\sigma$. Denote the real half-trace by T. Frames act by $U_{ab}\mapsto G_a U_{ab} G_b^\dagger$. This is an independent non-Abelian test on the same directed links. It assumes neither physical SU(3) nor the main externally sourced electromagnetic field.

At each head y independently assign random continuous priorities to the incoming links. Process them in that order. For j=a→y, list faces with l already processed. If the list is empty, take j independently Haar. Call this a root. Otherwise choose one eligible face uniformly, retain the choice, and generate

$$
Q_j=U_i^\dagger U_k U_l,\qquad U_j=Q_j H_j,\qquad
dP(H_j)=Z(β)^{-1}\exp[β T(H_j)]\,dH_j,\qquad β=2 .
$$

Here dH is unit Haar measure. Draws are independent. [The code](su.py) uses normalized four-dimensional Gaussians and rejection with acceptance exp[β(T−1)]. Given the priorities and choices, the conditional probability of a link integrates to one by left invariance. Changing variables from these inputs to links is triangular and Haar preserving. The resulting density given the choices is the product of the normalized Wilson factors on just the selected faces. There is no uncomputed partition function. Conditioning on selected faces differs from weighting **all** faces and from maximizing a Wilson sum. Retaining the choices is part of the model.

No operation at a second, incomparable head can change the inputs at y. A topological enumeration only schedules the independent operations. The random incoming order inside an event supplies additional local records. It is not physical elapsed time. Incidence alone selects neither these records nor the group, law, β or elementary faces. Restricting candidates to two strict interior elements instead gives the alternative counts below.

### Gauge constraints and missing modes

The selected loop based at y equals $(U_iU_j)^\dagger U_k U_l=H_j^\dagger$. Under local frame changes take root links to their usual transforms and conjugate innovations by the frame at y. Both measures are unchanged. [The history check](influence.py) verifies the configuration-level Ward identity. Let J be the Lie-algebra gradient of the log density for multiplication on the left. At a site z,

$$
\sum_{e:z\to b}J_e-\sum_{e:a\to z}U_e^\dagger J_e U_e=0 .
$$

Indeed a frame variation contributes with opposite sign at each head. For the cyclic trace T, an infinitesimal imaginary quaternion on the left contracts with minus the vector part of the cyclically rotated product. An inverse traversal puts the insertion on the other side with reversed sign. The maximum site component residual is below 3×10⁻¹³. A centered directional finite difference at step 10⁻⁵ checks the gradient independently to 6×10⁻⁸. This identity expresses frame redundancy. A canonical electric Gauss constraint with dynamical charge and conserved energy has not been derived.

Each chosen square has a unique newest link. The signed face-edge matrix therefore has rank S for S choices. With c connected components the cycle rank is E−N+c. The graph of roots has the same components since every other edge can be replaced recursively by a route using earlier edges. Fixing all selected curvatures to identity leaves E−N+c−S unconstrained root cycles, counted before residual global conjugation. The density remains invariant under multiplying every forward link by −I. A fundamental contour comparing two routes of opposite length parity must have zero expectation at every β. This is the two-element version of the [earlier center obstruction](../../LAW-0185/color/README.md). Such zeros cannot diagnose confinement.

| d | N | Covers | Candidate faces | Selected | Smallest only | Cycle rank | Free cycles |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 128 | 5,397 | 5,354 | 2,153 | 1,102 | 3,873 | 1,720 |
| 2 | 256 | 12,783 | 15,875 | 5,674 | 2,713 | 9,723 | 4,049 |
| 2 | 512 | 29,828 | 40,617 | 13,925 | 6,768 | 23,696 | 9,771 |
| 4 | 128 | 6,098 | 11,837 | 1,829 | 408 | 4,678 | 2,849 |
| 4 | 256 | 21,355 | 100,059 | 9,319 | 1,771 | 18,405 | 9,086 |
| 4 | 512 | 69,839 | 686,081 | 38,508 | 6,835 | 63,799 | 25,291 |

Counts sum 12 histories per row. At the largest four-dimensional size only 5.61% of candidate faces participate. This sparse, exactly solvable choice leaves many independent modes. The [earlier lattice screening test](../../LAW-0187/color/README.md) and its unresolved potential remain separate. There is no static quark-pair energy estimator on this stochastic order.

## A rival matching every selected class function

Write $a=\langle w\rangle$. The scalar Haar density is $2\sqrt{1-w^2}/\pi$ on [−1,1]. Integrating the exponential gives $Z=2I_1(β)/β$, $a=I_2(β)/I_1(β)$ and $\langle w^2\rangle=1-3a/β$. The last identity follows by integrating the derivative of $(1-w^2)^{3/2}\exp(βw)$. Direct quadrature checks the numbers. At β=2 the mean is .43312743 and the variance .16270949.

Keep every scalar draw w, including those at roots. Replace the vector by a random sign times $\sqrt{1-w^2}$ along **one common axis**. Generate links by the same recursion and scramble local frames independently by Haar. Each individual root then has a Haar link marginal. The joint law is reducible to a common U(1). Every selected face character agrees pointwise since SU(2) conjugacy classes are labeled by w.

Take distinct selected faces A,B based at the same head and measure

$$
D=1-T(ABA^\dagger B^\dagger)=2|\mathbf v_A\times\mathbf v_B|^2.
$$

The identity follows by comparing AB and BA as unit four-vectors. Isotropy and independence give $\langle D\rangle=(4/3)(3a/β)^2=.56279810$. The reducible rival gives zero even after scrambling. At N=512 the measurements are

| d | Selected mean | Unselected mean | Pairs | D | Rival mean absolute D |
|---|---:|---:|---:|---:|---:|
| 2 | .43400 ± .00437 | .02311 ± .00443 | 18,655 | .55950 ± .00598 | below 4×10⁻¹⁵ |
| 4 | .43102 ± .00312 | .00512 ± .00080 | 477,897 | .56814 ± .00440 | below 2×10⁻¹⁵ |

Errors here and for nested loops delete entire histories, keeping shared vertices and overlapping contours together. The test establishes noncommutativity of the supplied stochastic dynamics. A commutator signal alone cannot identify a Yang–Mills continuum limit.

## Which responses are delayed?

### A detector retaining a shared history

If a second selected face uses an earlier generated link as its first segment, replace that segment by the complementary route of the earlier face. The outer contour measures both faces and ends strictly later. Conditional integration over the later innovation first multiplies the earlier trace by a, since its mean matrix is aI. Consequently the mean outer trace is $a_1a_2=.18759937$ and the susceptibility to the **earlier** β alone is

$$
\partial_{β_1}\langle T_{outer}\rangle
=\operatorname{Var}(w_1)a_2=.07047394 .
$$

The commuting rival gives the same answer. A different selected face on its own has exactly zero susceptibility. Its own innovation is independent. The larger contour records a past comparison and has support extending before the source. Its final endpoint alone does not make it a local receiver.

At N=512 the 2D outer mean is .19025 ± .00640 on 12,073 pairs, and the 4D mean is .18243 ± .00484 on 11,795 pairs. A discrepancy remains in the first sparse 4D N=128 draw, .27855 ± .02250 for 130 pairs. [Repeating](sparse.py) just the root and innovation draws 128 times at those fixed choices yields [.18930 ± .00405](sparse.log). The first nominal uncertainty understated the observed error. No initial records were overwritten.

### A new elementary receiver

Switch one selected innovation H to −H at y. This frame-independent operation changes its Wilson bias from β to −β. It tests a finite center pulse, distinct from a small derivative or a source carrying a fundamental charge. First replay the earliest selected depth with random priority for ties, keeping all other draws. At d=4, N=512, 9 of 12 histories change some trace with a later endpoint and 8 still do when excluding a direct occurrence of the source edge. None changes a receiver entirely in the strict future. A sign change in one realization can vanish on averaging.

[The follow-up](influence.py) checks all possible selected sources, retaining the same arbitrary choices. Assign each link an independent bit at its root or innovation. Each generated link mask equals the XOR of its own bit and the three earlier masks. A loop mask is the XOR of its four masks. This induction is exact because −I is central, including under inversion. It has three consequences.

1. A missing source bit precludes a change under this intervention.
2. A present bit reverses the trace in that history. If any root bit also survives, independent Haar invariance makes both means zero.
3. For the other affected loops, substitute the directed products as words. Cancel adjacent inverse letters. Each independent innovation appearing once integrates to aI. Repeat after cancellations. If all letters disappear the expectation is $a^k$ for k integrations. The pulse changes the mean by minus twice that value.

There were 35 remaining receiver words requiring [second moments](repeated.py). In normalized traces let s=+1 for the same orientation of the two occurrences of H, and −1 for opposite orientations. Write $c=a/β$ for an innovation or 1/4 for a Haar root. Since $E[v_i v_j]=cδ_{ij}$, $E[w^2]=1-3c$ and $\sum_i e_i A e_i=A-4T(A)I$ for imaginary quaternion basis elements, the two recursions are

$$
E\,T(H A H^s B)=(1-3c+sc)T(AB)-4sc\,T(A)T(B),
$$
$$
E[T(H A)T(H^s B)]=(1-3c+sc)T(A)T(B)-sc\,T(AB).
$$

The second uses the scalar part of AB. Other trace factors are held fixed. Repeated free cancellation and these identities resolve [every remaining case](extra.log) with a strictly signed enclosure. The computation uses 180-bit Arb and 60 positive terms for each Bessel value, with a tail bounded by the last included term by the ratio test. Some repeated-letter means are negative. The arithmetic concerns the stochastic expectations conditioned on the choices, independently of Monte Carlo link values.

| d | N | Strictly later endpoint pairs | Nonzero mean change | Whole receiver strictly later | History changes there | Nonzero mean changes there | Orders with one or more |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 128 | 261,431 | 1,547 | 67,099 | 1,648 | 4 | 2/12 |
| 2 | 256 | 2,009,277 | 5,536 | 690,594 | 20,226 | 101 | 8/12 |
| 2 | 512 | 12,454,400 | 13,788 | 5,259,708 | 98,118 | 372 | 12/12 |
| 4 | 128 | 195,678 | 667 | 0 | 0 | 0 | 0/12 |
| 4 | 256 | 7,774,228 | 6,268 | 287 | 6 | 0 | 0/12 |
| 4 | 512 | 217,615,198 | 36,854 | 46,564 | 4,709 | 4 | 1/12 |

The whole-receiver test requires y strictly below the bottom of the measured diamond. The four 4D responses lie in replica 10, and their absolute changes sum to .011612879. At that size **4,705 of 4,709 history changes are invisible in the mean trace**. For all 1,997,918,291 remote pairs at this size the propagated source bit is absent. Remote means the receiver head is neither y nor above y. It includes earlier and incomparable heads. The zero follows inductively from the update and holds before averaging. It does not bound coordinate flight time or rule out information in higher correlators. The exhaustiveness is for this center intervention, these selected histories and these elementary fundamental receivers.

## Passive charged doublet

[An extension](probe.py) on replicas 0,1,2 at every size uses the parent's mass-one retarded series with color blocks. For d=2 let L carry the SU(2) matrices on covers and zero elsewhere. Sum saturated paths with $(I-L)^{-1}-I$ and divide each comparable block by the corresponding scalar path count. Use half of that mean as K. For d=4 use $K=\sqrt{\rho/6}\,L/(2\pi)$ with the supplied density. The response solves

$$
(I+K/\rho)G=K .
$$

All path sums terminate on a finite order. Frame changes conjugate each endpoint and composition cannot generate an incomparable pair. The [log](probe.log) checks order support, the inverse identity, arbitrary local frames and pure-gauge recovery below 10⁻⁹. For N=512 the per-history means of tr(G†G)/2 over comparable non-cover pairs range from .02788 to .02897 in 2D, versus .02700 to .02903 for the reducible rival and .1974 to .2016 for identity. In 4D the ranges are (6.68–7.13)×10⁻⁵, (6.74–7.14)×10⁻⁵ and (3.40–3.65)×10⁻⁴ respectively. Attenuation alone is a weak discriminator. The passive field has no sea feedback, no source of energy accounting and no demonstrated positive quantum transfer. A triangular inverse alone does not produce a dynamical determinant.

## Locality and emergence

The network uses two-cover comparisons, but the embedding reveals long reaches. At N=512 the shares of covers with time gap above .5 are 7.91% in 2D and 54.09% in 4D. Independently, spatial displacement above .5 occurs on 7.63% and 37.74%. For selected 4D diamonds 99.16% span more than .5 coordinate time from bottom to top. The generating diamond has duration two. No coordinates enter the color rule.

* **Time.** Order supplies precedence and depth for scheduling. A duration or a physical clock rate remains external. The passive mass and density normalization borrow generator units.
* **Distance.** Cover incidence and path counts are internal. The spatial displacement test uses the external embedding. Neither a physical length nor a string tension per physical area has been reconstructed.
* A fundamental metric with these same records remains allowed. Causal support, physical locality, spectral positivity and a shared limiting speed are separate tests.

Run `bash color/replay.sh` from LAW-0188 with the parent dependencies and Lean 4.19. This regenerates [histories](records.log), [masks](influence.log), integrations and probe results. [Lean](Retarded.lean) and [Z3](guard.py) check finite algebraic obligations. They do not formalize the entire causal construction, probability integrals, Monte Carlo or physical interpretation.
