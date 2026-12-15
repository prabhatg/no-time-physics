# What the grounded planes cost

**Independent physical review.** I used the parent design and the LAW-0181 [gravity](../../LAW-0181/gravity/README.md) and [vacuum](../../LAW-0181/vacuum/README.md) audits. I wrote a separate evaluator using their face coefficient and site meter convention. This review uses the same action in a specified reduction. The flat saddle predicts a **negative second width difference** in free energy. A massless through-film mode can coexist with **screened static charge**. Neither gravity nor absolute vacuum stress follows from this flat measurement.

[Design](protocol.md) · [numerics](audit.log) · [post-score sign test](theory.md) · [recurrence comparison](follow.log) · [Lean](Film.lean) · [Z3](checks.log). No compact samples entered this calculation. Use unit spacing, m=.1, one Wilson fermion, normalized Haar measure, W links across the film and N=L²T parallel cells. The face factor is $[2(\cosh A-\cos\phi)]^{-1}$, $A=8\operatorname{asinh}(m/2)$. For the numerical response keep its Hessian $b=1/(\cosh A-1)=12.345068617$ and neglect interactions between fluctuations and the sea. This is a weak-background control with no systematic error bound on that truncation.

## What a charge measures

A static test at layer 1 couples to the time link, fixed to zero angle on both planes. At parallel spatial momentum $d=4\sum_{y,z}\sin^2(k_i/2)$ the inverse operator in units of b is the inverse of the Dirichlet tridiagonal matrix with diagonal $2+d$ and off-diagonal −1. The homogeneous recurrence and unit source give

$$
u_j=G_{j1}=\frac{\sinh[(W-j)\kappa]}{\sinh(W\kappa)},\qquad
\kappa=2\operatorname{asinh}(\sqrt d/2).
$$

At zero momentum $u_j=(W-j)/W$. Summing Gauss gives $d\sum_{j=1}^{W-1}u_j+u_1+u_{W-1}=1$. A unit source induces charges −(W−1)/W and −1/W on the plates. At W=2 the two equal terms come from distinct links. The equilibrium split requires charge transport by the supports. A straight left string at preparation can select a different flux sector. A closed pair of isolated plates cannot automatically establish the grounded split. The reference, work to rearrange charge and any returning current must be included in an operational measurement.

The static self work is $\langle G_{11}\rangle/(2b)$ and a pair cross term is $q_1q_2\,\mathcal F^{-1}(G_{11})/b$. The normal spectrum starts at $4\sin^2(\pi/(2W))>0$, so the interaction decays exponentially at fixed W on a large plane. Even a 3D Coulomb potential restricted to a plane would require a $1/\sqrt d$ singularity. Here $G_{11}$ stays finite. A dynamical zero-normal-index mode of the **normal** gauge potential does not change that static calculation. A film speed measurement alone cannot certify a bulk Coulomb field.

| W | L | first dG₁₁ | self work | G at L/2 |
|---:|---:|---:|---:|---:|
|2|4|.500000|.00784726|.016667|
|2|6|.333333|.00778074|.003571|
|2|128|.001203|.00777686|below roundoff|
|3|4|.533333|.00853289|.026551|
|3|128|.001603|.00833050|below roundoff|

The ratio at the smallest accessible momentum is especially misleading on the smallest systems. To probe a bulk regime, move both source and receiver deep inside the slab and increase W faster than the separation. Holding layer 1 fixed preserves image screening even as the right plate recedes. The infinite-plane grounded prediction above is falsifiable by a long-range force in the compact system at fixed W after checking the support conditions.

## Surface heat and Newton inference

For the first normal link the free Neumann eigenvector weights are $w_n=(2-\delta_{n0})\cos^2(\pi n/(2W))/W$, $0\le n<W$. With $h_n=d+4\sin^2(\pi n/(2W))$ and $E_n=2\operatorname{asinh}(\sqrt{h_n}/2)$, the transverse site momentum variance in the symmetric Gaussian transfer is

