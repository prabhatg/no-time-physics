# Four separated measurements

## Model and decision rule

Use [the inherited action](../LAW-0283/strong.md) at unit scalar mass, zero applied phases and unrestricted independent Spin(4) Haar links. The weight is exp(t⁴V+KR), t positive. Here K stays fixed and finite, or more generally K/t² tends to zero. Set X=t² f·f on a short ray. Reflection θ reverses the fourth coordinate, conjugates coefficients and includes the Clifford compensation of [LAW-0284](../LAW-0284/reflection.md). Real dot products are even. The supplied geometry is a four-dimensional Euclidean periodic complex. No Lorentzian time, causal order or absolute unit has been recovered.

For odd h set F(h)=(½,½,½,h+½), y=(000,011,101,110). Let S(h,u) be the sum of X from F(h)+u to (yᵢ+u,h) with fixed real weights wᵢ. Here u translates spatial coordinates by an integer vector of even sum. Choose four increasing positive odd heights with h₃+½<N/2. For N=16 use 1,3,5,7. Take A=S₀ and B=S₁ S₂ S₃ with shifts below. The four supports in θA times B and the six in θB times B are all distinct and strictly interior. All gaps can grow by increasing the period and the odd heights together.

Measure a=⟨θA A⟩ and d=⟨θB B⟩. Hold out c=⟨θA B⟩. Any positive transfer with the stated reflection requires c²≤ad. The [Lean proof](Transfer.lean) includes a null-vector case and a finite error test. No inference from a coincident Grassmann power is needed.

## Why the two diagonals vanish

Write n=N⁴/2. Scale unnormalized moments by t⁻⁸ⁿ. In the leading coefficient with K/t²→0 only central volumes survive. A volume uses four old generators, a mark two. All marks are sign even on their own links. Haar parity and center capacity allow only a doubled identical volume facet or none at each occupied center. Thus 8j=2b for b marks and n−j doubled stars. Two and six marks fail. Four marks leave exactly one vacancy per old class, the four residue classes modulo two identifying bitwise complements. Each doubled star fills one pair per class and each mark fills one pair. The unmarked coefficient Z₀=Gₙ/75ⁿ is strictly positive by the [Euler coloring](../LAW-0283/strong.md). For fixed K, a,d are O(t⁻⁴). In this counting a curvature costs at least two old generators and comes in even numbers. It cannot change the four-mark constant at fixed K.

## Why the overlap survives

A specific filling suffices. Use the integer centers with even coordinate sum. For spatial direction j choose the positive spoke when coordinate j is even and the negative otherwise. Initially choose the positive fourth spoke on columns y₁,y₂,y₃ and the negative on all others. Every old site now has degree four. Remove the stars at 0 and (1,1,1,1). Add the center (½,½,½,−½) with its orthogonal rays to the three positive spatial unit vectors and (1,1,1,0). The four missing tips are at (y₀,−1) and (yᵢ,1) for i=1,2,3. Reverse vertical rays in column i at even heights 2,4,…,hᵢ−1 with the sign of that tip. The holes now occur at the target heights. The changes are on distinct columns and do not wrap.

Add one marked ray to each hole. Each new marked center is distinct from the active ones and has degree one. Join all four to one auxiliary vertex. Orient closed Euler tours and delete the auxiliary edges. Color original edges by direction relative to their center. This yields degree two per color at full vertices and degree at most one at a marked center. The [chiral determinant rule](../LAW-0282/gas/README.md) gives positive weight. Every other allowed graph has nonnegative weight at this order. Each selected distinct mark gives 8 and each doubled star 1/75 before the color weight.

## No cancellation for sparse or signed weights

Order the four labels as a,b,c,d with the nonzero entries first. To land a chosen leaf i on target j translate its center by yⱼ−yᵢ. Use this table in target order a,b,c,d. The singleton always occupies target 0, whichever column that is. A fixed translation acts on the class labels by addition in the four-element group of even spatial parities.

| Nonzero weights | Chosen leaves | Class-cover terms | Weight of every surviving term |
|---:|---|---:|---|
| 1 | a,a,a,a | 1 | wₐ⁴ |
| 2 | a,b,a,b | 4 | wₐ²wᵦ² |
| 3 | a,b,c,a | 6 | wₐ²wᵦw𝒸 |
| 4 | a,b,c,d | 24 | wₐwᵦw𝒸w𝒹 |

For two weights, the last two translations agree modulo two and interchange the two class pairs. For three, the first three positions exhaust the original support. The fourth position must hit the missing class. The table counts class covers, without assuming each admits a filling. At least the chosen one does. Consequently |c₀|≥8⁴·75·|weight|/Gₙ. For uniform unit weights spatial symmetry supplies all 24 fillings. [Enumeration](packing.log) checks every support, order and translated target on three boxes. The general proof uses the construction above.

The limiting Gram matrix has diagonal zero and cross c₀≠0. Its eigenvalues are ±|c₀|. By continuity the sign persists at sufficiently large finite t for each fixed geometry and weighting. There is no volume-uniform threshold here. Multiplying readings by a common nonzero factor, changing the signs of the couplings, or subtracting constants in a unital algebra cannot rescue positivity. A quotient identifying A with zero would erase its overlap with B. A projection between readings must change at least one tested moment. This constrains transfer without assuming a microscopic transfer operator has been constructed.

As concrete tensor probes, use the off-diagonal spatial xy and xz contractions on the half-center rays. Up to scale their weights are (+,−,−,+) and (+,−,+,−). Each has full support. For propagation along z the usual xy and xx−yy pair already lacks its second channel because x²=y² on these spokes. These are local shear tests. No momentum pole is inferred.

## Positive calibration rival

For a>0 and d≥a³ use a static scalar of magnitude (d/a)^(1/4) with probability √(a³/d), equally likely signs, and zero otherwise. Identity transfer matches both diagonals and gives c=√(ad). At a=d=0 the silent control matches both and gives c=0. For general nonnegative diagonals two independent effective channels with collinear states also attain that bound, at the cost of dropping the product rule. A hidden correlated readout could violate a naive independence assumption. No positive Hilbert-space transfer can violate this inequality for the specified states. All these tests use formal insertions. No laboratory trial was performed.
