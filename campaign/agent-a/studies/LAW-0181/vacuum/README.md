# The absolute vacuum sum depends on the measure

**Analytical result for the full Euclidean proposal.** With normalized gauge Haar measure, complex corner measure $d^2z/\pi$ and Grassmann convention $\det D$, the limiting free energy per four-cell $f=-\lim V^{-1}\log Z$ at m=.1 lies between **−12.122364 and −4.938557**. There is exactly one zero for m positive, between .2 and .4. It can be moved by a constant per cell without changing any normalized correlator. This is a result on the absolute normalization of a transfer weight. It is not a prediction of the cosmic vacuum density.

Independent internal challenge using the [parent protocol](../protocol.md) and [previous heat convention](../../LAW-0180/ladder/README.md). [Design](protocol.md) · [bounds](bound.py) · [Arb intervals](bound.log) · [sums](audit.py) · [all grids](audit.log). The sign and uniqueness argument was developed after the first, looser bounds. No separate calibration or observation enters.

## Full determinant bounds

Take even periodic extents approaching infinity, with antiperiodic fermion time. Define
$$
 A=8\operatorname{asinh}(m/2),\quad c=\log(2\sinh A),\quad h=\log[2(\cosh A-1)].
$$
One Gaussian ring integrates to $w(\phi)=1/[2(\cosh A-\cos\phi)]$, since the product of the four twisted cycle eigenvalues gives the denominator. Keep its constant normalization. Let $f_p$ omit the mobile Wilson determinant. Then
$$
 3(h+c)\le f_p\le 6c+\tfrac12\log\tanh(3A).
$$
For the lower bound use the maximum weight $e^{-h}$ on all spatial faces and one closing temporal layer. With the remaining temporal links gauged to one, the temporal plaquette differences on open strings have independent Haar measure. Each gives $e^{-c}$ after integration. The omitted layer has zero limiting density. For the upper bound expand $w=e^{-c}\sum_{n\in\mathbb Z}e^{-A|n|}e^{in\phi}$. Link integration selects closed integer surfaces with nonnegative weights. Retain only spatial cube boundaries with even spatial base parity on each slice. Their faces are disjoint, giving a factor $\coth(3A)$ per selected cube, V/2 cubes. Extra surfaces increase Z.

The Wilson matrix is $D=(4+m)I-K$ with K a sum of four unitary spin-projected covariant shifts. Its Hermitian part is $H=m+\sum_\mu(1-\Re T_\mu)\ge m$, where $\Re T=(T+T^\dagger)/2$. Gamma-five hermiticity pairs conjugate eigenvalues and all real eigenvalues are positive. The squared singular values average $(4+m)^2+4$ by the shift trace on large periodic boxes, yielding the upper bound below. For the lower bound factor $D=H^{1/2}(1+iX)H^{1/2}$ with X Hermitian. Thus $\det D\ge\det H$. Apply concavity of log determinant to H as the mean of four positive matrices $m+4(1-\Re T_\mu)$. Each unitary shift decomposes into straight cycles with a boundary twist. Their normalized log determinants converge uniformly over twists to the circle integral. Per spin that integral is $b=\log 2+\operatorname{acosh}(1+m/4)$. Consequently
$$
 4b\le V^{-1}\log\det D\le 2\log[(4+m)^2+4]
$$
in the limit. Subtract the upper bound from the lower face bound and conversely for the full interval. No independence of the sea and link configurations is assumed.

For fixed positive m the pressure limit follows by uniform local approximation. Expand the trace log of $1-K/(4+m)$ by powers. The discarded per-site tail after length R is bounded by $4\sum_{j>R}(4/(4+m))^j/j$. Keep real parts. A finite truncation is a bounded finite-range interaction on compact links. Cutting into boxes alters its log partition function by at most a constant times the number of sites within its range of the cuts. Tiling and letting box size grow gives a boundary-independent limit, then the uniform tail removes the truncation.

**Uniqueness of this convention's zero.** The full upper bound is negative at .2 and increasing below it. Indeed $A\le4m$, $A'=8/\sqrt{4+m^2}$ and $\coth A\ge1/A$ give $6A'\coth A>4b'$. The full lower bound is positive at .4 and increasing above it since $6A'>4/(m+4)$. On the intervening interval the normalized Wilson log derivative obeys
$$
 V^{-1}\Re\operatorname{Tr}D^{-1}\le V^{-1}\operatorname{Tr}H^{-1}\le 4/\sqrt{m^2+8m}+o(1).
$$
Use the same X factorization, convexity of the trace of the inverse, and the same one-dimensional integrals. Each plaquette contributes at least $A'\tanh(A/2)$ to the derivative of minus log weight. Thus the full slope is bounded below by $6A'\tanh(A/2)-4/\sqrt{m^2+8m}>0$, using $\tanh(A/2)>1/3$ on [.2,.4]. These uniform bounds can be integrated before taking limits. An upper slope bound follows from $6A'\coth(A/2)$, so continuity and strict increase hold even without differentiability of the limit. The four Z3 exclusions check reduced derivative and oscillator inequalities. The determinant and limit arguments are analytical.

