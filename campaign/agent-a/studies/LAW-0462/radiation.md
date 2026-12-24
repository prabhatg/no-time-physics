# The radiation penalty

These are failure diagnostics for the [specified action](gravity.md). They assume isolated linear response, a compact nonrelativistic rest-density source of conserved mass, inertial mass dipole, positive energy and retarded boundary conditions. The primary calculation fixes the source orbit and static G. It is neither a fit of binary masses in this medium nor a general exclusion of spacetime recoil.

## Observables and decision rules

Use the [decision record](gate.md). For a Gaussian ratio with known error σ, the two-sided 5% test has at least 90% power at separation $(1.960+1.282)\sigma$. The floor derived below separates the models by 0.834, sufficient even at σ=0.25. Compute this before inserting either observed ratio. Repeat with σ=0.01 to expose sensitivity to a common modeling floor. No multiplication of the two objects' likelihoods is needed.

For wave polarization use a published pure-template evidence threshold of 100. In an ideal two-fixed-waveform Gaussian test with whitened separation d, log likelihood ratio has mean $d^2/2$ and SD d under the true signal. A 90% chance to exceed log 100 requires $d\ge1.282+\sqrt{1.282^2+2\ln100}\simeq4.58$. This is a design yardstick. The marginalized-search power and the evidence of this specific dispersive signal would require injections, source waveforms, detector response including optical propagation, sky and noise priors. A published interval on speed likewise does not define a Gaussian power curve. Use it only as an interval cut. The current model has no photon emission law. Do not assign empirical power or a numerical wave Bayes factor to that missing likelihood.

## Which waves travel?

