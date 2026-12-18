# Which degrees of freedom did the area test count?

[Protocol](forecast.md) · [Extension](extension.md) · [Raw trials](sj.log) · [Grouped results](summary.log) · [Code](sj.py)

## State before any deletion

Use the exact generator, time sorting, Poisson count draws and link builder of [302](../LAW-0302/paths.py), then check every signed chain total against the stored rows including termination. Choose the first 12,12,6 histories at target counts 128,512,2048. Reuse the same orders for r=2,4,8. Let L have entries 3 on links, −4 when there is one intervening event and zero otherwise. In units of the nonlocal length, $X=L/(2\pi\sqrt6 r^2)$ and $G=D I+X+c\log(I+UX)$. Compute every nonzero power. To express the density-normalized point kernel in units of $\ell^{-2}$ multiply the dimensionless matrix by $r^2$ (density $r^4$ in $\ell_k$ units and field dimension two). The contact drops out.

Set $Q=i r^2(G-G^T)$, $W=Q_+$. The finite spectral theorem gives a Hermitian Q and conjugation pairs its positive and negative eigenvectors. Hence $W\succeq0$ and $W-W^T=Q$. Transfer.gram and paired check the scalar sums and paired eigenvalues. Diagonalization itself uses the written spectral argument. This is a Gaussian state prescription for that commutator. It makes no assertion about a continuum vacuum or a Hamiltonian ground state. The largest entrywise commutator discrepancy over 90 tests was $4.81\times10^{-15}$ or less. There are 30 distinct order draws.

For $M=2048,r=4$ the means of the real two-point function at spacelike invariant separations in [1,2], [2,3], [3,4] in ℓ units are .005995, .002485, .001152. The corresponding massless Minkowski values averaged over the same pairs are .011476, .004101, .002093. For timelike pairs they are −.002437, −.005515, −.003333 versus −.012413, −.004298, −.002163. Average within each order before averaging orders. These finite regions have large boundary contributions. The dressed model also contains a massive tail. The comparator is a prescribed target.

Use the parent half-height $R=(3M/2\pi)^{1/4}$, plane waves along x with envelope $\exp[-8t^2/R^2-9|\mathbf x|^2/(2R^2)]$, normalized to unit squared norm on each sample. Compare the real symmetric W with the massless reference. For spatial separation d and temporal lag t the latter uses
$$\Re\int_0^\infty {dp\over4\pi^2}e^{-(\epsilon+it)p}{\sin(pd)\over d}=
{1\over4\pi^2}\Re{1\over d^2+(\epsilon+it)^2}.$$
The displayed equality applies the real part to the integral. Eight radial quadrature checks are in records.py. This convergence factor regularizes continuum point self-noise. Detector projections of the discrete state are unmodified. This asymmetric comparison is sensitive to the regulator. Removing self-terms tests the off-diagonal signal separately.

| kℓ | SJ | Vacuum ε=.2 | Vacuum ε=.4 | SJ off diagonal | Vacuum off diagonal ε=.2 |
|---:|---:|---:|---:|---:|---:|
| 0 | 3.006 | 3.322 | 2.642 | 2.082 | 2.689 |
| .5 | 2.435 | 2.404 | 1.773 | 1.511 | 1.771 |
| 1 | 1.560 | 1.161 | .620 | .636 | .528 |
| 1.23 | 1.311 | .871 | .360 | .387 | .237 |
| 1.5 | 1.143 | .710 | .220 | .219 | .077 |
| 2 | 1.010 | .637 | .161 | .086 | .004 |

The primary full comparison fails 20% by kℓ=1. No edge was identified by this detector. Moreover invariant virtuality cannot bound spatial frequency. Every $(p,p,0,0)$ is null. An arbitrary boost can change p. The rest frame and spatial identification below are extra assumptions.

## What a projection changes

On two minima and two maxima separated in time by 1, choose positions (0,.8) and (.4,−.4). The incidence matrix from minima to maxima is $A=((1,1),(1,0))$ in row notation. The square of the retarded off-diagonal rule vanishes. Up to a common positive scale Q has blocks $i(0,-A;A,0)$. Singular values are $\varphi,1/\varphi$ with $\varphi=(1+\sqrt5)/2$. The largest pair projector changes A to $\varphi(\varphi,1)^T(\varphi,1)/(\varphi^2+1)$. The previously spacelike 22 entry becomes $1/\sqrt5$. There is no tie. Every two-by-two matrix keeping that zero and the three nonzero links has nonzero determinant. More generally on a balanced height-two order with a unique perfect matching the determinant has just one nonzero term. Rank reduction preserving all those links and spacelike zeros is impossible. This is a family of counterexamples, not a theorem about every causal set.

