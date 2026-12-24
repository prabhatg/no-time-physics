# Exchange as a finite information budget

## Start with histories before imposing statistics

Prepare n orthogonal input modes, one excitation each, and a number-preserving single-particle matrix U. At an ordered output list o, including repeats, put $a_g=\prod_i U_{o_i,g(i)}$ for assignment $g\in S_n$. The proposed statistical law replaces the choice of a Bose or Fermi amplitude at the outset by an overlap between records of alternative assignments. For output multiplicities $m_j$ use

$$
 P(o)=\frac{1}{\prod_j m_j!}
 \sum_{g,h}\overline{a_g} a_h K_n(g,h),\qquad
 K_n(g,h)=\chi(g^{-1}h).
$$

Count each output multiset once. The denominator accounts for its repeated ports. Positive semidefinite K gives positive semidefinite norms, with zero vectors quotiented out. Summing instead over ordered outputs and dividing by n! gives total probability one by column orthogonality and $\chi(e)=1$. Include losses as extra ports. Each party can observe ports, flags and calibrated phase settings. The assignment and the unobserved record are mathematical variables. Detecting which assignment actually happened can itself destroy interference.

### Four restrictions

1. **Interchangeability.** χ is central, positive definite, normalized and unchanged on adjoining unused inputs. This is consistency under extending a permutation by fixed points. It does not assert that postselecting the last outgoing particle leaves the previous experiment intact.
2. **Separation.** Disjoint permutations multiply. For separated, independently prepared interferometers with block diagonal U this gives exact factorization. This is a statistical cluster condition, weaker than relativistic locality.
3. **Subdivision.** For arbitrarily large odd m there exists a kernel of the same class with $\chi=\chi_m^m$ pointwise. The microscopic rule is to append independent copies of the assignment record, so overlaps multiply. No append operation reads a future output. This is a strong physical postulate. Identical copies of a negative exchange factor preserve its sign only at odd depth. Equivalently strip off a single sign character and subdivide the positive branch of the pair. A continuous semigroup starting at +1 cannot reach a negative real swap. No elapsed time appears in m.
4. **Bounded information.** For a uniform ensemble of the n! records, the von Neumann entropy $S_n=S(K_n/n!)$ in nats is at most $Bn$ with a constant B independent of n. The nonzero spectra of the normalized Gram matrix and the uniform mixture of pure record vectors coincide. The original hard dimension bound $\mathrm{rank}(K_n)\le D^n$ suffices with $B=\log D$. This entropy extension is an analytical strengthening of the frozen test. It is a constraint on the minimal pure record representation, including a purification if one is needed. It is neither the measured heat nor a bound on all laboratory memories. A reservoir storing source identities can violate it.

Use the **sign** of a pair fringe as the species input. For antibunching write $\chi((12))=-p$, $0<p\le1$. We do not supply p. There is a parallel positive branch. No spin representation, spatial dimension or dynamics forces a choice between them here.

## First deduction — the whole cycle law

