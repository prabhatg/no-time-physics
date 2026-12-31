# Which discrete order survives?

[Study](README.md) · [Independent photon audit](wave.md) · [Sky test](sky.md) · [Original hypothesis](gate.md) · [Extension](word-gate.md)

## A discrepancy in the displayed free evolution

Take a chronological x, y, z sequence of whole conditional shifts on three orthogonal axes. With $J_i=i\,e_i\times$, the field update is $U_\sigma=R_z(\sigma k_z)R_y(\sigma k_y)R_x(\sigma k_x)$, $\sigma=\pm1$, in dimensionless component phases k. In each sector one longitudinal mode is stationary. Supply a transverse photon interpretation for the two positive propagating branches. This is an additional model. The elementary matter proof in [geometry.md](geometry.md) excludes an unconstrained spin-one triple.

A very close precedent is [Mlodinow and Brun, arXiv:2506.20136v1, Eq. 17](https://arxiv.org/pdf/2506.20136v1#page=9), where column vectors see the reverse chronology. Their two printed block traces have the **same three cosine products but opposite triple-sine terms**. Therefore they differ by twice the sine product in magnitude. Each block is a rotation with one eigenvalue 1. The double degeneracy stated next to that matrix cannot hold at generic fixed k. For $\cos k_i=3/5,\sin k_i=4/5$ the two phase cosines are −27/125 and 37/125. The difference is exact. We have checked the arXiv matrix. We have not checked whether the [journal text](https://doi.org/10.1103/5w6s-jr1d) changed. No claim of priority or criticism of unrelated constructions follows.

The [independent audit](wave.md) checks the physical reality condition, a compatible modified divergence, a local source filter and the high-frequency defects. The free word does not preserve ordinary finite-momentum transversality. Only a proposed change of Gauss law makes the test internally consistent. This cost is relevant to all inferences below.

## Why reversing a few moves cannot rescue a net unit word

Represent a finite sequence by signed integers h on one axis at a time. Use chronological order. Let $N_i$ be the signed total on axis i and $P_{ij}$ the sum of $h_a h_b$ for positions $a<b$ with axes i,j. Define

$$
A=(P_{xy}-P_{yx})+(P_{yz}-P_{zy})+(P_{zx}-P_{xz}).
$$

Cyclic permutations give the same A for a closed change of the starting gate. Reversal negates it. By the Baker–Campbell–Hausdorff expansion the rotation vector through second order is

$$
\Omega_\sigma=\sigma\sum_a h_a k_{i_a} e_{i_a}
-\frac{1}{2}\sum_{a<b} h_a h_b k_{i_a}k_{i_b}\,e_{i_a}\times e_{i_b}+O(|k|^3).
$$

For $N_x=N_y=N_z=M>0$, dotting this correction into the unit leading axis gives the positive rotation angle, $r=|k|$, $n=k/r$,

$$
\theta_\sigma=M r-\sigma\, A r^2 n_x n_y n_z/2+O(r^3).
$$

The chronological xyz word has A=1. For distinct axes $P_{ij}+P_{ji}=N_iN_j$. Hence $A\equiv3M^2\pmod2$. **Any fixed word with M=1 has an odd A.** Adding arbitrary backtracking cannot lower the leading magnitude below xyz. The same parity holds at any odd M but the normalized coefficient is A/M if the duration is M primitive periods. No bound uniform in unbounded circuit length is intended. Terms beyond leading order depend on word length. Arbitrary rotations, fractional steps, other stencils, independent chiral orders and adaptive timing are outside this theorem.

[Lean](Work.lean) proves evenGap by induction over all signed lists and then wordBound for arbitrary length. [Dynamic programming](words.py) counts paths by totals and A, discarding only states that cannot reach (1,1,1) in the remaining steps. Of 3,830,266,440 length-15 sequences with these totals, 1,369,636,590 have the minimum magnitude. None has A=0. A separate spin-lift calculation checks sample words with A=1,−1,3,5,0. See [output](words.log).

## A sharper restriction for symmetric words

This extension was developed after the first sky comparison and is exploratory. The palindrome P=xyzzyx has M=2. Opposite chirality now gives the exact inverse. All polarization splitting vanishes. The normalized phase is $\theta/2=\arccos(\cos k_x\cos k_y\cos k_z)$ near zero. The radial speed divided by c is

$$1-\tfrac12 r^2\sum_{i<j} n_i^2 n_j^2+O(r^4).$$

Can a palindrome also remove this speed error? For equal positive totals the common net number M must be even, since at most one axis has an unpaired center. Split any central even move in two. Write $M=2m$ and restrict to the xy plane. In the first half let C count signed subsequences xyx and D count yxy, using products of the three integer exponents. Put $T=C+D$.

The quaternion of the first half is $(w,u,v,t)$. Reversing factor order leaves its first three components unchanged and negates the last, by the quaternion anti-automorphism fixing i,j. The scalar of the full palindrome is $1-2(u^2+v^2)$. Through cubic order,

$$
u=mx/2-m^3x^3/48-m^3xy^2/16+Dxy^2/4,\qquad
v=my/2-m^3y^3/48-m^3yx^2/16+Cyx^2/4 .
$$

Here x,y denote signed phases. To see the mixed term, first commute all like generators together as if the x factor never lay between two y factors. This gives the cosine attenuation $-m^3xy^2/16$. Each yxy reverses the sign of its quaternion product relative to the grouped order, adding twice the product of three half-angles. Same-axis second powers are already in the grouped term. Exchange x and y for the other coefficient.

The difference of the $x^2y^2$ coefficients in the full scalar and $\cos(m\sqrt{x^2+y^2})$ is

$$
\frac{m}{6}\left(m^3-3T\right).
$$

Removing the cubic phase error even just in this plane requires $m^3=3T$. Each x of signed size h contributes $h\,b(m-b)$ to D where b is its earlier signed y total. Modulo two this is $h\,b(m-1)$. Including all y contributions counts every unequal-axis pair once. Thus $T\equiv (m-1)m^2\equiv0\pmod2$. It follows that $6\mid m^3$, so $6\mid m$ and **12 divides M**. The divisibility proof in Lean uses suffixes instead of prefixes, which gives the same triple products. The quaternion expansion itself is analytical and checked with exact rational series.

This is a restriction on the net advance of a palindrome, not a required dimension, number of particles, fundamental period of time or shortest gate count. In [Sornborger and Stewart, §3 and Appendix A](https://arxiv.org/pdf/quant-ph/9903055#page=5), integral product formulas already require a multiple of six at third and fourth order, and their fourth-order search reported multiples of twelve. Our argument isolates a necessary condition even for the eigenphase in a two-axis slice of these palindromic walks. It does not settle their unrestricted operator problem.

## Attainment and an experiment

Let $P(a)$ multiply the six angles of P by a. Use $P(1)^4 P(-2) P(1)^4$. Its 60 unit moves give M=12. Time reversal symmetry makes its logarithm odd. Its cubic error cancels because $8(1)^3+(-2)^3=0$ and all linear terms commute. No negative elapsed time is needed, only reversed conditional shifts. This is the standard symmetric composition idea. Its costs are a longer sequence, inverse controls and the supplied conversion from period to net motion.

[Exact rational check](palace.py) · [log](palace.log). With the same pitch and a duration Mτ the leading relative phase-speed corrections are as follows. The radial group corrections multiply a term in $r^j$ by $j+1$.

| Direction | M=2 | M=12 |
|---|---:|---:|
| Axis | 0 | 0 |
| Face diagonal | $-r^2/24$ | $+11r^4/240$ |
| Body diagonal | $-r^2/18$ | $+13r^4/270$ |

Measure the signed phases and compare at the same small r, then halve r. Along the body diagonal the leading deficits differ in sign and decrease by factors of four and sixteen respectively. In a programmed walk this tests the circuit and hidden routing. At optical energies with Planck pitch even the quadratic residual is of order $10^{-56}$ or smaller. A successful laboratory emulation would not demonstrate discretization of the vacuum. Ordinary continuum evolution remains a rival with zero residual.
