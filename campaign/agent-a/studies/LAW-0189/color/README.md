# Color exchange at true total momentum

**Equal axes and identical coarse links do not force a common moving-pair dispersion.** Three four-axis symmetric backgrounds give the same scalar gradient ratio one, the same coarse links and the same bare parameters. Their small-momentum threshold speeds are 1.000004, .758932 and .260525. The second background has genuinely noncommuting curvature. A second comparison keeps even the individual fine plaquette traces fixed and still separates the speeds by over 3%. Projecting to equal momentum sharing produces exact pair-versus-leg agreement in every example.

These are conditional counterexamples to a kinematic inference. The backgrounds cost very different Wilson actions. This is **not** evidence for unequal vacuum light cones. The heavy branches remain at the cutoff. A separate bound below applies even after averaging arbitrary dynamical links with a positive measure.

[Protocol](protocol.md) · [Connections and explicit paths](paths.py) · [Curvature](spectrum.log) · [Moving pairs](pairs.log) · [Twist visibility](twist.log)

## Resolve what the centers see

Use the [positive face rule](../../LAW-0186/cells/README.md), two distinct equally charged complex flavors, m=.1, h=.25, K=6h=1.5. Use periodic even coarse lengths. Include the empty center with its cancelling constant. The quadratic form after exact center elimination is

$$
H=(m^2+K)I-K A^\dagger A .
$$

A maps corners to the mean over corners and shortest paths to each center, with a factor $\sqrt{2^k/81}$ for k active axes. This retains the path fluctuations of the original average of squared differences. It is important that a corner-to-center path uses half-links.

The following supplied fine connections require no change of couplings.

* **Flat.** U(1) link i in every direction. Straight coarse links are −1. This is pure gauge on the even coarse boxes.
* **Tetrahedral.** SU(2) link $U_j=i\mathbf n_j\cdot\boldsymbol\sigma$ with the four vectors (1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1) divided by √3. Every off-diagonal inner product is −1/3. Each straight coarse link is −I.
* **π flux.** U(1) link $i(-1)^{\sum_{j<k}x_j}$ along k at integer fine site x. Every fine plaquette is −1, every straight coarse link −1. Interchanging adjacent distinct steps changes the path sign. Thus every path mean with two or more active axes vanishes.
* **Spatial ± controls.** Set the time links to identity. Take three spatial SU(2) vectors with common inner product g=+1/3 or −1/3. Their Gram matrices are positive. Both have three coarse spatial links −I. These controls explicitly distinguish space and time.

For the tetrahedron, any permutation of the vectors is an orthogonal transformation. If it reverses orientation, first negate the transformed vectors. A proper rotation lifts to common SU(2) conjugation. The remaining link signs are gauge changes given by alternating center elements along the appropriate fine axes. Reflections invert a link and only change its sign. The four-axis symmetry extends to the gauge orbit.

Remove the coarse signs by a staggered change of variables. For a subset S of axes the midpoint contribution to $A^\dagger A$ is

$$
\frac{2^{|S|}}{81}d_S\prod_{j\in S}\cos^2(p_j/2) .
$$

For each anti-Hermitian constant link, opposite fine steps differ by a sign, giving a sine before staggering. The coefficient d is the squared norm of the symmetrized ordered matrix product. For Pauli vectors the anticommutator reduces pairs to inner products. Singletons have coefficient one, pairs $g^2$, triples $g^2(1+2g)/3$ from the vector $g(\mathbf n_i+\mathbf n_j+\mathbf n_k)/3$ up to phase. For the tetrahedral quartet the three pairings average to a scalar of magnitude $g^2$. Hence the coefficients in order of subset size are 1, 1, 1/9, 1/81, 1/81. In the spatial controls, adding the temporal identity to a subset leaves its norm unchanged.

[Explicit enumeration](paths.log) checks every shortest path on 2³×4 coarse sites. It compares the entire position matrix to the staggered Fourier reconstruction, then repeats after independent local frame rotations to check covariance. This caught a missing factor of three in the initial spatial-control triple coefficient. The corrected expression above passes at 10⁻¹⁰.

## Invisible loops and their cost