$$
V(d)=b\sum_n w_n\frac{d}{h_n}\frac{\sinh E_n}{2}\coth(TE_n/2).
$$

The projection removes the longitudinal component. The thermal factor sums oscillator occupations on the supplied periodic transfer. Exclude the whole uniform parallel mode as in the inherited meter, since its free rotor requires a separate charge-sector prescription. This is a projected observable and can have a large finite-size bias. Define $rD=r\sum' e^{-a}/L^2$, $rC=-r\sum' E_1(a)/(2L^2)$, $a=rV/(4\pi)$ and vector proxy $2+12rC$.

| W,L,T | r | rD | rC | vector proxy |
|---|---:|---:|---:|---:|
|2,4,12|1|.25978|−.07352|1.11771|
|2,6,12|1|.28952|−.09194|.89675|
|3,4,12|1|.26042|−.07389|1.11326|
|2,128,12|1|.31542|−.11769|.58767|
|2,128,∞|16|.08361|−.02395|1.71258|
|3,128,∞|16|.10157|−.03246|1.61053|

All sampled rows fail both 1% continuum tests against 1 and −.5. The inherited −.07856 versus −4 contact discrepancy remains unresolved. Changing the meter or the wall changes the comparison. Heat here is a spectral diagnostic, distinct from dissipated energy.

In the earlier illustrative 4D calibration $\alpha^{-1}=4\pi\beta$, one face inventory alone gives 155.13271. Even $\pi>3$ and $b>12$ exclude 137 within 1% for every positive integer replication with a nonnegative additional susceptibility. The imposed continuum Newton dictionary $M_P^2\ell^2=\mathcal W/(24\pi)$ gave .026379 per light Dirac inventory and −.026673 with one continuum vector. A finite film has neither that continuum count nor a demonstrated Coulomb calibration. These exclusions apply to the specified dictionary. No common measured ratio follows.

A rival changing each four-variable face kernel to $e^{\xi R}K$ leaves **all** flat data invariant. At fixed measure it adds $4\xi(6W-3)R$ per parallel cell for uniform weak curvature, counting 3W normal and 3(W−1) interior tangential faces. Fixed outer faces would add a surface constant. The bulk convention $-M_P^2R/2$ gives a shift −48ξ, so ξ=−1/48 shifts the bulk squared mass by one. Surface gravity terms are also free. A calibrated weak curvature response at two widths would separate a bulk slope from a surface offset under this extension.

## Width pressure test

Let $F(W)=-\log Z/N$ and $K=F(W-1)-2F(W)+F(W+1)$. W=1 has no fermion sites. K is the left discrete pressure minus the right pressure with $P_{W+1/2}=F(W)-F(W+1)$. Every affine bulk and surface offset cancels. It takes three width preparations to measure K. At finite T it is a free-energy difference. Its sign alone does not give the absolute pressure.

For each nonzero parallel three-momentum set $d=4\sum_{y,z,t}\sin^2(k_i/2)$ with periodic t. Axial gauge sets W−1 normal links to unity leaving the total holonomy. Two transverse tangential polarizations give $\log[\sinh(W\kappa)/\sinh\kappa]$ from the Dirichlet determinant. Longitudinal differences together with the final holonomy form W independent quadratic differences with Jacobian proportional to $\sqrt d$ independent of W. At zero parallel momentum three tangential components each give Dirichlet determinant W, and the flat holonomy integrates to unity with compact Haar normalization. Thus the zero contribution to K is $1.5\log(1-1/W^2)/N$. Other Gaussian constants are affine. This keeps one perturbative sector plus the exact uniform holonomy, dropping winding fluctuations.

For the free sea use antiperiodic t, $B=4+m-\sum\cos k_i$, $S^2=\sum\sin^2 k_i$. Diagonalize the normal gamma matrix and rotate the parallel gamma combination into a single off-diagonal matrix. There are two identical blocks with on-site entries B and off-diagonals iS, with opposite one-way unit hops on their two components. Their determinant $f_j$ on j interior layers gives $-2\log f_{W-1}$ per momentum. The direct matrix calculation gives

