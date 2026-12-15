# A negative physical minor despite a positive free kernel

[Plan](../protocol.md) · [Force and sampling code](box.cpp) · [All block scores](score.log) · [General obstruction](../Paths.lean) · [Alternative](../cells/README.md)

## One compact completion of LAW-0185

Use periodic spatial boxes of side L≥3 and a one-step Euclidean slab. A forward U(1) link transports a unit charge back to its tail. The matter action on the full box is

$$
\phi^\dagger\left[m^2+6h\left(1-\frac{1}{24}\sum_{\pi\in S_4}D_{\pi_1}D_{\pi_2}D_{\pi_3}D_{\pi_4}\right)\right]\phi,\qquad
D_j=(4+T_j+T_j^\dagger)/6.
$$

$T_j$ shifts forward with link transport, m=.1, h=.25. The sum reverses all path orders, hence is Hermitian. Each D is a contraction. At trivial connection its symbol is $1-x_j/6$ for $x_j=4\sin^2(p_j/2)$. It includes all shortest-path orderings of a diagonal hop with equal weights. With plaquette angle F and s=sin F, take

$$
 S_g=\beta\sum(1-\cos F)+\frac{\beta}{2}\sum_{\mu<\nu}s_{\mu\nu}^\top(w-1)s_{\mu\nu},
\quad w=1-(x_\rho+x_\sigma)/12+x_\rho x_\sigma/48
$$

using the two complementary axes. Its quadratic form is the LAW-0185 b=1/48 stencil. The compact choice is additional. $2/3\le w\le1$, and the action equals $\beta[\sum(1-\cos F)^2+s^\top w s]/2$. All monomials fit in one time slab, even when separated plaquettes are involved. The curl contains a time edge only if the complementary shifts are spatial. The previous free zero at (π,π,0) is not lifted in the Hessian by compactification.

## Physical projection

A physical state is a function of slice variables invariant under spatial site gauge rotations, including rotations of the scalar. Integrate **all** temporal links V between the two boundaries with normalized independent Haar measures. Equivalently project a temporal-gauge kernel on the gauge-invariant subspace. Diagonal multiplication by positive slice factors, including the scalar potential, preserves the sign of each principal minor. Strip those factors. No fixed external charge sector is required.

Choose uniform real boundary fields of magnitude R and spatial links with constant phases A or B. Write $f_i=2/3+\cos p_i/3$ for their one-axis weights. The cross-slice scalar factor is

$$
\exp\left[2h R^2 P(A,B)\sum_x\Re V_x\right],\qquad
 P(A,B)=\int_0^1\prod_{i=1}^3[(1-u)f_i(A)+u f_i(B)]\,du .
$$

Assign independent random priorities to the four steps. Conditioning on the time step's priority gives the integral. Translation invariance sums every placement of the temporal link once per site. For phases (π,0,0) and (0,π,0), the two diagonal P values are 1/3 and the mixed value is **11/27**. The constant scalar makes these physically distinguishable current or kinetic-energy patterns, even when the pure spatial connection is gauge trivial. At π the signed sine current itself is zero.

For explicit finite bounds, let n be the number of spatial sites. On any slab the log of the pure gauge factor has absolute value at most $48\beta n$. In fact even counting all six orientations on both slices with full weight, Wilson costs at most 24βn and the absolute correction at most 3βn, since the absolute row sum of w−1 is 1/2. Thus one may use **48βn for the spread** by bounding the gauge action between −3βn and 27βn. Pure slice terms may be included at half weight. These bounds use no independence of plaquettes. Restrict every temporal phase to within π/12 of zero, of measure $12^{-n}$. On that event $\Re V_x>.96$. With $r=2hR^2$,

$$
\frac{1}{n}\log\frac{K_{AB}}{\sqrt{K_{AA}K_{BB}}}
\ \ge\ r(.96\cdot11/27-1/3)-48\beta-\log12.
$$

At R=128 and β≤8 even replacing log 12 by 3 leaves **86.3155**. The determinant is strictly negative. The normalized physical kernel is continuous. Small disjoint neighborhoods of the two gauge orbits, averaged over their group actions, give normalizable negative tests by continuity. The size of those rare fluctuations limits detectability, not the positivity requirement. [Analytic checks](../analytic.log) also evaluate the uncoupled Haar integrals by Bessel functions.

## A broader obstruction discovered after the run

The swap example understates the problem. Take any translation-invariant real bilinear boundary hopping with time increment one and spatial steps in {−1,0,1}, shortest paths uniformly averaged, spatial reflections, an unbounded charge-one scalar, and bounded real pure gauge factors at fixed volume and coupling. Suppose diagonal forward hopping F(p) is positive near the trivial spatial connection. Include all constants in F. Change only one spatial phase between the boundaries.