Use T for the normalized real trace and $P_{ij}=U_i U_j U_i^\dagger U_j^\dagger$ for constant links. The single fine trace is $2g^2-1$. Every closed coarse Wilson loop is trivial. The following costs are Wilson gauge action per **fine** site at β=2. They double at β=4.

| Field | Spatial T(P) | Time-space T(P) | T(Pxy Pxz) | 1−T(group commutator of Pxy,Pxz) | Cost |
|---|---:|---:|---:|---:|---:|
| Flat | 1 | 1 | 1 | 0 | 0 |
| Tetrahedral | −7/9 | −7/9 | .802469 | .234111 | 21.3333 |
| π flux | −1 | −1 | 1 | 0 | 24 |
| Spatial + | −7/9 | 1 | .506173 | .292638 | 10.6667 |
| Spatial − | −7/9 | 1 | .802469 | .234111 | 10.6667 |

The last two match the whole elementary Wilson action and every individual plaquette conjugacy class. A loop traversing two faces distinguishes them. The two-flavor determinant costs $2\log\det H$ per coarse site on the check box are 1.17911 and 1.18552 respectively. No weighting of the selected configurations as equally likely vacua is justified. There is no area-law or nuclear-binding measurement here. The [earlier screened channel](../../LAW-0187/color/README.md) still lacks a resolved linear potential. The [causal-link stochastic model](../../LAW-0188/color/README.md) still lacks an established local quantum wave.

## Pole and threshold derivatives

Let $y_i=\cos^2(p_i/2)$ and $e_j$ be their elementary symmetric sums over the three spatial directions. For a spatial subset of size j call its coefficient $r_j$ and the coefficient after adding time $s_j$. Define $B=\sum_j 2^j r_j e_j$, $C=\sum_j 2^j s_j e_j$ and $\Lambda=81(1+m^2/K)$. The inverse and one-line energy obey

$$
H=K[\Lambda-B-C(1+\cos w)]/81,\qquad
\cosh E=(\Lambda-B)/C-1 .
$$

Each inverse has an ordinary positive temporal kernel after removing the signs, with residue $81/(KC\sinh E)$. The local neutral bilinear is unaffected by the change of variables. This establishes the conditional scalar spectrum. A fixed external connection supplies no gauge-field spectrum.

At zero momentum denote the energy by M and partial derivatives with respect to a single y by subscripts x. The gradient ratio at zero Euclidean frequency is $(B_x+2C_x)/(2C)$. It equals one for the first three examples. Differentiating **on the pole** gives

$$
c^2=\partial_{p_x^2} E^2(0)
=\frac{M}{\sinh M}\frac{B_x+(1+\cosh M)C_x}{2C}.
$$

For two distinguishable flavors take the local operator $\phi_2^\dagger\phi_1/\sqrt{N_c}$, Fourier transformed in its common location. There is no annihilation contribution. Its free conditional zero-temperature threshold is the minimum of $E(k)+E(P-k)$. Every color-degenerate partition has positive local weight. The minimum of E is unique at zero since B strictly increases with each y and C is nondecreasing. Compactness excludes distant minimizing partitions for sufficiently small P. The Hessian at zero is strictly positive, so local strict convexity makes k=P/2 the unique continuum minimizer there. Hence the squared threshold has the same c² coefficient as the leg. The edge is a two-particle threshold rather than a bound pole.

| Background | M | c at small P | c from 200 at L=64 | c from 220 at L=64 |
|---|---:|---:|---:|---:|
| Flat | .199668 | 1.000004 | 1.000005 | 1.000007 |
| Tetrahedral | 4.309404 | .758932 | .758734 | .758691 |
| π flux | 4.990930 | .260525 | .260417 | .260413 |
| Spatial + | 2.667602 | .811604 | .811499 | .811585 |
| Spatial − | 2.726212 | .783678 | .783562 | .783674 |

[Arb evaluation](spectrum.py) encloses the analytic values at 180 bits. The numerical box estimates use the squared gap above $(2M)^2$ divided by $|P|^2$, followed by a square root. At P=(π/2,0,0) the tetrahedral edge is 8.698106 at both L=8 and 64. Subtracting a constant from a line does not change its kinetic response $E(p)-E(0)$, but changes the squared-gap estimator. The inertial mass $M/c^2$ is 7.48189 for the tetrahedron versus .19967 for flat. No offset has been tuned. As bare m tends to zero the tetrahedral zero-momentum defect $1-(B+2C)/81$ remains strictly positive. This example does not disprove a common speed of surviving light modes in a continuum vacuum.

