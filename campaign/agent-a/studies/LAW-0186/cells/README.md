# Face centers give a positive charged transfer

[Design](plan.md) · [Simulation](cell.py) · [Measurements](cell.dat) · [Block analysis](read.py) · [Scores](read.log)

**A different gauging keeps the entire improved free scalar polynomial.** It costs more physical variables and uses a different photon action. The negative minor in the [direct construction](../improved/README.md) is a statement about paths through the gauge field, stronger than a test of free dispersion.

## One four-dimensional incidence rule

Take the integer grid with all half-step sites, putting compact U(1) links and the Wilson action β=2 on that fine grid. Place one complex unit-charge field φ of mass parameter .1 on the integer sites. Introduce one complex unit-charge auxiliary χ per nonempty-dimensional elementary face including edges and four-cells. Its location is the face center. For each subset S of k active axes let

$$
p_S=(2/3)^k(1/3)^{4-k}=2^k/81.
$$

For each face f of that type add to the action

$$
6h\, p_S\, \frac{1}{2^k k!}
\sum_{v\ {\rm corner}}\sum_{\gamma:v\to f}
|\chi_f-U_\gamma\phi_v|^2,\qquad h=.25 .
$$

Sum over the k! shortest half-step routes to the center. The order of operations matters. Average the squared differences. Squaring an average first would remove path fluctuations. The scalar mass term is $.01\sum|\phi|^2$. Every term is gauge invariant and all four axes have the same rule. The links, fields and extra fine spatial states are real costs of this construction. No parameter was fitted to match observed velocities.

Integrating χ with normalized Gaussian factor $6hp_S\,d^2\chi/\pi$ gives per face $6hp_S[\mathrm{mean}|\phi_v|^2-|\mathrm{mean}(U_\gamma\phi_v)|^2]$. If A maps the coarse field to the latter mean weighted by $\sqrt{p_S}$, the remaining matrix is

$$
H=.01I+1.5[(80/81)I-A^\dagger A].
$$

Each corner belongs to $2^k$ translates for each S. This explains the diagonal normalization. Jensen's inequality implies $H\ge.01I$ for all links. The determinant enters the gauge measure as $1/\det H$. It contains closed transports made from the same covariant averages. At trivial connection the face mean has squared form factor $\prod_{i\in S}\cos^2(p_i/2)$. Including the empty subset with its canceling constant gives

$$
\sum_S p_S\prod_{i\in S}(1-x_i/4)=\prod_i(1-x_i/6),\qquad x_i=4\sin^2(p_i/2).
$$

Thus the exact scalar inverse of LAW-0185 is recovered. The rule with independent inclusion probability q gives the product of $1-qx_i/4$. Matching the previously chosen free improvement after normalizing the quadratic term requires q=2/3. The order does not predict q. Every q in (0,1) treats axes equally and gives the same leading scalar speed after dividing out the overall kinetic normalization. Keep this separate from the finite-spacing improvement.

The fine Wilson photon in coarse units has the small-momentum inverse $p^2-\sum_i p_i^4/48+\cdots$ including the continuation axis. Its quartic angular coefficient is one quarter of the unimproved coarse Wilson value. That reduction comes from the finer gauge spacing. It does **not** reproduce the b=1/48 photon. Coarse sampling also folds higher momentum bands. Isolated light branches must still be checked in an interacting state.

## Positivity after physical projection

Choose any one axis for transfer. Keep the full spatial link data at times 0,1 and the fields on those slices, including spatial face centers. Condition on all spatial links and all face centers at 1/2. A corner-to-center path from time 0 never goes beyond 1/2, and the reflected path from 1 never goes below it. Every Wilson plaquette also lies in one half. Split outer slice actions between adjacent slabs, and middle spatial action equally between halves. The two halves have identical conditional weights upon reflection and reversal of the time links. Integration over their independent normal links gives a kernel

$$
K(X,Y)=\int dZ\, B(X,Z)\overline{B(Y,Z)},\qquad
\langle f,K f\rangle=\int dZ\left|\int dX\,\overline{f(X)}B(X,Z)\right|^2\ge0.
$$

One may first take bounded test functions with compact scalar support. Finite-volume Gaussian convergence follows by completing the positive center squares and using the scalar mass. Haar projection onto gauge-invariant functions preserves this inequality. This is an interacting argument at any finite positive β. [Enumeration](../guard.log) checks 633 oriented corner/path possibilities per axis, including the empty subset. The finite Gram identities in Lean and Z3 support the factorization. The functional integral proof is analytical. Projecting out hidden degrees of freedom at every measurement does not automatically give a Markov transfer on coarse φ and links alone.

This is stronger than squaring an indefinite transfer and discarding the odd slices. A squared eigenvalue alone cannot reveal the sign of its root. Here the auxiliary construction specifies the microscopic gauge transport, the physical cut and its enlarged boundary algebra.

## A quantitative sea test

Sample the fine pure Wilson measure by checkerboard conditional von Mises heat baths, which are valid because all fine side lengths are even. Reweight by the exact determinant of the coarse Hermitian matrix. Unit-normalized scalar measure $d^2\phi/\pi$ fixes the additive convention for the free-energy cost. Both starts discard 60 sweeps then take 32 samples separated by three sweeps. Coarse T=6. Test the free spectrum and random gauge transformations of the full matrix to 10⁻¹⁰. Report the self-normalized shift of the fine plaquette from pure Wilson, the mean real H-inverse transported over a straight coarse spatial link, and the determinant contribution $-\log\langle1/\det H\rangle_{\rm Wilson}/V$. Errors in the [log](read.log) delete blocks of four. Reweighting sample size measures weight spread only.

| L, start | Weight ESS of 32 | Plaquette shift | x transport | Determinant cost/site |
|---|---:|---:|---:|---:|
| 2 flat | 31.42 | .000226 | .12604 | .18036 |
| 2 random | 31.67 | .000061 | .08936 | .19697 |
| 3 flat | 31.67 | .000173 | .06440 | .19483 |
| 3 random | 31.66 | .000265 | .05050 | .19784 |
| 4 flat | 31.29 | .000130 | .05695 | .19615 |
| 4 random | 30.94 | .000361 | .05424 | .19746 |

At L=4, flat x,y,z transports are .05695, .05697, .05684. The fine plaquette is .86458±.00022 vs .86054±.00056 from random initial links. Good weight overlap is insufficient to reconcile these samples. They demonstrate motion and a working feedback computation. No asymptotic charged pole, confinement decision or interacting limiting-speed estimate comes from this small ensemble. The next independent test should hold the coarse matter polynomial fixed, change the compact connection rule and compare physical transfer, flux tunneling and momentum-resolved neutral energies.
