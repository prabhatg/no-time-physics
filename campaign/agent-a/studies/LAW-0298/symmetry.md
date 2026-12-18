# A symmetry larger than intended

The original boundary term changes particle number by 32. Every hopping conserves it. A uniform phase $e^{2\pi i/32}$ on creation operators therefore survives, and its sixteenth power is fermion parity. Testing only its order-four subgroup misses an anomaly of the isolated chiral target.

## Conditional anomaly obstruction

Adopt the twisted Spin–ℤ₂ₘ backgrounds and no additional anomaly matching sectors. For n net same-charge left-handed Weyl fields of unit charge, [Hsieh, Eqs. 2.49–2.50](https://arxiv.org/pdf/1808.02881#page=18) gives two integrality requirements,

$$
\frac{(2m^2-2)n}{48m}\in\mathbb Z,\qquad
\frac{(m+1)n}{2m}\in\mathbb Z .
$$

The classification is external. [Lean](Wall.lean) proves the congruence equivalences for arbitrary integer n at the four listed m. [Z3](gates.log) excludes smaller positive solutions and checks witnesses.

| Number group | Required divisor of n | n = 16 | n = 48 |
|---|---:|---|---|
| ℤ₄ | 16 | passes | passes |
| ℤ₈ | 32 | fails | fails |
| ℤ₁₆ | 64 | fails | fails |
| ℤ₃₂ | 128 | fails | fails |

At n = 16 the last anomaly pair modulo one is $(5/8,1/2)$. Even the untwisted spin plus independent ℤ₃₂ test of Eq. 2.32 gives $1122\cdot16\bmod192=96$. Also, in the usual weak subgroup an instanton has one zero mode per weak doublet, four per family counting color. The common number rotation would give phase $e^{2\pi i4/32}$ per family. Preserving the weak gauge theory while explicitly violating this number symmetry would change the assumptions.

A standalone target of one 16 cannot match the full on-site symmetry of this finite-depth, vectorlike system by itself on these backgrounds. This obstruction applies at any g **if** the symmetry stays unbroken, can be coupled as specified, and no other anomalous degrees of freedom, topological response or inflow carry the discrepancy. A symmetry extension or a restricted set of backgrounds needs its own test. The divisor 128 is for same-handed unit charges. The eight projected corners instead cancel by opposite handedness. No new family count is inferred.

## Spin and gravity

In the reduced order-four theory a Spin–ℤ₄ structure uses a bosonic ℤ₂ class a with $w_2(TM)=a\smile a$. The mod-two obstruction to lifting the ℤ₂ transitions to ℤ₄ cancels the obstruction to lifting oriented frames to Spin. For a=0 one recovers the usual spin requirement. A nonspin example is the Enriques surface discussed by [García-Etxebarria and Montero](https://doi.org/10.1007/JHEP08(2019)003). Thus a sum over discrete geometries needs a specified admissible set, compatible lifts and a measure. If the coupled theory requires consistency on all such backgrounds, the anomaly must vanish for the combined system as a global obstruction, including mapping-torus tests. This is a condition on the field theory across backgrounds, not a demand to count sixteen geometries or select a periodic sign on one box.

## A concrete symmetry repair

The [exact construction](quartet.py) uses the even exterior space of five complex generators for the 16. Creation plus annihilation, and i times creation minus annihilation, give ten Euclidean Clifford matrices. Take C proportional to the product of the five imaginary matrices. On the even subspace the ten $C\Gamma_a$ are symmetric. Contract each with one up and one down creation field into $B_a^\dagger$ and form $\sum_a (B_a^\dagger)^2|0\rangle$. Imaginary factors square to −1 in the signed-integer computation. The independent check applies every one of the 45 spinor generators and all three spin generators to the four-form. All annihilate it. The primitive vector has 240 nonzero coefficients and squared norm 480. Call its normalized state q, and its particle-hole complement $\bar q$.

Use $G=(|0\rangle+|F\rangle+|q\rangle+|\bar q\rangle)/2$ in the [same cell projector](dynamics.md). This is an engineered local many-body interaction. It contains charge-four terms but is not a pure quartic Hamiltonian. It preserves Spin(10), spin and ℤ₄. Among the original number rotations only multiples of eight steps remain. The one-cell ground ray stays unique with odd gap g. Particle-hole symmetry and irreducibility give normal density $I/2$ while ℤ₄ forbids pairing. Both original and repaired isolated cells have the same diagonal zero-temperature one-particle resolvent $z/(z^2-g^2)$. Their [coherent quartet probabilities](records.md) differ.

**New analytical prediction.** At fourth order, four transfers through a repaired cap induce the survivor-number-changing vertex derived in [the uniform argument](uniform.md). In hopping units the annihilation coefficient before form factors is $-12q_{ijkl}/g^3$. The largest magnitude is $24/(\sqrt{480}g^3)$. The old cap gives zero. Each external leg brings $t(k)$, exactly zero at the desired origin. The unwanted corners couple. A nonzero interaction does not guarantee a gap. In particular the [spectral concentration bound](dynamics.md) survives this repair.