## Free modes and the failed saddle

Write $d_i=4\sin^2(k_i/2)$, $d=\sum_i d_i$, $B=1+m+d/2$ and $Y=\sum_i\sin^2 k_i$. At trivial gauge background the Wilson determinant per four-momentum is $[1+B^2+Y-2B\cos k_0]^2$. The temporal log integral gives $2(\log B+E_f)$ with $\cosh E_f=(1+B^2+Y)/(2B)$. The vacuum sign is negative. Both the mass gap $\log(1+m)$ and the normalization term matter.

For a separate **Gaussian saddle estimate**, expand the face action to curvature $\beta=1/(\cosh A-1)$ and ignore the gauge dependence of the mobile determinant. Each nonzero four-momentum has three transverse Gaussian directions. Dividing by the site gradient orbit leaves one Jacobian factor $\sqrt{\hat k^2}$, with $\hat k^2=d+4\sin^2(k_0/2)$. Equivalently a maximal-tree gauge removes one phase per site up to global modes. The two net transverse modes yield $\langle\log\hat k^2\rangle=\langle E_\gamma\rangle$, $E_\gamma=2\operatorname{asinh}(\sqrt d/2)$. The three integrated Gaussian coordinates contribute $3\log(2\pi\beta)/2$ with normalized Haar. Harmonic modes have zero limiting density. This gives
$$
 f_{saddle}=6h+\tfrac32\log(2\pi\beta)+\langle E_\gamma-2E_f-2\log B\rangle.
$$

| m | Photon plus negative sea energies only | Saddle | Full interval, rounded outward |
|---|---:|---:|---:|
| .4 | −1.07605 | 4.94320 | [1.7384,4.7351] |
| .2 | −1.00000 | −1.76244 | [−5.6219,−.6056] |
| .1 | −.96202 | −8.07592 | [−12.1224,−4.9385] |
| .05 | −.94312 | −14.30990 | [−18.4078,−9.1736] |
| .01 | −.92806 | −28.77095 | [−32.8888,−19.2706] |

At m=.1 the pieces are −10.92066 from face normalization, +6.52670 from Gaussian measure, +1.99971 photons, −2.96173 sea, and −2.71994 Wilson normalization. The predicted absolute sign change relative to zero-point-only counting occurs at .4. The .4 saddle also **exceeds the rigorous upper bound**. Grid refinement only checks its quadrature. The 64 to 128 drift in all five sums is below 1e−7. A field-independent rescaling multiplies Z by $e^{aV}$ and shifts f by −a. Even a fixed common shift in two regions cannot generally erase both values at different m. A physical source requires the metric dependence of all these terms and boundary stress.

## Heat projection on the same Gaussian transfer

At m=.1 choose one Abelian generator. For each spatial transverse mode the symmetric site-slice transfer has half the potential on either side of a kinetic convolution. Its kernel is proportional to $\exp[-\beta((q'-q)^2/2+d(q'^2+q^2)/4)]$. The ground wavefunction is proportional to $\exp(-\beta\sinh E_\gamma\,q^2/2)$. The conjugate variance is $\beta\sinh E_\gamma/2$. Interchanging kinetic and potential half factors gives an electric mid-slice reading with variance $\beta\tanh(E_\gamma/2)$ by Fourier transformation of the half-potential-weighted state and application of the half kinetic factor. They agree at leading small k but differ by $1+d/4$. This is a timing convention for the meter. Neither is the exact compact flux variance.

Multiply each variance by $(d_y+d_z)/d$ and average over normal x momenta on the 128³ grid, dropping the uniform zero. Reuse the [earlier D and C definition](../../LAW-0180/ladder/README.md), $s=r/(4\pi)$, $W_v=2+12rC$. Add one light Dirac field with proper-time proxy $W_f=2[e^{-x}-x E_1(x)]$, $x=s\log^2(1+m)$. Independent face variables have no common hopping field between faces, hence no extra propagating continuum scalar is counted. Their local curvature dependence is unknown.

| Meter | r | rD | rC | Vector | Total | Continuum total |
|---|---:|---:|---:|---:|---:|---:|
| Site | 1 | .33166 | −.13593 | .369 | 2.358 | −2.011 |
| Site | 4 | .22530 | −.08799 | .944 | 2.908 | −2.036 |
| Site | 16 | .15474 | −.06440 | 1.227 | 3.114 | −2.113 |
| Electric | 1 | .61854 | −.32308 | −1.877 | .112 | −2.011 |
| Electric | 4 | .68800 | −.20312 | −.437 | 1.526 | −2.036 |
| Electric | 16 | .24443 | −.09116 | .906 | 2.793 | −2.113 |

Both gates fail on both meters. A heat projection of this weak state does not determine the contact term of the full transfer. Run **bash replay.sh** with the parent packages and python-flint. The heat parameter is a spectral regulator, distinct from any thermal or dynamical clock.
