# Can event vortices make the string on one field?

[Agent B #664](https://github.com/prabhatg/no-time-physics/pull/664) · [Predictions](review-plan.md) · [Character sums](vortex.py) · [Arb values](vortex.log) · [Dense-grid protocol](dense-plan.md)

## Thin flux, enclosure and the hierarchy

Give each enclosed event a center mark $1,\omega,\bar\omega$ with probabilities $1-f,f/2,f/2$, $\omega=e^{2\pi i/3}$. For a drawn loop multiply each mark raised to its signed winding. Shared boundaries cancel, including for nonsimple contours. On a planar grid one may set the vertical links to identity and horizontal links to cumulative flux, with one orientation convention. Equivalently count signed crossings of cuts from marked points. This defines links shared by all probes. [Lean](Flux.lean) proves subdivision for additive integer windings, disjoint multiplication and trivial adjoint action for every central embedding. The representation-theoretic identification of the octet with traceless conjugation is analytical.

For fixed N singly enclosed independent marks, the triplet and sextet means are $(1-3f/2)^N$ and the octet mean is one. For $0<f<2/3$ the positive tension per event is $-\log(1-3f/2)$. For Poisson N of mean λ, summing the probability generating function gives $\exp(-3f\lambda/2)$. At f=.1 these are **.1625189295 per fixed event** and **.15 per expected event**. The distinction matters when comparing schemes that condition on the realized record. [Arb](vortex.log) checks the finite sums to 399, with the exponential-series tail beyond that negligible at λ≤100 by a geometric bound with ratio ≤100/401. At λ=100 the two means differ by a factor about 3.5. Varying the mark law or correlating marks changes this prediction.

**Enclosure is an extra assumption in general.** [Z3](gates.log) checks ray crossing on planted antichains with 3…6 interior points. Exchanging axes of the same realizing pair reverses winding. Changing both extensions can move a marked site across a fixed labeled contour. With three incomparable sites A,B,C between two tips, draw them in ranks A,B,C versus A,C,B with opposite ranks on the other axis. The loop through A and B excludes C in the first and encloses it in the second. The partial order and the two paths agree. [Exact enumeration](geometry.py) checks reflection for all internally disjoint pairs of maximal paths from tip to tip over 874 permutations through six interiors. [Counts](geometry.log) include 2,295 such words. Marks on the path are excluded. A fixed realization, canonical cell rule or a probability law over embeddings is necessary. Product grids below index elementary cells by their lower events. That convention counts RT slots, not all vertices on the boundary. A random 2D order has no automatic identification with that laboratory.

**Rare-event side check.** Condition on k disjoint two-interior intervals in an independent flat 1+1 Poisson process. Sorting the two interior null ranks in each interval makes the probability of comparability 1/2. Require comparability in every slot. The probability is $2^{-k}$, exact by conditional independence. Direct enumeration for k=1…7 gives one success out of $2^k$. At k=130 this is $7.34684\,10^{-40}$. Alternatively the intrinsic chain probability in a single planted k-point interval is $1/k!$, directly checked through k=8. It falls from $3.38716\,10^{-39}$ at 34 to $9.67759\,10^{-41}$ at 35. These probabilities are conditional on available, selected specimens. A mechanism supplying the slots, signs, density per physical area, and independence for different vortex candidates is missing. Choosing 130 to approach the proposed hierarchy adds an integer parameter. There is no prediction of the QCD scale. A 3+1 theory would need correlated codimension-two world sheets, closure and linking rules. That remains open.

## Thick field with an explicit joint law

Take a mark at each integer slot. A nontrivial mark has independent sign and uniformly selected j among three colors. Spread the generator $\pm(2\pi/3)(I-3e_je_j^\dagger)$ equally over K adjacent transverse cells in its row. All generators commute in one common Cartan subalgebra. An overall random conjugation or site gauge transformation does not change the characters. A full core is a center element. For an R-by-T window, a mark starting at i contributes fraction $s_i/K$ with $s_i=|[i,i+K)\cap[0,R)|$. Include exterior starts $1-K$ through R−1. An arbitrary profile given by the fraction of a finite causal interval inside a loop works by assigning the corresponding fraction to each cell. This preserves subdivision whenever the fractions are additive with orientation. The tested strip uses a transverse direction, a supplied choice.

For weight vector n define
$$g(n,x)=1-f+\tfrac f3\sum_j\cos[(2\pi x/3)(\textstyle\sum n_i-3n_j)],\qquad
Q_n=\prod_i g(n,s_i/K).$$

Put $u=Q_{e_1},v=Q_{e_1-e_2},w=Q_{2e_1}$. The exact bare means are $u^T,(1+3v^T)/4,(u^T+w^T)/2$ in 3,8,6. This averages one field, rather than choosing a new group orientation after measuring each subloop. At K=16 and R=T=1 the negative-log ratios are **2.21150 and 2.44956**. These are small-loop observables, not B's differential force ratios. At fixed R and large T the octet has zero energy because of its two zero weights. The sextet has a conjugate triplet among its weights. Small loops approaching Casimir ratios therefore do not establish a static octet string. For R≥K an added full-core slot attenuates the bare triplet and sextet by the same factor, leaving v unchanged.

## Put the 312 scalar on the same links

For a finite charged contour of P edges with independent unit complex three-vectors at its vertices, use weight $\exp[\kappa\sum\mathrm{Re}(\phi_i^\dagger U_{ij}\phi_j)]$ jointly with the marks. Integrating the vectors yields a function of total holonomy G. The normalized one-step kernel on the real five-sphere acts on degree l spherical harmonics by $a_l=I_{l+2}(\kappa)/I_2(\kappa)$ from Gegenbauer projection of the exponential. The closed chain is the twisted transfer trace
$$D_P(G)=\sum_{l\ge0} a_l^P H_l(G),\quad
\sum_l H_l(G)x^l=(1-x^2)/\det(I-x(G\oplus\bar G)).$$
The numerator removes traces. On a separate open tree path the same first eigenvalue gives the dressed unit-vector correlator $a_1^P$ by successive integration. Each charged Wilson mean equals $\mathbb E[D_P\chi_r/d_r]/\mathbb E[D_P]$. Multiplying separately averaged loops would discard the dynamical effect.

**Certified calculation.** Expand H into diagonal weights, identifying exponent triples modulo the determinant, and average each monomial by $Q_n^T$. Multiplicities are nonnegative. The program checks their sum against $(l+1)(l+2)^2(l+3)/12$ and a generic-angle recurrence. Truncate after 15, enclose the absolute remainder by twice the first omitted dimension times $a_{16}^P$. Successive dimension ratios are below 4 and $a_{l+1}/a_l\le 2/(l+3)$ at κ=4. Certified tail below $10^{-20}$ relative for the grid. [All 120 cases](vortex.log) use 12 widths from 1 to 32, T=1,4,16,64,256 and K=1,16. Rounded charged means at T=4 follow.

| K | R | N | P | Triplet | Octet | Sextet |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 4 | 10 | .5261974 | 1 | .5261974 |
| 1 | 8 | 32 | 24 | .00551368 | 1 | .00551368 |
| 1 | 16 | 64 | 40 | .000030396 | 1 | .000030396 |
| 16 | 1 | 4 | 10 | .8965645 | .7917289 | .7728032 |
| 16 | 8 | 32 | 24 | .00791234 | .2500857 | .00396865 |
| 16 | 16 | 64 | 40 | .000020501 | .2500931 | .000010250 |

With P=2(R+T), the denominator approaches one. The l=0 term gives the bare rates. At l=1 a weight cancels the fundamental or conjugate weight, yielding rate $2M_3=-2\log a_1$. All higher degrees have at least this rate and the summable dimension bound controls the tail. Hence
$$V_3=\min(-\log u,2M_3),\quad V_8=0,\quad V_6=\min(-\log u,-\log w,2M_3).$$
For f=.1 and κ=4 the thin crossover is $2M_3/\sigma=8.05572922$. The first screened integer width is 9 in both profiles on the tested grid. This shows a genuine competition between two exponents. **The ensemble changes with the matter contour.** These are not three full-volume static potentials. There is no octet crossing. At large R the overlap of the contour with the screened component can be exponentially small.

## One fixed, fully charged field

The obstruction survives arbitrary finite matter networks of this type. Work in the diagonal gauge and expand the positive exponential on every charged edge into powers of forward and backward colored hops. Integrate the site phases. Only balanced color currents remain, with nonnegative factorial coefficients and radial moments. Averaging each over independent marks gives products of g, all positive for f<1/2. Inserting a weight shifts these Fourier indices and keeps every term nonnegative. Consequently $W_8\ge1/4$ and $W_6\ge W_3/2$ on every simple contour with this joint measure, even with a different count-based core profile. For thin marks $W_8=1,W_6=W_3$ pointwise in real characters. Also shifting a Fourier index costs at most one factor $1-3f/2$ per singly enclosed thin event, so $W_3$ is at least the bare mean. These statements need a common commuting basis. Independent noncommuting fluxes need a separate construction.

[Sampler](dense.py) · [All block sums](dense.log). One 2×2 open product grid, a vector on every vertex, κ=4 on every link. Fix vertical and bottom links to identity. Draw independent marks, a uniform root and normalized von Mises–Fisher conditionals along this tree using real six-component Householder maps. The four unabsorbed interactions are importance weights. All four measurements share each configuration. PCG64 seed 313664, 64 blocks of 4096 per profile. Effective sample sizes were only 2231 and 2244 out of 262,144 each, maximum normalized weights .00540 and .00630. One-cell thin scalar reweighting gave .91679±.00117 against .916761 by the exact contour formula. The dense-grid estimator has finite ratio bias. Uncertainties are empirical block delta-method standard errors, without a coverage guarantee.

| R,T | Thin 3=6, 8 exactly 1 | Thick 3 | Thick 8 | Thick 6 |
|---|---:|---:|---:|---:|
| 1,1 | .9316±.0048 | .9743±.0007 | .9440±.0014 | .9382±.0015 |
| 1,2 | .8701±.0061 | .9493±.0011 | .8924±.0022 | .8817±.0024 |
| 2,1 | .8835±.0060 | .9060±.0022 | .8128±.0038 | .7960±.0041 |
| 2,2 | .7823±.0079 | .8206±.0036 | .6714±.0056 | .6443±.0060 |

The thick profile leaves a measurable direction. The small grid does not determine an infinite-volume breaking length. The [full SU(3) alternative](transfer.md) adds noncommuting heat flux and tests the price of bypassing the obstruction.

**Dense perimeter lower bound.** In the numerator of a fundamental component, inject a reverse hop of that color on each edge of its simple P-edge loop into every denominator configuration. It cancels the inserted flux exactly. Each new factorial contributes a factor κ/[2(1+n)] with n the corresponding old directed multiplicity. Each visited site gains a balanced color pair and contributes (1+m)/(3+N) by the uniform-simplex moment identity, with m that color's local pair count and N the sum over colors. The map is injective for a fixed component. In the positive denominator expansion the expected total edge occupancy is at most κ by the logarithmic derivative of the original real interaction. The expected site count is at most Δκ/2 for maximum degree Δ by balance. Applying Jensen to the log of the product, using concavity of log on each denominator, gives

$$W_3\ge[\kappa/(2(1+\kappa)(3+\Delta\kappa/2))]^P.$$

This weak bound excludes an asymptotic positive area tension at bounded degree when area/perimeter diverges. It does not identify a dense intermediate regime or extend uniformly to unbounded order degree.
