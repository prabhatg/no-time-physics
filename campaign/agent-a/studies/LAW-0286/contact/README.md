# Exploratory contact test for equal scalar sums

The uniform pair has positive norm in the separated angular test. A further obstruction appears if the algebra also contains **powers at the same spacetime support**. The two sides of the reflection are still strictly disjoint. This test cannot decide an algebra restricted to distinct measurement events. It was developed after recognizing the scalar escape in the angular test.

[Exact checker](check.py) · [Packing](packing.txt) · [Output](check.log) · [Parent strong limit](../../LAW-0285/separation.md) · [Chiral coefficients](../../LAW-0282/gas/README.md)

## A box of side four

Use the same zero-phase action, fixed finite K and t tending to infinity first on a fixed box. Write n = 128 for the old-site count. At a spatial half-integer center of height 1.5 let S be the equal sum of X over its four rays to the old sites of height 1. Allow spatial translations and cubic rotations. In particular a quarter turn about the time axis in a spatial coordinate plane reaches the other spatial center parity. Each positive-side observable uses only heights 1 and 1.5, away from both reflection planes at 0 and 2.

Choose 30 centers for state A and 30 for state B. Each state is the product of S⁴ at its own centers. The certificate gives A in the positive half and θB in the negative half. At height 1, all 32 old tips except spatial positions 000 and 011 occur in the support of A. For B the two exceptions are 101 and 110. Each tip corresponds to one of the four parity classes modulo complementation. Reflection preserves these classes.

Every term in A has 120 marks. An old site has eight Grassmann generators, so its capacity is four marks. Thus any nonzero term must fill all 30 accessible tips exactly. The class counts in A are (28,28,32,32), and those in B are (32,32,28,28). This forcing works even when some terms in the raw expansion put multiple marks on the same edge.

At leading order each doubled volume star fills one slot in every class. The marked center is full already, and elsewhere only doubled identical volume facets survive. There must be 68 such stars because 240 marks take 240 of 512 old slots. Each class has 128 slots. The two diagonal matrix entries vanish since neither doubled count vector is constant. The cross term has exactly 60 marks per class.

## A positive cross term

Choose one tip at each marked center and all four copies of the corresponding X there. The certificate matches all 60 marked centers bijectively to the 60 visible tips across the halves. This term in each fourth power has multinomial coefficient one. Each of its edges isolates a full old site and center. The highest source term is r⁸ with coefficient one, equivalently two powers of the squared radius per chiral lift. Applying the four-dimensional radial Laplacian four times gives 8·10·6·8·4·6·2·4 = 737280.

The certificate assigns 68 distinct remaining centers one legal orthogonal star each. Every unmarked old site and occupied star has degree four. Orient Euler tours to obtain two incidences of each color at every such vertex. The chiral coefficient is positive. Each doubled star carries 4!·2⁴/(2·120²) = 1/75. All other allowed leading terms are nonnegative by the same radial determinant expansion, even for repeated edges. Consequently the unnormalized cross term after dividing by t^(8n) is at least 737280⁶⁰/75⁶⁸. The leading partition is positive. The normalized two-state Gram determinant is strictly negative, also for sufficiently large finite t on this box by continuity. No bound uniform in volume or physical continuum conclusion follows.

## Larger boxes with both orientations

For N = 4m with odd m, repeat the crossing configuration periodically in every direction. The lift repeats **displacements**, including those crossing a cell boundary. Every star and occupied tip has the same incident edges as in the base cell. Positive-half marks define A and the reflections of negative-half marks define B. This extension uses both vertical orientations of S inside each half when m exceeds one.

The positive half contains (m+1)/2 layers of the first pattern and (m−1)/2 of the second, with m³ spatial copies per layer. Its forced counts are 30m⁴−2m³ in each of the first two classes and 30m⁴+2m³ in each of the others. The other half has the reversed counts. The lifted crossing term again survives with 68m⁴ stars. Even m loses this imbalance. The construction uses extensive powers and does not move all supports far from the planes.

## Reproduction and certificate format

Run `python check.py | diff -u check.log -` from this directory with Python assertions enabled. The checker uses only the standard library. It checks periods 4, 12 and 20. The general lift and determinant interpretation are analytical. A binary feasibility search with SciPy HiGHS found the small-box assignment. Each candidate is either a center paired to one visible old site or a legal facet on the remaining sites. Impose at most one choice per center, coverage one per visible site and four per remaining site. The supplied exact witness makes the search unnecessary for replay.

In each token the first four digits are doubled center coordinates modulo eight. A three-digit suffix gives the matched spatial tip in ordinary coordinates, at height 1 for center height 1.5 and 3 for 2.5. A four-bit suffix instead selects one sign per star axis, one for positive and zero for negative. At integer centers use the four positive coordinate axes. At half centers use the four doubled directions with first component +1 and remaining components ±1, ordered lexicographically after retaining only old endpoints.