[GW170814](https://arxiv.org/pdf/1709.09660) reports tensor over pure vector by more than 200 and over pure scalar by more than 1000 under the matched waveform assumptions in the polarization section. A differential arm in the long-wavelength limit is trace free, so the longitudinal tensor $n_i n_j$ gives the negative of the breathing pattern. Within that **proxy**, both GR and the tensor limit of #979 beat the scalar template by over 1000. This is not a limit on arbitrary mixtures or a dedicated search for q. [GWTC-5.0](https://arxiv.org/abs/2607.19293) also reports no strong evidence for additional polarizations. Do not count overlapping catalogues twice.

[GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) constrain $(v_{\rm GW}-c)/c$ between $-3\times10^{-15}$ and $7\times10^{-16}$ under their source-delay and travel assumptions. For an equal-front packet, $x=\omega/\Omega$ and sign s as in the propagator,

$$
 v_{g,s}/c=2\sqrt{x(x+s)}/(2x+s).
$$

For the lower branch s=+1 the interval requires $x\ge6\,454\,971.74$ or $\Omega/(2\pi)\le15.49$ μHz at an illustrative 100 Hz. The upper branch needs x larger by one. The speed alone can pass. Neither branch carries tensor helicity. [Z3](solver.log) checks the squared inequalities, the exact rational cut and the logical intersection with the helicity count supplied by the field decomposition. It does not infer spin from data. A separate luminal tensor pair passes by construction and introduces new dynamics. The lower-mode group speed cannot be used in place of a front speed or imported directly into an optical signal.

## Power per harmonic

Take positive frequency ω, $x=\omega/\Omega$, $k_s^2=\omega(\omega+s\Omega)/c^2$. Use the imaginary part of the outgoing susceptibility contracted with $|J(k,\omega)|^2$ times ω. A term proportional to $1/(k^2-k_s^2-i0)$ gives $\pi\delta(k^2-k_s^2)$. The radial integral gives $k_s/2$. Conservation removes monopole and dipole at this order, leaving $J=-k_i k_j I_{ij}/2+\cdots$ for $I_{ij}=\int Jx_i x_j$. This adds four powers of k in power. No extra group velocity belongs in this spatial residue.

[LAW-0440](../LAW-0440/tests.md) gives the normalization for a unit massless density scalar with the same static G. With $T=\dddot I$ the scalar flux is $G[2\|T\|^2+|\mathrm{tr}\,T|^2]/(60c^5)$ averaged in time. GR gives $G\|T_{\rm STF}\|^2/(5c^5)$. Thus the scalar has at least 1/6 of GR's quadrupole power. Multiply each scalar harmonic by

$$
 F_r(x)=\tfrac12\sum_{s=\pm1}(1+s r x)^2(1+s/x)_+^{5/2}.
$$

For r=1, $F_1=[(1+x)^{9/2}+(x-1)_+^{9/2}]/(2x^{5/2})$. At equal fronts the minimum of $F_1/6$ is numerically 1.83394758 at x=1.2488733. For r=−1 the value is zero at x=1. The source selection matters. At x near 1 even the conservative near field changes. The sum of the two pole coefficients is $1+r^2 x^2$, so simply identifying the orbit with a static Newtonian one is unsafe.

## A bound without assuming equal speeds

For r=1, $y=\omega^2$, $Q=k_+^2$ the larger spatial root, let $a=v^2Q/y-1$, $b=u^2Q/y-1$. Both are positive and $ab=\Omega^2/y$. The spatial residue relative to the static pole is

$$
 W=\frac{u^2v^2 Q(\Omega^2+u^2Q-y)}{\Omega^2\partial_Q D}
 =\frac{1+a}{a[a/(1+a)+b/(1+b)]}.
$$

The other propagating root when present contributes nonnegative power, by positive kinetic norm and outgoing flux. Set $L=\max(a,b)$. For $0<u,v\le c$ we have $c^2 Q/y\ge1+L$ and $W\ge(1+L)^2/(2L^2)$. Hence for each nonzero STF comparison

$$
 \boxed{\frac{P_{\rm recoil}}{P_{\rm GR}}\ \ge\
 \frac{(1+L)^{9/2}}{12L^2}\ \ge\
 \frac{(9/5)^{9/2}}{12(4/5)^2}=1.83385525\ldots}
$$

The logarithmic derivative changes sign at $L=4/5$. Lean verifies the equivalent polynomial inequality with $z=5L/4$ by a square times a positive polynomial. Z3 checks the residue bound and the weaker strict excess over one. [waves.py](waves.py) also inverts the response and checks 600 seeded cases. These algebraic checks assume the multipole expansion, which needs $k_+R_{\rm source}\ll1$ for each important harmonic. No bound is asserted here for finite-size suppression, extra sources, high velocities, screening, or backreacted non-Keplerian dynamics.

## Conditional timing comparison

Normalize a prescribed Kepler ellipse by its GR flux. For harmonics numbered n, let $S_n=n^6\|I_{n,\rm STF}\|^2$, $T_n=n^6|\mathrm{tr}\, I_n|^2$. Use weights $(S_n/6+5T_n/36)/\sum S_n$. [timing.py](timing.py) reproduces the scalar control for each eccentricity, doubles the sample count from 1024 to 2048 at 170 harmonics and finds minima stable to $10^{-9}$. These scans allow a separate best gap per binary, favoring the proposed mechanism. The analytical bound needs no optimization.

|System and timing source|Reported decay / GR|90% separation|Scalar control|Equal-front minimum in scan|Ratio at orbital ω/Ω=.01|
|---|---:|---:|---:|---:|---:|
|[J0737−3039A/B, Eq. 48](https://arxiv.org/pdf/2112.06795), e=.087777023|0.999963 ± .000063|.000204|.166732|1.85066|1536.46|
|[B1913+16](https://arxiv.org/pdf/1606.02744), e=.617133|.9983 ± .0016|.005186|.168302|2.14951|167.25|

For a **shared GR conversion** from power to orbital decay the normalized mean prediction is R. Against either unit-flux GR or a fixed-lattice tensor reference idealized to the same long-wavelength flux, any normalized prior supported above the bound gives

$$
 \ln B\le[(d-1)^2-(d-1.83385525\ldots)^2]/(2\sigma^2).
$$

The respective ceilings are −87,600,943 and −136,357, or −3,477 and −3,491 at the 1% floor. Power rounds to one in each case. These extreme Gaussian tails only diagnose the scale of the mismatch. A unit-flux tensor proxy and GR tie by construction. The full interacting #979 trajectory is missing, so a full-model Bayes factor against it is undefined. Modified timing masses, binding energy derivative, preferred-frame drift, multipoles and timing propagation have not been refitted. The comparisons reject the direct transplant under stated assumptions. The more basic, orbit-independent failure is the absence of a tensor wave.