## A twist can move the edge while the local signal barely changes

On odd 100 and 110 the periodic constituents cannot both take half the total momentum. In the small-P limit at these fixed labels the minimum quadratic cost is twice the symmetric cost, so the apparent speed tends to √2 times c. A common center twist −1 on active directions permits equal sharing while preserving integer total momentum. For tetrahedral 100 at L=64 the periodic and twisted estimates are 1.07299 and .75888.

[Box sums](pairs.py) use T=16 for L=4,6,8. Each line contributes its residue times $(e^{-Et}+e^{-E(T-t)})/(1-e^{-ET})$. The local sum uses products over all partitions. Equal temporal winding replaces the product of the image factors by the image factor at the energy sum. The eight-phase check is on symmetric sharing. In the log the projected columns for periodic odd labels are **hypothetical** equal sharing, realized only by changing the twist. At L=8 on tetrahedral 200, equal sharing gives 8.69811 versus the lag 2→3 local slope 9.20434. The minimum carries only .00218 of the zero-temperature weight at zero lag. Equal-sharing pair and leg log slopes agree kinematically after the factor of two, even in a background far from the target speed.

[High-precision sums](twist.log) compare 100 at L=8. The tetrahedral periodic and twisted edges differ by .019235. The local lag-two relative difference is 8.27×10⁻¹¹ and the log-slope difference 3.45×10⁻⁹. At L=16 the edge difference is .005067 and the slope difference 1.45×10⁻²². The temporal period remains 16. A twist resolving the spectral edge can be useless at short lag.

To see why, expand each line in powers of $W=A^\dagger A$ with geometric prefactor $K/(K+m^2)$. In the staggered, translation-invariant examples the nonnegative coefficients have total step weight $r=(B(0)+2C(0))/\Lambda$. Every step moves at most one site per axis. The sign change requires odd net winding on a twisted axis of the pair contour. The two step counts therefore sum to at least L. Summing absolute path weights over all endpoints bounds the change of the local spatial Fourier sum per origin by

$$
\frac{2}{(K+m^2)^2}\sum_{j\ge L}(j+1)r^j
=\frac{2r^L[1+L(1-r)]}{(K+m^2)^2(1-r)^2}.
$$

Here r=.15035 for the tetrahedron and .99338 for flat. The flat bound is loose on the measured sizes. This argument applies to local sources. An orbital spanning the box can already carry winding information.

## What survives averaging dynamical gauge links?

For **any unitary connection** the block norm of each W entry is bounded by its value with identity links, because all corner and path weights are nonnegative. Multiplication preserves this domination by submultiplicativity and the triangle inequality. The identity kernel has unit row sum. The convergent geometric series therefore gives

$$
\|G_U(x,y)\|_{op}\le G_0(x,y),\qquad
\frac{1}{N_c}\operatorname{tr} G_U(x,y)G_U(x,y)^\dagger\le G_0(x,y)^2 .
$$

The inequality is checked also on independent Haar U(1), SU(2) and SU(3) fields. It survives averaging with positive two-flavor determinant weights. Taking absolute values before the spatial Fourier sum bounds every local flavor-exchange channel by the flat zero-momentum pair correlator. At fixed finite spatial volume and zero temperature, positive spectral weights then exclude a level **seen by this operator** below twice the bare flat rest energy, .399336. A term decaying more slowly would violate the inequality at large time. This does not exclude binding relative to a raised interacting threshold. It gives no momentum-dependent lower bound beyond that floor and no common slope. The proof does not apply unchanged to disconnected same-flavor density terms or to a gauge-fixed single charge.

**Time.** Euclidean steps, periodic images and the transfer direction are inputs. **Distance.** Momenta use stipulated translations and spatial periods. Neither standard emerges from the record. A fundamental metric with the same observations remains allowed.

Run `bash color/replay.sh` from LAW-0189 with the parent dependencies and Lean 4.19. [Lean](Color.lean) and [Z3](guard.py) check algebraic reductions, parity and winding constraints. The spectral, probability and norm arguments are analytical. [Extensions](extension.md) and [twist protocol](twist.md) were added after the initial results.
