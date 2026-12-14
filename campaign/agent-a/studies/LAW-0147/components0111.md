# Fixed-geometry cubic obstruction at 0111

[Input model](../LAW-0146/method.md) · [Cubic tensor](cubic0111.csv) · [Quartic](quartic0111.csv) · [Full table](components0111.csv) · [1110](components1110.md)

Use the ordered invariant endomorphism basis of LAW-0146 and ordinary polynomial coefficients. For both geometries [cubic.py](cubic.py) solves $dz_{ij}=a_i a_j+a_j a_i$ for $i<j$ and $dz_{ii}=a_i^2$. It checks the equation on unreduced cochains. Put $a=\sum u_i a_i$ and $z=\sum_{i\le j}u_i u_jz_{ij}$. With correction $-z$, the obstruction up to a common minus sign pairs with each basis vector as
$$O_i=\operatorname{Str}_{\mathrm{top}}(a_i(az+za)).$$
The dual evaluation precomputes complementary indices, exterior masks, degrees and chart faces. This is a contraction of all terms, without sampling directions. The trace pairing is nonsingular by [limit.py](limit.py). Vanishing quadratic products in cohomology make the answer independent of the quadratic primitive. Each cubic CSV row gives output index, sorted triple and coefficient. The quartic files give sorted quadruple and coefficient for $P=\sum u_i O_i/4$. The code checks $\partial_i P=O_i$ term by term and reconstructs the earlier failed vectors. This sign convention gives the bundle contribution $-P$ in [the mixed equations](limit.md).

## Reduced affine components over the complex numbers

|Dimension including ten free coordinates|Generic linear ranks L,Q,Qc|Count|
|---:|---|---:|
|20|2,0,0|1|
|18|3,0,0|2|
|17|3,0,0|6|
|17|3,1,1|2|
|17|4,1,1|4|
|16|3,1,1|2|
|15|3,2,2|2|

The [table](components0111.csv) identifies each maximal closure by a blank last column. Other entries give all strict containments. [closure.sing](closure.sing) defines each ideal by generators and pivot saturation, so the table can be checked separately from component discovery. The generic limit plane lies inside the 20-dimensional component. Extra tangent coordinates there need not extend to finite solutions.

1. Change variables to $u_3=a_3+a_5,u_5=a_3-a_5$ and likewise for 9,11. Keep other indices. [charts.py](charts.py) verifies a three-dimensional torus grading of P. Bits from low to high indicate nonvanishing of 16,23,17,22,24,25. Differentiate before imposing any zeros. Independent nonzero pivot weights can be scaled to one over the complex numbers. On the 64 charts discard primes contained in any other forbidden coordinate hyperplane.
2. Use Singular minimal associated primes over the rationals, with the following exceptions. The all-nonzero chart uses a stronger unit-ideal test with [three pivots](torus.in) and the other three unrestricted. For 26 and 37 [incidence.py](incidence.py) eliminates two zeros and a linear relation. The residual equation is $M(b)v=0$ for a three-by-three matrix on a four-dimensional base. There is one additional free parameter. The zero section and the closure of the kernel over the rank-two locus each have dimension five. The primitive quadratic determinant has nonsquare discriminant, giving a geometrically irreducible hypersurface. The rank-one base is finite by minors and rank zero is impossible. These exceptional fibers are too small to be extra components by the three-equation height bound.
3. For the rational primes, geometric irreducibility can also be checked on dense opens. The nonlinear chart 4-2 has $a_{15}=x,a_1=y,a_5=y^2/x,a_3=x^2/(4y),a_9=3ya_{21}/(2x)$, and 8-3 exchanges the factors. On 5 and 10 use the three linear rows numbered 3 through 5 in the slice outputs on columns (7,9,11,21) and (1,3,5,15) respectively. Generically they have rank three. Substituting their one-dimensional kernel kills the remaining rows. The other elementary charts reduce by linear elimination and irreducible quadrics. The integral homogeneous lifts ensure that pivot rescaling introduces no extra choice of root.
4. [closure.py](closure.py) lifts the generators by solving the weight equations over the integers and removes pivot divisors by successive ideal quotients until equality. It checks dimensions, containment in the gradient zero set and pairwise inclusion by reduction. The 39 closures leave 19 maximal ones. All give zero for the leading geometry quadratic. [report0111.py](report0111.py) reads the ideal reductions. This is a computer algebra calculation, without a kernel proof of primary decomposition.

The [coupling table](couplings.csv) has two lepton blocks with determinants proportional to $u_{13}u_{17}$ and $u_{19}u_{22}$. Free variables 12 and 18 give each at least one generic pivot. The remaining column contributes one iff 24 or 25 is generically nonzero. Both color ranks count the nonzero groups (23,24) and (16,25). Thus testing variable membership suffices. Rank cannot increase on a closed specialization of any component. [An explicit point](witness.log) attains seven with Hessian rank eleven. The bound concerns first-order masses along allowed tangents. A higher-order mass can have a vanishing linear term. Neither this witness nor the cubic zero set establishes stability or all-order integrability.