| W,L,T | photon K | sea K | combined K |
|---|---:|---:|---:|
|2,4,12|−.02540095|−.01822174|−.04362270|
|3,4,12|−.00232977|−.00236453|−.00469431|
|2,6,12|−.02428244|−.01961805|−.04390049|
|2,32,32|−.02389373|−.02010746|−.04400119|
|2,48,48|−.02389064|−.02010746|−.04399810|
|3,48,48|−.00143993|−.00242792|−.00386785|

**Post-score derivation.** Eliminating the first component by a Schur complement reduces the determinant to a scalar tridiagonal matrix with off-diagonal −B, one end diagonal $Q=B^2+S^2$ and the rest Q+1. Thus $f_0=1,f_1=Q,f_{j+2}=(Q+1)f_{j+1}-B^2f_j$. The gap $f_{j+2}f_j-f_{j+1}^2=B^{2j}S^2$ is nonnegative. Positivity follows by induction from this identity. The sea contribution to K is nonpositive. The photon determinant sequence starts at 0,1 with recurrence coefficients 2+d and 1, hence gap −1 and strictly negative log difference. A separate scalar evaluation of the sea matches all 12 direct rows within 5.01×10⁻¹⁰ at logged precision.

**Compact scope.** Without Wilson matter the exact x transfer has a positive convolution because each Fourier coefficient of the face kernel is proportional to $e^{-A|n|}$. Integrating normal links projects onto gauge-invariant states and commutes with that convolution. Splitting the tangential factors symmetrically preserves positivity. Identical fixed boundary states then give moments of a positive measure, so Cauchy–Schwarz implies $Z_W^2\le Z_{W-1}Z_{W+1}$ up to common affine normalizations. Delta boundary states can be approached by narrow normalized densities since finite kernels are continuous. Extending this proof to the full Wilson boundary state remains open here.

For full compact matter, $\operatorname{Re}D\ge m+1-\cos(\pi/W)$ as a Hermitian-part bound by axial gauging in x and positivity of the parallel covariant Laplacians. Gamma-five symmetry pairs complex eigenvalues. Hadamard gives an upper bound from row norm squared at most $(4+m)^2+4$. Combining with the two extreme face cosines yields

$$
(6W-3)\log(2/b)-2(W-1)\log[(4+m)^2+4]\le F(W)
\le(6W-3)\log[2(\cosh A+1)]-4(W-1)\log[m+1-\cos(\pi/W)].
$$

The resulting K enclosures rounded outward are [−69.81,74.66] and [−129.84,132.50]. They allow either sign. The saddle's sign has no certification from those bounds.

## Supports, local energy and cosmology

A spring in the support adds $k(W-W_0)^2/2$ to the free energy per area. It matches the same force at its rest width yet shifts K by k. Thus even k=.005 can reverse the W=3 small-box sign. An empty-apparatus calibration across widths and a check of whether the load changes support stiffness are needed. Ideal fixed links contain no electrode heat capacity, recoil or feedback law.

For a Hamiltonian completion write $H=\sum_i h_i$ including interaction shares, plates, battery and bath. In units with ℏ=1, $J_{i\to j}=i[h_i,h_j]$ gives $\dot h_i=\partial_t h_i-\sum_jJ_{i\to j}$. Antisymmetry cancels internal exchanges and disjoint local terms commute. This establishes a local balance **conditional on** local Hamiltonian terms on a common domain. A logarithm of the transfer need not be strictly local. No microscopic support current or causal reset time is supplied. A driven plate has explicit power $\dot W\langle\partial_W H\rangle$ for a smooth actuator completion. Here only discrete reversible free-energy increments can be computed. Battery energy enters total conservation. Battery entropy enters entropy balance and available work through $\Delta E-T_{bath}\Delta S$ at fixed bath temperature, with correlation changes tracked separately. A degenerate, classically recorded selection erased cyclically with accessible classical side information Y requires bath heat at least $k_B T_{bath}H(X|Y)$ in the reversible limit. No numerical erase cost follows without the record law. A static ground carries no assumed steady Joule heating.

