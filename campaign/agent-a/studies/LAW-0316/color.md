# Coherent screening in a reduced color model

## Static envelope from the same matter cost

Pin representation r on the two exterior segments. For n interior segments of lengths $a_i>0$ totaling R use a flux label $(p,q)$ per segment and the Hamiltonian
$$
H_0=\sigma\sum_i a_i t(s_i)+M\sum_{i=0}^n d(s_i,s_{i+1}),\qquad H=H_0-\kappa\sum_{i=1}^n A_i.
$$
Here $s_0=s_{n+1}=r$, $t=(p^2+pq+q^2+3p+3q)/4$, and A connects nonnegative labels by fundamental and conjugate steps $\pm(1,0),\pm(0,1),\pm(1,-1)$. Graph distance is $\max(|\Delta p|,|\Delta q|,|\Delta p+\Delta q|)$ since one step changes each listed coordinate by at most one, and opposite signs can be canceled before finishing the residual steps. The wall pays M per step. Triality differences telescope and single-link changes give opposite changes at its ends. This is an independently specified reduced Hamiltonian, with stacked walls and equal hopping amplitudes. It discards magnetic indices, intertwiners, additional matter channels, spin and statistics. It is **not** full SU(3) gauge theory. Compare [the loop-string-hadron formulation](https://arxiv.org/abs/2212.04490).

The pinned isolated wall costs M and the pinned fundamental electric energy per length is σ. At zero hopping choose a visited label s of lowest tension. The entire string costs at least $\sigma R t(s)$ in electric energy. Both walks from the exterior cost at least $M d(r,s)$. The constant word s attains the sum. Thus
$$
V_r(R)=\min_s [\sigma R t(s)+2M d(r,s)].
$$
At budget j, coordinate overshoots can be clipped to the initial label, reducing cost and tension. Remove j units from the coordinate sum until reaching zero, always from the larger coordinate to keep it as balanced as the initial upper bounds permit. A transfer toward balance strictly improves tension if the difference exceeds one. Successive drops $(2p+q+2)/4$ for $p\ge q$ decrease strictly. Each intermediate segment of the envelope is visible. The final crossing is $2M/\sigma$ for all nontrivial sources in this model. In $x=\sigma R/M$ the triplet switches at 2, octet at 8/5 and 2, sextet at 4/3 and 2. An extra direct adjoint wall costing $1.5M$ moves the octet directly to a plateau at $x=4/3$ without changing the calibrated triplet. [Exact check](exact.py) uses breadth-first distances and integer min-plus transfer for 45 sources. Lean proves the two-path lower bound and tension algebra conditional on the distance and minimum hypotheses.

## Why segmentation changes the transition time

At an isolated adjacent uniform crossing r→s with $\sigma R(t_r-t_s)=2M$, let $x_i=\sum_{j\le i}a_j/R$. At minimal perturbative order n each segment flips once. If the already flipped subset S consists of b runs it costs
$$
E(S)=2M(b-\sum_{i\in S}a_i/R).
$$
All proper nonempty subsets cost positive energy. Equivalently each internal cut costs $c_i=2M(1-x_i)$ for daughter-parent and $d_i=2Mx_i$ for parent-daughter. Sum the bond identity in Lean. The endpoint contributions follow from $x_0=0,x_n=1$.

**Tree identity.** For a tree with strictly positive directed cut costs, sum over all vertex permutations the products of reciprocal cut energies after each nonempty proper prefix. The answer is the product of $1/c+1/d$ over edges. To prove it, remove a leaf and fix the old permutation. Insert the leaf before its parent. The first slot has relative factor $1/c$ because the old empty prefix costs zero. Including one more possible slot through an old cut of cost e scales the previous sum by $e/(e+c)$ and adds $1/(e+c)$. This fixes $1/c$. In reverse order the slots after the parent give $1/d$. Summing over old permutations and inducting from the single vertex proves the formula. Lean proves the list recurrence for arbitrary nonnegative prefix costs and the finite weighted sum step. The permutation decomposition and graph induction are analytical. Rational subset recursions verify uniform, irregular, reversed and shuffled paths and branching trees up to 12 vertices. A triangle with unit edge costs gives 3/2 instead of 8, so a cycle is a real obstruction.

Consequently the leading magnitude of the off-diagonal element is
$$
A=\frac{\kappa^n}{(2M)^{n-1}}\prod_{i=1}^{n-1}\frac1{x_i(1-x_i)}
=\frac{\kappa^n}{(2M)^{n-1}}\frac{n^{2n}}{(n!)^2}\quad\text{for uniform widths in the last equality}.
$$
Equivalently integrate over relative flip times. Each ordering gives a positive orthant of inter-flip dwell times with integral equal to its reciprocal energy product. On a tree the independent edge time differences have unit Jacobian after fixing one root time. Each two-sided integral gives the same factor. For the octet the two conjugate daughters are degenerate. In the conjugation-even space the coupling is $\sqrt2 A$. The odd mode is dark to the initial octet. The dynamical gap at the **retuned** crossing is therefore predicted to leading order by $2A$ or $2\sqrt2 A$ respectively. This expansion is at fixed n and fixed positive fractions.

**Nonuniform limit.** Split a segment of the same length and two identical sublengths in different exterior contexts. Preserving A requires $\kappa_1\kappa_2=2M x(1-x)\kappa$. For a midpoint at global x=1/2 versus 1/4 this is impossible for a universal length-only nonzero rule. Two independent continuous marked cuts have expected log product 4 but infinite expected product by the endpoint singularities. For two distinct sorted integer ranks among N use fractions $j/(N+1)$ and write $f_j=1/[x_j(1-x_j)]$. The finite mean is $[(\sum f_j)^2-\sum f_j^2]/[N(N-1)]$, growing as $4\log^2 N$. The [rank experiment](clock.log) uses two randomly labeled events in a diamond as this partition, not a derived equilibrium rod. Large raw sample means carry no ordinary population SE. In a binary two-segment control at $\kappa=.02$, moving the first cut to .0001 gives a predicted gap 4.0004 but actual retuned gap 0.02660. Near-degenerate intermediate states invalidate perturbation theory. No divergent physical rate follows.

## Direct quantum evolution

In units $M=\sigma=1$ diagonalize three-segment Hamiltonians truncated at $p+q\le3,4$. Search a ±0.06 window about each first crossing. No normalization to the answer. At $\kappa=.008$ with equal widths the numerical results are

| Source | Retuned R, cut 3 | Gap | Leading prediction | Upper bound on daughter probability at bare R, any time | Daughter probability at tuned half-period |
|---|---:|---:|---:|---:|---:|
|3|2.00005505|5.26831e−6|5.18400e−6|0.009073|0.999450|
|8|1.59999537|7.65921e−6|7.33128e−6|0.635694|0.999073|
|6|1.33322641|5.27516e−6|5.18400e−6|0.001081|0.999303|

The leading ratios at .004 are within 3%. With cutoff 4, the .008 half-period lower bounds are 0.9711, 0.9619 and 0.9702. The triplet half-period is about 596,319 inverse-energy units. No claim of having built a clock coherent for this long. Bounds are evaluated numerically. For the bare test sum the absolute spectral contributions to each destination amplitude before squaring. For the tuned test retain the low doublet at $t=\pi/\Delta$ and subtract the conserved omitted norm from its destination norm, flooring at zero. At cut 3 a direct dense matrix evolution checks the result. On the triplet at the tuned time the electric, matter and kinetic components are approximately 0.000603, 2.000083 and −0.000632 versus initial energy 2.000055. Octet and sextet first convert to partially screened fields. At R=3 ground energies minus vacuum are 1.99989, 3.99983, 3.99989. This static plateau alone does not imply efficient conversion from the unscreened initial state. [Spectrum](spectrum.log) · [Independent controls](detune.log).

At bare resonance second-order shifts $-\kappa^2 G$ come from the reciprocal one-hop excitation costs. The predicted triplet length correction in these units is $+(73/85)\kappa^2$ on the full graph and $-(9/8)\kappa^2$ for the two-label truncation. The latter shares both the static calibration and leading off-diagonal element yet reverses the shift. The [exact denominators](exact.log) show why. A second rival changes one hopping sign around a triangle, retaining the initial transition probabilities through second order. For closing edge $-\epsilon\kappa$, the return difference (+ minus −) has coefficient $-\kappa^3(d_1+d_2)/3$ at fourth order. [Two corrections](correction.md) preserve the initial orientation and sign failures. The incorrect sextet daughter has probability bounded above by 0.000215 at the stated tuned test.

The electric component initially **increases**. Its second-order coefficient per link in units $a\sigma\kappa^2$ is $\sum_{s\sim r}(t_s-t_r)$, giving 7/4, 3/2, 7/4. Cutoff 2 gives −2 and −7/4 for the latter two, even reversing the sign. Including the kinetic term restores total conservation. At fixed n the probability off the initial constant word is at most $(E_{\rm initial}+6n|\kappa|)/(2M)$ by minimum wall cost and hopping norm. This permits heavy decoupling despite initial curvature independent of M. See the two-segment heavy scan.

### Continuum caution

With an assumed isotropic Euclidean wall action $2\pi M r-\pi \Delta\sigma r^2$, the stationary radius is $M/\Delta\sigma$ and exponent $\pi M^2/\Delta\sigma$. Use released tension, for example $qE-q^2/2$ for a unit-normalized electric field. A distinct propagation speed v changes that exponent by $1/v$ in the dispersion model $\epsilon^2=M^2+v^2p^2$. A pinned M need not be a mobile gap. The binary chain corresponds to a transverse Ising interaction with coupling M/2, whose kinetic scale is independently supplied. Real coherent oscillations at fixed length do not establish an irreversible Schwinger rate. See [spin-chain dynamics](https://arxiv.org/abs/1911.11382) and [false vacuum decay](https://arxiv.org/abs/2107.10176).
