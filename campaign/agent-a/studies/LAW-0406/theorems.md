# Two kinds of rank and the missing constraint

[General Lean proof](Work.lean) · [Axioms report](Work.log) · [Exact calculation](charge.py) · [Results](charge.log) · [Z3](gates.py) · [Global review](global.md) · [Physical review](physical.md)

## I. Exchange rank, arbitrary finite port number

Follow [0103](../LAW-0103/README.md), [0104](../LAW-0104/README.md), [0379](../LAW-0379/README.md) and [0405](../LAW-0405/theorems.md). Let $n\ge1$ and take any set of integer rows with zero sum. Weights are real. Write $S$ for the **real span** of the rows and $T$ for the sum of coordinates. Then

$$
\{\text{conserved weights}\}=\mathbb R{\bf1}
\quad\Longleftrightarrow\quad S=\ker T
\quad\Longleftrightarrow\quad\dim S=n-1.
$$

If the span is full in the zero-sum hyperplane, test the weight on each difference of coordinate vectors. Conversely, if a zero-sum vector lies outside the span, take its class in the quotient by S. At least one coordinate functional of that quotient detects it. Pull back the functional and evaluate on the unit vectors to get a conserved nonconstant weight. The sum map is onto, so its kernel has dimension n−1. For $n\ge2$, rank at most n−2 gives a nonconstant conserved weight. A sufficiently large constant shift makes all weights positive while retaining this property. The proof addresses real weights. For example (2,−2) spans the real zero-sum line but does not generate its integer lattice.

Lean checks the quotient argument, the coordinate formula, dimension, both equivalences and the insufficient-rank corollary. Positivity by shifting is the elementary finite argument above. This is linear algebra, with general formal coverage added to LAW-0405. It assumes calibrated additive transfers, exact independently measured conservation and no omitted port. It supplies neither time nor an action scale.

## II. Does the matter action fix a different conserved quantity?

A gauge charge assigns a weight to each field. Every monomial with a nonzero, fixed coefficient has a signed row counting fields minus conjugates. Such rows need **not** sum to zero. Use their common kernel, without assuming the vector of ones is in it. Vanishing anomalies add further restrictions. The question is whether the photon direction is fixed after one overall unit.

[0297](../LAW-0297/content.md) already **assigned** the usual hypercharge table. With that table neutrality follows by substitution. To ask if it was necessary, retain the nonabelian representations, chiral 16 per family, family-universal charges, four ordinary Dirac Yukawas, a single Higgs doublet with a neutral lower component, the discrete transformation of [0298](../LAW-0298/matter.md) and its Spin(10)-invariant contact. Retain the conventional diagonal quotient and the spin backgrounds in [global.md](global.md). Remove the continuous charge assignment. Calling the sterile field a full gauge singlet, rather than specifying just its color and weak representations, would put in zero charge. No bare Majorana mass, charge-two condensate, new dark-number law, prescribed unified breaking vacuum or light extra sectors. The optional sterile pair was already removed as a baseline assumption in [0299](../LAW-0299/README.md).