Apply [Thoma's theorem](https://arxiv.org/abs/1005.5726) to each root after multiplication by the sign character, which preserves positivity. Consistency on all n defines a character on finite permutations of a countable set. Disjoint multiplicativity gives extremality. For a k-cycle with $k\ge2$ the twisted root has value

$$
 d_{k,m}=\sum_i a_i^k+(-1)^{k-1}\sum_j b_j^k,\quad
 a_i,b_j\ge0,\quad \sum_i a_i+\sum_j b_j\le1 .
$$

Let $a=\max a_i$. Then $p^{1/m}=d_{2,m}\le a$, hence $1-a=O(1/m)$. All other terms have total mass ≤ $1-a$, so $|d_{k,m}-a^k|\le(1-a)^k$. In particular $a^2=p^{1/m}+O(m^{-2})$. With k fixed the error from raising either expression to the mth power is bounded by m times the base error. Thus $d_{k,m}^m\to p^{k/2}$. The original law is independent of m. Undo the twist and multiply the disjoint cycles to obtain

$$
 \boxed{\chi(g)=\operatorname{sgn}(g)\,v^{s(g)},\qquad
 v=\sqrt p,\quad s(g)=|\{i:g(i)\ne i\}|.}
$$

The sign-free derivation gives the corresponding positive branch. At p=0 the logarithmic estimate was not used. With positive definite central odd roots and separated swaps the finite-rank argument in [the independent audit](math-audit.md) still excludes a zero swap under the hard bound. No claim about zero is needed to interpret negative data.

This form is familiar from [ordinary partial distinguishability](https://arxiv.org/abs/1707.02793). The proposed inference is from subdivision to this form, then from a storage condition to exact exclusion. No priority claim for a new representation theorem.

## Second deduction — the information cost is sharp

Independently mark each input with probability $1-v$. A record remembers the assigned positions of the marked inputs. For a fixed subset F, partition the n! assignments by agreement on these positions. Attach the sign to each vector. The conditional Gram matrix has entries ±1 within each class and zero between them. Using assignment maps from slots to inputs, mark **slots** so agreement means $g(i)=h(i)$ on F. With the inverse convention mark inputs instead. Averaging gives exactly K, since disagreement anywhere marked kills the overlap. This proves all-n positivity directly. In particular the all-marked term yields $K_n\succeq(1-v)^n I$. Any fixed nonunit visibility forces factorial rank even if that last eigenvalue bound is tiny.

For $j=|F|$, the conditional matrix divided by n! has $(n)_j=n!/(n-j)!$ equal nonzero eigenvalues, each $1/(n)_j$. Entropy concavity below and the entropy of an explicitly flagged mixture above give, for $J\sim\mathrm{Bin}(n,1-v)$,

$$
 (1-v)\log n!\ \le\ \mathbb E\log (n)_J
 \ \le\ S_n\ \le\ \mathbb E\log(n)_J+n h(v)
 \ \le\ (1-v)n\log n+n h(v)
$$

with $h(v)=-v\log v-(1-v)\log(1-v)$. The first inequality averages the largest j of the n logarithms, whose mean is at least the full mean. Thus

$$
 \boxed{\lim_{n\to\infty}\frac{S_n}{n\log n}=1-\sqrt p.}
$$

This is stronger than counting nonzero eigenvalues. A fixed small defect has a nonzero leading entropy cost. A uniform entropy density budget forces $v=1$. For finite n it only requires $1-v\le Bn/\log n!$. At a tiny putative symmetric weight $w=(1-p)/2$, the coefficient is $2w/(1+\sqrt{1-2w})\sim w$. The asymptotic bound has essentially no laboratory leverage at $10^{-43}$. The argument would fail for a law changing p with n, a budget growing with system size, correlated subdivisions or a restricted maximum number of particles. For an individual experiment B is unmeasured.

## Consequences and consistency

At the endpoint the sum is $|\det U_{o,\mathrm{in}}|^2/\prod_j m_j!$. Duplicate rows cancel. Two electrons can share a **spatial** orbital with opposite spin. Two cannot share the same complete spin orbital. The positive branch produces a permanent. A symmetric exchange weight for the pair is $\langle (1+T)/2\rangle=(1-p)/2$ for exchange operator T. This equals the ideal balanced two-port total grouping probability. No identity relates it in general to a forbidden atomic capture rate.

In first quantization the surviving states are exterior powers. An isometric exchange of input labels has eigenvalue −1 for every transposition. Injection from a source in mode f is exterior multiplication by f with its usual Fock normalization, removal its adjoint. In an orthonormal occupation basis insertion in an empty mode contributes the ordering sign and insertion in an occupied mode vanishes. Reversing two insertions reverses the sign. Couple source and target by a Hermitian hopping term so an attempted blocked transfer leaves the particle in the source. Total charge is conserved, including the source. A fresh input and a previously bound particle obey the same rule.

For a concrete local realization take a fixed lattice with nearest-neighbor $H=\sum h_{xy}c_x^\dagger c_y+\sum V_{xy}n_xn_y$ with h Hermitian and V real, finite range, and include the source and leads. With charge Q the incoming bond current is $J_{y\to x}=2Q\,\mathrm{Im}\langle h_{xy} c_x^\dagger c_y\rangle/\hbar$. The Heisenberg equation gives $Q\,d\langle n_x\rangle/dt=\sum_y J_{y\to x}$ and opposite bond currents cancel. Static H conserves energy. Switching requires work $\int\langle\partial_t H\rangle dt$ and supports absorb recoil. The lattice, Hamiltonian, rates, phase per action and finite-range dynamics are supplied. This is a local nonrelativistic completion of the endpoint, without deriving relativistic microcausality. An ordinary preparation with hidden tags admits this same completion on an enlarged mode space. No intrinsic nonunit deformation with a local electron current has been constructed.

The [Messiah–Greenberg selection rule](https://doi.org/10.1103/PhysRev.136.B248) follows here because a permutation-invariant Hamiltonian commutes with the projectors onto symmetry sectors. A bound electron cannot change sector. Independent injection can in principle test a different sector distribution in the larger system. The proposed endpoint supplies only the antisymmetric one. It meets the consistency test within the lattice scope and **fails B's nonzero-size requirement**. A genuine nonunit deformation without the information bound already lacks an independent local field realization here. Do not continue B's positive-signal gates by fitting an exponent.

## Which assumption does the work?

* With no sign observation the bosonic branch survives all four restrictions. This falls short of deriving the spin-statistics connection.
* Without subdivision even independent binary labels have entropy ≤ $2n\log 2$ and permit a continuum of p. Without separation a global sign/trivial mixture has rank two and can fake an arbitrary swap. The [finite separator argument](math-audit.md) supplies a second proof under hard dimension control.
* With unlimited recording space [ordinary input tags](physical-audit.md) reproduce all permutations. With finite capacity the endpoint is ordinary Fermi statistics. Perfect agreement at either point cannot establish a novel interaction.
* The arbitrary odd roots are not a harmless choice of units. In the diffuse branch at depth m an independent layer leaves an input unmarked with probability $v^{1/m}$. The probability of remaining unmarked after all layers is v. Requiring such a representation at unbounded depth forbids fixed finite palettes of label noise. This assumption, and the separation of intrinsic records from external apparatus, require independent tests.

## A stronger prediction for approximate storage

The exact rank counts arbitrarily small eigenvalues. Can we throw almost all of them away? Here is an exploratory extension that does not rely on the smallest eigenvalue. Let $0<v<1$, $u=1-v$ and $P$ be any projection of dimension R in assignment space. The conditional uniform spectra above imply

$$
 \mathrm{Tr}(P K_n/n!)\le
 \mathbb E\min\{1,R/(n)_J\}
 \le \Pr(J<j_*)+R/(n)_{j_*}.
$$

For $0<\epsilon<u$ take $j_*=\lfloor (u-\epsilon/2)n\rfloor$. If $\log R\le(u-\epsilon)n\log n$, both terms tend to zero by concentration and Stirling. Conversely keep the union of the conditional supports for $J\le(u+\epsilon/2)n$. Its span has dimension at most $2^n n^{(u+\epsilon/2)n}$ and captures mass tending to one. Thus even at fixed allowed missing weight between zero and one, the leading log dimension required is **exactly** $u n\log n$.

In particular any comparison density matrix of entropy ≤ Bn puts all but $B/\sqrt{\log n}$ of its mass on eigenvalues ≥ $\exp(-n\sqrt{\log n})$ by Markov's inequality. The preceding projection bound says the target puts vanishing mass there. Their trace distance (half trace norm) tends to one. This becomes a possible discriminator only with access to collective assignment coherences. Individual fringe errors do not bound that distance. These statements concern a uniform Gram ensemble, not an assumed thermal entropy of a gas.