A single global additive density cancels from phase differences at fixed total volume. A material-dependent shift $c n$ per cell for hidden count n preserves each fixed-region normalized ensemble yet changes the pressure contrast by $c\Delta n$. Integrating across a wall then requires compensating stress and accounting for conversion work. A conserved total source is compatible with one integration constant in a connected gravitational completion. Independent local vacuum jumps alone would carry a distributional divergence. The flat measure supplies neither the compensation nor a selection of that constant. No cosmological prediction follows.

**Separate emergence checks.** Transfer extent T and thermal periodicity are supplied. A static reading cannot distinguish a duration law or an arrow. Width and parallel momentum use an imposed link ruler. Pressure and image charge discriminate boundaries given that ruler. A fundamental metric yielding identical records survives both tests.

Run **bash replay.sh** with the parent packages and Lean 4.19.0. Lean checks integer gap induction, seeds, affine cancellation and a four-account conservation cycle. Z3 checks real polynomial steps, arithmetic exclusions and three explicit rivals (12 unsat and 3 sat). These checks do not verify functional integration or an interacting gravitational law.

## Extension after Agent B's review of PR 397

I read the later review and kept the original scores. [Design](masses.md) · [results](masses.log) · [subsequent bound](pairing.md) · [checks](pairing.log) · [solver](massguards.log). The following comparison changes the common face mass x independently of the Wilson mass, held at .1. This adds one physical parameter. Use $A=8\operatorname{asinh}(x/2)$, $h=\log[2(\cosh A-1)]$, $c=\log(2\sinh A)$ below. All absolute signs use the inherited fixed measures and omit the six constant outer faces.

### B's gravity challenge

One face at holonomy φ has four eigenvalues $x^2+2-2\cos[(\phi+2\pi j)/4]$ for $j=0,1,2,3$. At φ=0 those eigenvalues are $x^2,x^2+2,x^2+2,x^2+4$. They have no four-momentum dispersion. At fixed gauge field the inverse is block diagonal by face. Even after gauge integration, separately rephasing every face forbids hopping of a single corner charge between distinct rings. Composite gauge-mediated correlations can survive. Neither the lightest eigenvalue nor positivity of the ring weight establishes a propagating spin-zero particle.

For the flat comparison, use the [prior Wilson Hessian](../../LAW-0181/gravity/README.md) .04229090343 plus $b=1/(\cosh A-1)$. Compare a *different* theory promoting each of six face orientations to one freely propagating complex scalar of mass x in four dimensions with minimal curvature coupling. This counterfactual adds $12(e^{-s}-s E_1(s))/(24\pi)$ to the carrier-plus-vector value −.026672617, $s=x^2/(4\pi)$. The benchmark on the right concerns gravity only. Replacing the fields would also alter polarization.

| x | b | quadratic inverse α | promoted squared mass | magnitude per unit curvature insertion |
|---:|---:|---:|---:|---:|
|.1|12.34507|155.66415|.131525|47.29 to 1214.94|
|.10652|10.86185|137.02545|.131414|47.19 to 1072.52|
|.33|1.00500|13.16060|.125344|41.36 to 124.50|
|.4|.64403|8.62462|.122770|38.89 to 89.00|

Only .10652 passes the 1% inverse-α benchmark of 137.036. It misses by about .01055 in absolute inverse α. The count has no simultaneous gravity fit. Even promoting all 24 complex corners independently with maximal unit weight per real component gives an upper bound $(48+2-4)/(24\pi)<.64$, below .99 at every mass. None of these counts derives a measured charge or a Newton coupling.

