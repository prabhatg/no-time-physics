# What survives at short wavelength?

Take the classical supported profile of [LAW-0134](../LAW-0134/clocks.md): fixed optical interval $0\le s\le L$, $D(s)=1+B^2/T>0$ of class $C^2$, motion transverse to the bias, identical ideal Dirichlet ends, no material dispersion. The external current holding the magnetic profile has zero perturbative response. At linear order the normal scalar and z polarization have wave weight one, y has $w=1/D$. The spectral problem is $-(wU')'=\omega^2 wU$. This section tests an actual common principal cone. A quantum-corrected mismatch changes even the leading term.

## General-profile proof

Set $U=\psi/\sqrt w$, $H=(\ln D)'/2$. The y equation is

$$-\psi''+V\psi=\omega_y^2\psi,\qquad V=(\sqrt w)''/\sqrt w=H^2-H'.$$

Let $\mu=L^{-1}\int_0^L V$, $W=V-\mu$, $A=\|W\|_\infty$, $k_n=n\pi/L$ and $d=(2n-1)\pi^2/L^2$. The free normalized sine $e_n$ has eigenvalue $k_n^2$. The min–max principle gives $|\omega_{y,n}^2-\mu-k_n^2|\le A$. On the orthogonal complement of $e_n$ the free gap is at least d. The bounded perturbation and eigenvalue shift cost at most A each, so for $d>2A$ the inverse there has norm at most $1/(d-2A)$. In particular the eigenvector has nonzero nth component. Eliminate its complement in the eigenvalue equation. The diagonal term is $\langle e_n,W e_n\rangle=-L^{-1}\int_0^L V\cos(2k_ns)\,ds$ and the remaining quadratic form has magnitude at most $A^2/(d-2A)$. This also bounds the error for finite n.

The cosine term vanishes by Riemann–Lebesgue. The result, a special case of the [regular Sturm–Liouville asymptotics](https://doi.org/10.1216/rmjm/1181069433), is

$$\boxed{\lim_{n\to\infty}(\omega_{y,n}^2-\omega_{z,n}^2)
=\frac1L\int_0^L \left[\frac{((\ln D)')^2}4-\frac{(\ln D)''}2\right]ds.}$$

The fractional rate difference is $\mu/(2k_n^2)+o(k_n^{-2})$. This is eikonal agreement for waves with matched paths and boundary conditions. The endpoint contribution $-[H(L)-H(0)]/L$ matters. A formula using only squared first gradients is insufficient. Arbitrarily pinned material clocks are outside the theorem. A geometric tidal interpretation requires caution since impedance is additional information even at fixed optical distance.

## Nonexponential profiles

Use $x=s/L$. The table gives squared gaps multiplied by $L^2$. Our [independent solver](profiles.py) transforms the operator, constructs its sine matrix from cosine coefficients and diagonalizes at sizes 320 and 448 with 4,096 and 8,192 quadrature points. It uses analytical derivatives. Agent B used a finite-difference operator on the original weight. Across the first 256 modes the largest numerical refinement change is below $2\times10^{-9}$ in the current replay. Refinement is a diagnostic, separate from the proof.

| D | Analytical limit or integral | Gap at n=256 |
|---|---:|---:|
| Constant | 0 | 0 |
| $2/(1+0.2x)^2$ | 0 exactly at all n | 0 |
| $1.25\sec^2(x/2)$ | −0.25 exactly at all n | −0.25 |
| $25(1+0.3\sin 2\pi x)/16$ | 0.47655224 | 0.47656009 |
| $1+0.8\exp[-((x-0.4)/0.15)^2]$ | 0.69821765 | 0.69824269 |

For the inverse square control $\sqrt w$ is affine. For the secant control it is proportional to cosine. Nonzero gradients may give zero or negative drift. [Complete requested cases](profiles.csv). The limit is mathematical. A usable effective theory needs $1\ll n$ and $n\pi/L$ much smaller than charged masses, the string scale and any material cutoff. Sending n to infinity in a fixed physical apparatus violates that condition.

## A finite prediction without a timing gate

Prepare one of two static fields

$$D_j(x)=\tfrac{25}{16}\exp[0.2(1-\cos(2\pi jx))],\qquad j=1,2.$$

They have the same endpoint values and derivatives, histogram, total optical length, independently surveyed coordinate length $L\int_0^1D_j^{-1/2}dx$, and integral of any local derivative-free energy density with that spatial measure. They require different current distributions. A scan, for example at $x=1/2$, identifies j. The two ends or a field histogram cannot. A calibration on the histogram alone leaves indistinguishable records with disjoint future count bands.

Normalize eigenvalues by $\pi^2/L^2$. With $\epsilon=0.1$ the potential has mean $2\epsilon^2j^2$ and only two nonconstant cosine coefficients $c_{2j}=-4\epsilon j^2,c_{4j}=-2\epsilon^2j^2$ in the $\cos(l\pi x)$ basis. Take $A=\sum|c_l|$, $B=\sum c_l^2/2$, $d=2n-1$ in normalized units. For $n>4j$ the diagonal oscillatory term is zero, and W connects the nth sine to $n\pm l$ with matrix element $c_l/2$. The squared norm of that column is B. Comparing the inverse in the preceding proof to the free complement inverse costs at most $2A/[d(d-2A)]$ by the resolvent identity. Pairing the two free denominators gives

$$z=\frac{\omega_y^2 L^2}{\pi^2}-n^2,\qquad
\left|z-2\epsilon^2j^2-\sum_l\frac{c_l^2}{2(4n^2-l^2)}\right|
\le\frac{2AB}{d(d-2A)}.$$

The event residual after N fundamental scalar turns is $N(\sqrt{n^2+z}-n)$. Rationalize it using $2n\le n+\sqrt{n^2+z}\le2n+z/(2n)$ here. [Lean](Band.lean) checks the rational bounds and separation using these formulas. The spectral argument is analytical. [Exact intervals](drift.csv) and an [independent sparse matrix implementation](observer.py) give the following cycle forecasts, rounded outward.

| j | n | Scalar turns N | Predicted drift | Guaranteed observation band with ±1/32 |
|---:|---:|---:|---:|---:|
| 1 | 32 | 400 | 0.125122 | 0.0937–0.1565 |
| 2 | 32 | 400 | 0.501956 | 0.4635–0.5404 |
| 1 | 64 | 800 | 0.125030 | 0.0937–0.1564 |
| 2 | 64 | 800 | 0.500488 | 0.4675–0.5335 |

### Observer and failure accounting

At a valid positive fundamental scalar crossing record the pre-surveyed j, chosen harmonic n, initial y phase and signed turn count. Commit the band to a protected latch, then release the stop counter. At the Nth further scalar crossing compare the unwrapped gauge turns plus endpoint phase difference, minus nN, with the committed interval. The comparator receives no timestamp, duration, speed or evaluator state. Reversing the calibrated phase sense relabels both turn and residue signs. Independent preparation offsets cancel once single stationary modes are established. Overlapping unsettled excitations invalidate the start. These profiles are reflection symmetric, so reversing the spatial apparatus is not an independent calibration.

Use a tap at $x=1/128$. The first zero after the wall lies at least $1/\sqrt{n^2+2A}$ away in normalized x by the Dirichlet bound on that first subinterval. This puts the tap before the first zero for every chosen n. The fundamental amplitude is only about 2.45% of its antinode there. The pickup needs suitable gain. Signed orientation is wired separately from a 16-bit magnitude register and a 10-bit scalar counter. A wrapped phase alone cannot detect a lost turn. The ideal resource budget includes preloaded modes, stored bias energy, supporting current, phase references, a blank record and counter work. No indefinitely operating readout, costless reset or noninvasive pickup is derived.

Allow at most 1/128 cycle at each endpoint and 1/64 for all accumulated drift, including omitted effective interactions, loading and material dispersion. The last budget means fractional errors below $1/(64Nn)$, about $3.05\times10^{-7}$ for the largest run. Conditional on the stationary model, correct survey, valid start, complete counting and bounded errors, the probability of being in the committed band is one for any distribution supported there. [96 deterministic records](attempts.csv) include 72 valid hits, eight misses under unflagged profile swaps or lost cycles and four each of abstention, revocation, silence and missing terminal record. These are logical controls, not measured probabilities. The code supplies endpoint phases from eigenvalues, not a microscopic latch. No external timeout certifies a permanent nonreturn.

### Separate a true cone split

For positive wave coefficients $-(pU')'=\omega^2rU$, use $ds=\sqrt{r/p}\,dx$ and weight $\sqrt{pr}$. If two modes acquire unequal optical lengths, the difference $d_n=\omega_{y,n}^2-\omega_{z,n}^2$ has form $an^2+b+o(1)$ with $a=\pi^2(L_y^{-2}-L_z^{-2})$ and b the two potential means' difference. Then $(d_{2n}-d_n)/(3n^2)$ estimates a, and $(4d_n-d_{2n})/3$ estimates b. Repeat against the normal mode to detect a common photon shift. The detector can use squared frequency ratios to the same fundamental. Opposite local shifts may integrate to zero, requiring a second path or a spatial survey. The classical bands apply only when quantum shifts are bounded within budget or separately corrected. In a quantum measurement they are competing predictions, not a predetermined subtraction.