Every contributing path either omits that axis or traverses it once. In the latter case its step lies on either side of the temporal edge with equal probability. All other phases coincide. Consequently the mixed coefficient is the **arithmetic mean** of the diagonal values A and B. For different positive A,B choose boundary radii $R\sqrt B,R\sqrt A$. Both diagonal exponents per temporal edge at V=1 scale as $R^2AB$ times the common normalization. The off-diagonal exponent has coefficient $\sqrt{AB}(A+B)/2>AB$. A sufficiently narrow fixed Haar cap and then sufficiently large R give a negative physical minor as above. This works for arbitrarily small phase differences. Nonnegative diagonal-hop weights give a strictly nonconstant F whenever any hop includes the changed direction, since $F(0)-F(\epsilon)$ is the weight of those paths times $1-\cos\epsilon$.

In particular, a small nonzero diagonal improvement of this kind already fails. A fixed-modulus field, additional cross-slice interactions growing with the boundary field, asymmetric orderings, more time layers or new fields can escape these assumptions. [Independent color test](../color/projected.md) also attacks the particular compact gauge completion when the scalar is nearest-neighbor. A failure of this **one-step** kernel does not rule out a continuum limit or a two-step reconstruction with other degrees of freedom.

## What would simulation alone have said?

The [C++ run](generate.sh) simulates the positive statistical weight of the failed one-step model. Use subset recursion for the symmetrized shifts. The j derivative involves each partition of the other three directions into prefix and suffix with weight $1/[4\binom3k]$ for prefix size k. Left and right partial shifts are already computed on the field. The compact gauge derivative is β times the plaquette incidence transpose applied to $s+\cos F\,(w-1)s$. Force discrepancies below 2×10⁻⁶, site relabeling below 10⁻⁸ and the free eigenvalue check below 10⁻¹⁰ passed. Coordinates are periodic. Angular updates may be evaluated on the real cover and reduced modulo 2π.

L=4,6,8, T=12, β=2,4,8. Start scalar at zero and links flat or uniform. HMC has unit Gaussian momenta, 4–8 leapfrog steps, Metropolis correction, 200 warmup trajectories including adaptive step size and 320 recorded trajectories per start. [Analyzer](score.py) uses ten blocks of 32. Raw [records](../../../archives/LAW-0186-records.zip) in improved.dat list L,T,β,start,index,step,acceptance, gauge action per β per site, matter action per site, density, plaquette, twist first and second derivatives divided by √volume and volume in each plane, then seven correlators at lags 0–4. Gauge twist adds a constant to the plaquette angles of one orientation only. Stiffness is the average of second derivative minus variance of first derivative per volume. It measures a finite-box response.

The charge channel at each slice sums the field after transport to the spatial origin by a positive coordinate tree, Fourier weighted at 0, (1,0,0), (1,1,0). A temporal Wilson line joins the origins. Two transverse magnetic channels per nonzero ray use xy flux and xz flux or (xz+yz)/√2 with midpoint phases. Local decrements log[C(t)/C(t+1)] require positive decreasing means. Compute $E_\gamma/\sqrt{E_c^2-E_0^2}$, reciprocal to the nearest control convention. Undefined values and jackknife failures stay in the record. These are finite-window diagnostics, with no positive spectral interpretation established.

| β at L=8 | Plaquette flat / random | Rest decrement at lag 0 flat / random | Stiffness flat / random |
|---|---|---|---|
| 2 | .8413 / .8172 | 1.45±.11 / 2.04±.19 | 1.764 / .905 |
| 4 | .9205 / .8858 | 1.35±.19 / 2.75±.47 | 3.799 / 1.196 |
| 8 | .9598 / .9249 | 1.29±.08 / 1.85±.24 | 7.813 / −11.84 |

The flat-start action density is smooth. Hot gauge autocorrelation estimates reach about 49 trajectories, exceeding the chosen block size. The last negative stiffness and apparent dependence of the gap on β are unsafe as equilibrium inferences. Of 72 comparisons per lag, 49, 12 and 0 have finite jackknife errors at lags 0,1,2. None fits wholly in the 1% band using ±1.96 errors. At β=2 L=8 lag 0 the two mixed-ray flat ratios are .466±.17 and .588±.19. There is no extracted pole speed or physical mass. A trapezoidal integral of the gauge-action derivative from β=2 to 8 gives a dimensionless free-energy density increase of **2.290 vs 3.332** at L=8. Quadrature, preparation and volume systematics prevent a vacuum prediction. A constant shift remains unconstrained.

The [nearest physical control](../fields/README.md) tests actual charged motion at larger sizes. Neither a finite torus nor a chosen Euclidean transfer direction proves emergence of time or length.