For the b1,t1 pair the uncut $|A|=(A^2+I)/\sqrt5$ gives generalized roots $(1\pm3/\sqrt5)/2$. With only the largest global pair they become 1,0. The same two local records give .486508 versus zero nats. See [independent check](records.log). If a projection is interpreted only as a detector, its projected observables have extended support. The result forbids treating those as the original strictly local event fields. It does not demonstrate superluminal signalling.

## Nested entropy

Following the Gaussian generalized eigenvalue method of [Sorkin and Yazdi](https://arxiv.org/abs/1611.10281) and the cutoff issues in [de Sitter horizon calculations](https://arxiv.org/abs/2008.07697), test a specific extra prescription. Set spatial $k_*=\sqrt{1.510214644222}/\ell$ by copying the timelike sign scale despite the failed transfer. Keep $P=\mathrm{round}(V_3 k_*^3/(6\pi^2))$ positive and matching negative modes of largest magnitude, $V_3=4\pi R^3/3$. Form both W and Q with this selection. Restrict to $|t|+|\mathbf x|<aR$. Project both restricted matrices onto the largest local Q pairs by the same rule at radius aR. Solve $Wv=\lambda Qv$ there and sum $\lambda\log|\lambda|$, taking zero terms by continuity. Verify real roots paired around 1/2 outside (0,1) to tolerance. A zero budget is missing, never zero entropy. The 810 rows include 108 missing at M=128, a=.55. Compare twice the rounded ranks and no global truncation with the original local cut.

In the [summary](summary.log) at r=4, a=.70, primary S for the three parent sizes is .1563±.0229, .3594±.0228 and .6770±.0371 nats (standard errors). From M=512 the three frozen forecasts for 2048 overshoot by 6.17%, 50.14% and 112.33% for area, spatial volume and spacetime volume. One fixed-fraction comparison favors area. Its coefficient fails the transfer test.

| Cut at M=2048 | ηℓ² at .55 | at .70 | at .85 | G/ℓ² proxy at .70 |
|---|---:|---:|---:|---:|
| Primary | .007612 | .003516 | .000973 | 71.11 |
| Twice as many pairs | .020819 | .010138 | .002938 | 24.66 |
| Local only | .017685 | .011241 | .005073 | 22.24 |

Here $\eta=S/[4\pi(aR)^2]$. Primary global and local ranks at .70 are 23 and 8 pairs. The Frobenius norm of the global projected commutator on incomparable pairs divided by its total norm averages .693 at M=2048 versus below $10^{-13}$ with no global cut. These numbers measure a normalized matrix error, not a probability. Complementarity, the treatment of centers without the local projection, convergence at large separation from the outer boundary and a field-theoretic regulator remain open.

The action in [301](../LAW-0301/gravity.md) supplies $G/\ell^2=1/(2\pi\sqrt6\,\beta r^2)$. Equating to $1/(4\eta\ell^2)$ gives $\beta=2\eta\ell^2/(\pi\sqrt6 r^2)$. For the primary .70 sample at 2048, r=2,4,8 require β=.00022838,.00005711,.00001428. None match β=1. There is no global exclusion over untested r for a separately specified β. A free β can fit any one positive η. This normalization also uses a different curvature prescription from the signed response. A second ambiguity is N identical independent fields read through their normalized sum. That channel preserves the commutator and two-point function, while species-resolved entropy scales by N for the same per-copy regulator. This costs new physical content. Neither test determines Newton's constant.

Raw sj.log columns after tag, M, replicate, r are n/residual/largest eigenvalue/mean diagonal for state, lower endpoint/pair count/mean/reference for space or time, k and three full/off-diagonal pairs for wave (SJ, .2, .4), cut code/global pairs/norm ratio for leak and cut code/a/local count/global pairs/local pairs/area/S for entropy. Code 0 is local only. S=−1 marks missing.