The continuum ambiguity with a right-handed neutrino is [Babu and Mohapatra's prior result](https://doi.org/10.1103/PhysRevD.41.271). [Hucks](https://doi.org/10.1103/PhysRevD.43.2709) treats the global group and restrictions on representations. The singlet field and adjustable Higgs character matter here. [Heeck and Rodejohann](https://arxiv.org/abs/1306.0580) already give lepton-number violation by four with Dirac neutrinos. We test the specific interaction of this project and the lattice of embeddings it permits.

Use left-handed columns $Q,u^c,d^c,L,e^c,N^c,H$. Up, down, charged-lepton and neutrino Yukawas set respectively $q+u+h=q+v-h=l+e-h=l+n+h=0$. Mixed weak cancellation sets $3q+l=0$. These five independent rows leave the two vectors
$$
y=6Y=(1,-4,2,-3,6,0,3),\qquad b=3(B-L)=(1,-1,-1,-3,3,3,0).
$$
The color, mixed gravitational and cubic sums $2q+u+v$, $6q+3u+3v+2l+e+n$ and $6q^3+3u^3+3v^3+2l^3+e^3+n^3$ vanish identically for any linear combination. The weak doublet multiplicity is four per family.

**Actual contact.** [Original executable](quartet.py) is a byte copy of [0298](../LAW-0298/quartet.py). In its exterior basis label three generators by color and two by weak indices. The empty state is Nᶜ, color pairs uᶜ, weak pairs eᶜ, mixed pairs Q, and the four-index states dᶜ or L according to which index is absent. Count orbitals separately for both spin labels. All 240 nonzero amplitudes give seven distinct rows, rank four, all orthogonal to y and b. The full cell, complementary state and resulting projector preserve these directions. Diagonal hopping and external parallel transport respect the assignment. The combined rank stays **five**. The induced interaction of [0298](../LAW-0298/uniform.md) inherits this invariance even when nonzero. A change of four occupation numbers need not change B−L. The independent subgroup argument gives the same result without the enumeration.

## III. Quantization versus selection

Normalize the compact circle to primitive integer weights. In the conventional quotient, $r=q\equiv1\bmod6$ and $h=3d$ with d odd, taking positive d by convention. Solving the rows gives
$$
w=(r,-r-3d,-r+3d,-3r,3r+3d,3r-3d,3d)=d y+(r-d)b .
$$
These are the usual residues modulo six. The gcd is $\gcd(r,3d)=\gcd(r,d)$, hence take coprime r,d. After symmetry breaking the vector-boson normalization of the electromagnetic generator is $T_3+w/(6d)$. In those units the proton and electron cancel, the neutron has $(r-d)/(2d)$ and the electron has $-(r+d)/(2d)$. For a nonzero electron charge,
$$
|\delta|=|q_n/q_e|=\frac{|r-d|}{|r+d|}.
$$
In the near-standard branch $\delta=q_n/|q_e|=(r-d)/(r+d)$. [Physical review](physical.md) tracks the antineutrino, nuclei and weakened W charge. Calibrating both the electron and W charges equal would already set the result.

**Sharp bound.** A nonzero difference between odd integers has magnitude at least two. Hence $|r+d|\le |r-d|+2d\le(d+1)|r-d|$. For a hypothetical strictly positive magnitude below $1/C$ with C a positive integer, necessarily $d\ge C$. The pilot's fixed d=1 bound is stronger, 3/4, since r−1 is a multiple of six. Neither condition is an empirical inference.

|Case, t a nonnegative integer|r|d|Signed δ|Role|
|---|---:|---:|---:|---|
|Ordinary|1|1|0|Null|
|Earlier pilot|6t+7|6t+1|3/(6t+4)|Primitive sequence|
|New positive|6t+7|6t+5|1/(6t+6)|Attains the bound|
|New negative|6t+1|6t+3|−1/(6t+2)|Opposite sign near zero|

For the two new families gcd is one because r and d are odd and differ by two. Their Nᶜ weights are fixed at +6 and −6. The [independent proof for the pilot](global.md) extends verbatim in the following respects. Its kernel calculation uses only coprimality, r congruent to 1 modulo six, and odd d. Its center-disjointness calculation uses only coprimality and odd r,d. Its discrete phase check uses $w-y\in6\mathbb Z^7$. All hold for both families. Thus each subgroup lifts with the same kernel and discrete action, and the 16 anomaly pulls back to zero under the cited bordism input. An independent scan over **404** primitive pairs with $1\le d\le41$, $-59\le r\le61$ enumerates every possible central coincidence by exact phases, finding precisely six kernel elements apiece and no additional overlap. The scan checks the proof, without replacing it.

The circle changes direction inside Spin(10). Changing the winding changes an embedding and a physical ratio, not just its units. A specified unified gauge kinetic term, Higgs sector and breaking dynamics, additional line spectrum, or the literal real-valued charge table would give a stronger problem. We establish compatible representations, local vertices and anomaly tests for the stated backgrounds. No full nonperturbative chiral completion, unique vacuum on all manifolds, or electroweak precision fit follows.

## IV. What would close the freedom?

Within the two-dimensional charge plane, **one independent mandatory vertex** neutral under y and charged under b suffices, and without another independent restriction the examples survive. For instance $(N^c_1 N^c_1)(N^c_2 N^c_2)$ with spin contractions and distinct flavors preserves the discrete symmetry. If present with a fixed neutral coefficient and no compensating field, it gives $4(3r-3d)=0$. Its presence cannot be deduced from the existing contact. A Majorana term gives a related linear constraint but violates this branch. A justified upper bound on d plus an independently measured small charge could infer zero conditionally. The upper bound would be new information.

**Proof boundary.** Lean verifies the displayed rank statements, gap inequality, threshold, attaining identity, forced-vertex implication and an equal-evidence scalar identity. SymPy checks the original cell, polynomial anomalies, charge arithmetic and examples. Z3 checks finite or integer implications and counterexamples. The group map and anomaly argument are analytic, relying on the cited external results. No solver certifies those physical premises. Accept the negative result and stop the derivation search.