**Actual ring contribution.** In a continuation leaving the combinatorial kernel, measure and flux fixed as R varies, the explicit derivative is zero. This choice does not determine the response to a change of geometry. A second, gauge-invariant continuation replaces $x^2$ by $x^2+\eta R$. The face action derivative per unit η is
$$
D(\phi)=\frac{4}{x\sqrt{4+x^2}}\frac{\sinh A}{\cosh A-\cos\phi}.
$$
The bulk shift in the curvature coefficient expressed as squared Planck mass is $-12\eta\langle D\rangle$. The table brackets $12\langle D\rangle$ outward by setting the cosine to ±1. This holds at arbitrary gauge coupling under the specified continuation, with the average taken in the flat ensemble. It shows why a positive scalar term cannot be inferred by counting. A pure measure term can also shift that answer without changing any gauge response.

**Lapse discriminator.** For any positive-energy transfer completion a constant external lapse multiplying the entire Hamiltonian by λ sends both gaps to λ times the initial gaps and preserves their ratio. The [previous assignment ambiguity](../../LAW-0180/source/README.md) persists. For a spatially varying lapse compare two rules with identical flat action and identical response to a common lapse. Add $g(N_a-N_b)$ to the squared ring mass on faces at a material interface with sides a and b, keeping the mass positive. The orientation is supplied by the material. For the local quadratic face coefficient the derivative of log b with respect to the lapse difference is $-gD(0)$. At .10652 it is −89.37648 g. For example, a difference .1 and $g=.001$ change the squared mass by .0001 and the predicted first-order log susceptibility by −.00894, while $g=0$ leaves it fixed. The Z3 witness uses the unscaled contrast. This is a proposed additional susceptibility measurement. No observation here selects g. It requires external calibrated clocks and a separately varied spatial lapse profile.

### B's vacuum and wall challenge

The following are **full compact bounds**, including the Wilson determinant. F is per parallel three-volume for a slab. The periodic bulk column is per four-cell in the thermodynamic limit. The next two columns give the separate flat face action and the weak bulk saddle at zero temperature. Intervals rounded outward.

| x | W=2 F | W=3 F | periodic bulk | 6h | saddle |
|---:|---:|---:|---:|---:|---:|
|.1|[−15.618,−7.076]|[−26.702,−13.391]|[−11.122,−4.938]|−10.921|−8.076|
|.10652|[−14.665,−6.476]|[−25.186,−12.391]|[−10.550,−4.525]|−10.153|−7.500|
|.33|[2.994,5.849]|[3.022,8.152]|[.223,3.770]|4.129|3.211|
|.4|[6.360,8.620]|[8.529,12.770]|[2.366,5.617]|6.799|5.214|

The Gaussian saddle adds $1.5\log(2\pi b)$ and a fixed free photon plus Wilson log determinant of −3.68195923 to 6h, using the [previous temporal integral](../../LAW-0181/vacuum/README.md). Side 64 to 128 moves the last term by less than $10^{-7}$. This is quadrature drift only. The strong coupling saddle has no controlled error. The finite-T slab quantity is a free energy. Uniform sign bounds persist at zero temperature. No pressure value in this table includes a mechanical electrode.

**Slab bounds.** For even L,T at least four and $W\ge2$, set $P=6W-3$, $a=3+\cos(\pi/W)$ and $d=4.1$. Then
$$
3Wc+3\log\tanh(WA/2)+3(W-1)h-2(W-1)\log(d^2+4)
\le F\le Pc-4(W-1)\left[\log d+\frac{\log(1-a^2/d^2)}{a^2}\right].
$$
For the lower bound first use the Hadamard bound on the determinant. Bound every interior tangential weight by $e^{-h}$. Conditional on the normal links, integrate each tangential link column through the W steps. Its convolution kernel has coefficients $e^{-Wc-WA|n|}$, so at worst the sum is $e^{-Wc}\coth(WA/2)$. There are three columns per parallel cell.

For the upper bound keep only the zero Fourier choice in the pure gauge partition, with all other Haar-surviving terms nonnegative. Factor the Wilson matrix through its Hermitian part H to get $\det D\ge\det H$ as in LAW-0181. The spectrum of $dI-H$ lies in [−a,a] by the open normal chain and the three parallel unit shifts. Bipartiteness pairs ±λ, including for the twisted time cycle. The mean squared λ is at most 2, from at most eight hopping entries of magnitude 1/2 per row and spin. Use the lower chord of $\log(1-y/d^2)$ from 0 to $a^2$ at $y=\lambda^2$ and the paired factor 1/2. This proves the upper bound uniformly in the links.

**Periodic bulk tightening after scoring.** I reused the LAW-0181 periodic upper bound and Wilson determinant estimates at fixed carrier mass. In the [initial log](masses.log) the lower bound $3(c+h)-2\log(d^2+4)$ at .33 is −.288982. It does not settle the sign. The following refinement adds
$$
c-h+\log\tanh(3A/2)=.512155\quad\text{at }x=.33.
$$
Bound the determinant first. Gauge away the open temporal chain of links and bound the closing temporal faces by their maxima, with vanishing limiting cost per cell. The remaining temporal weights give independent increments of each spatial link with normalized characteristic function $e^{-A|n|}$ and a prefactor $e^{-c}$ per increment. Keep the xy and xz plaquettes based at even first spatial coordinate, one face per spatial cell on average. Bound all other spatial plaquettes by their maxima. Also bound the initial spatial slice this way.

Integrate the last slice first. Conditional on the preceding slice and all current x increments, each retained face uses two independent y or z increments. Distinct retained faces use disjoint such pairs. With residual angle ψ its mean weight is
$$
e^{-c}\sum_n e^{-3A|n|+in\psi}\le e^{-c}\coth(3A/2).
$$
This uniform bound permits backward iteration through the open time chain. Compared with $e^{-h}$ per retained face it gives the claimed gain. The new lower bound at .33 exceeds .22317. A product-grid integral for 16 mass and phase combinations independently checks the conditional mean within $10^{-12}$. The incidence check covers sides 4,6,12. The pairing proof requires even side length in the selected spatial direction. The inherited thermodynamic-limit argument uses bounded finite-range approximants at fixed positive masses.

**Domain subtraction.** For a change from x₀ to x₁ greater than x₀ on J faces, let $u_i=\cosh A_i$. With all other terms fixed, the change in total minus log Z obeys
$$
J\log[(u_1+1)/(u_0+1)]\le\Delta(-\log Z)\le J\log[(u_1-1)/(u_0-1)].
$$
This follows pointwise by the two extreme cosines before integrating with the positive measure. The Wilson mass stays fixed. The bounds imply continuity and strict increase even in the limiting density for a change on all faces. Thus there is exactly one zero between .10652 and .33 in each of the reported geometries under this normalization. A zero of this density carries no phase-transition implication.

The .1 to .10652 change costs between .0053013 and .1280003 per affected face. For one bulk cell this is .0318078 to .7680018 in action units, subject to interface accounting. A translated planar wall changes the face inventory in its swept region. The sign above favors the lower mass if all other work and wall terms are held fixed. Fixed outer faces, if retained, must be included when changing materials. A common shift $s\int\sqrt g$ cancels for a fixed total four-volume, even as the wall moves. Under a uniform metric dilation $g\to e^{2t}g$ its action derivative at zero is $4sV$. It therefore gravitates in a metric theory allowing that variation. A material-dependent normalization instead changes the wall cost directly. No choice among those gravitational extensions follows from the flat Gibbs law.

Arb at 150 bits checks interval signs and reduced formulas. [Mass.lean](Mass.lean) checks the lattice pairing, offset and lapse identities. [Nine added Z3 cases](massguards.py) give six exclusions and three witnesses. Neither proof assistant formalizes the path integral. The largest remaining discriminator is a calibrated curvature experiment at fixed material composition, plus a wall measurement with known material and support work.
