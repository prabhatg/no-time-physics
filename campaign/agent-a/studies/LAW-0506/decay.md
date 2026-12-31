# Why the light branch fails after the phases fluctuate

[Model](model.md) · [Finite checks](gap.py) · [Output](gap.log) · [Arithmetic lemmas](Work.lean)

The free dispersion lets the singlet mass approach zero. The same hopping that removes extra zeros also gives a **positive covariant gradient energy**. A plaquette with nonzero flux forces a cost for any covariantly smooth charged spinor near it. A long route that escapes this cost is rare even under the full correlated determinant measure. This gives a quantitative obstruction to identifying the bare singlet with the electron. It does not use a weak-coupling expansion.

## Statement

Use a four-dimensional even periodic lattice of side at least four, with unit steps, Hermitian Euclidean gamma matrices and compact U(1) phases. Boundary twists can be absorbed into the phases. Write

$$
 D=(4+m)I-\sum_i (P_i^- U_i S_i+P_i^+ S_i^\dagger U_i^\dagger),
 \qquad P_i^\pm=(1\pm\gamma_i)/2
$$

for the singlet, where $S_i$ shifts a spinor to its forward argument. Take any $m\ge0$. Draw the links with product Haar measure reweighted by the full four-label determinant of either protocol. For shortest graph distance $r$ from $y$ to $x$,

$$
 \boxed{\mathbb E\Vert(D^{-1})_{xy}\Vert_{\rm op}
       \le 20000\,\exp(-10^{-12}r).}
$$

The expectation is over links after fermion integration. The constants are deliberately loose, independent of volume and uniform all the way to zero bare mass. This bounds a first moment of a matrix element. It leaves room for localized low eigenvalues. Neither confinement nor a gap in the photon sector follows.

## 1. A bound on one phase, even with all the other phases known

Each axial conditional shift is unitary. The real part of the singlet operator is nonnegative. The heavy blocks are strictly accretive by the estimates in [model.md](model.md). Gamma-five Hermiticity pairs the nonreal eigenvalues, so the weight is nonnegative. At zero bare mass the determinant is still nonzero almost everywhere. A generic flat twist removes the free zero, and the zero set of a nonzero trigonometric polynomial has measure zero.

Holding the other links fixed, a link enters as $A+zB+\bar z C$ with ranks of B and C at most twice the rank of its label matrix. By determinant multilinearity its Fourier degree in this phase is at most $d=8$ for the commuting rule and $4$ for the directional rule. The count is the larger of the two ranks since powers subtract. Every Fourier coefficient of a nonnegative density is bounded in magnitude by its average. The conditional density relative to normalized Haar is therefore at most $H=2d+1\le17$ almost surely. This argument requires no independence. For a collection of constrained faces each with a private edge, condition on all but one such edge, bound the probability of its constraint, then repeat on the remaining event.

## 2. Geometry of a low-cost path

Take $\delta=10^{-4}$. Call a site weak when **both** positively anchored plaquettes in planes 12 and 34 have principal angles of magnitude below $\delta$. Call the rest strong. Sites of a fixed bipartite parity use disjoint edge sets for these planes, since sharing an edge requires adjacent origins in the same plane. Among any specified $k$ weak sites, one parity supplies at least $k/2$ origins and thus at least $k$ disjoint constrained faces. The joint probability is at most $p^k$, with $p=17/30000$ by the conditional arc bound $H\delta/\pi$.

Assign cost one to an edge joining strong sites and zero otherwise. Let $\ell_y(x)$ be minimum cost. A minimizer may be taken simple since costs are nonnegative. For any simple path of $n$ edges and $b$ weak vertices among **all** $n+1$ vertices its cost is at least $n-2b$. If this is below $n/4$, there must be more than $3n/8$ weak vertices. Counting subsets and nonbacktracking paths from y, the probability of any such simple path of length n is at most

$$
 8\,7^{n-1}2^{n+1}p^{3n/8}=\frac{16}{7}(7q/8)^n,\qquad
 q=16p^{3/8}=0.969656\ldots < .98 .
$$

Summing from $n=r\ge1$ gives $\Pr(\ell_y(x)< r/4)\le50(.98)^r$ since $(16/7)/(1-7(.98)/8)<50$. The r=0 case is immediate.

## 3. Flux forces decay in the cost distance

With each undirected edge counted once, put

$$
 Q(f)=\operatorname{Re}\langle f,Df\rangle
 =m\Vert f\Vert^2+\tfrac12\sum_{uv}\Vert f_u-U_{uv}f_v\Vert^2 .
$$

Telescope the four transported edge differences around any face at x. For chord $X=|1-U_\square|$ this gives $X^2|f_x|^2\le4\sum_{\square}|\nabla_U f|^2$. Select one of the two offending faces at every strong site. Its chord is at least $\delta/2$ and each edge enters at most twice. Summing gives

$$
 Q(f)\ge(\delta^2/64)\sum_{\rm strong}|f_x|^2 .
$$

Set $t=\delta^2/2000$, $\lambda=\log(1+t)$ and conjugate to $D'=e^{\lambda\ell_y}D e^{-\lambda\ell_y}$. Adjacent cost distances differ by at most their edge cost. The change thus has rows and columns only on strong sites, each with sum of block norms at most $8t$. The Schur norm bound gives $\operatorname{Re}\langle f,D'f\rangle\ge Q(f)/2$. This is an exponential weight estimate with a link-dependent distance. For positive m alone one could stop here with a prefactor $2/m$.

## 4. Remove the inverse mass from the prefactor

Let $X_x$ be the largest chord of all six positively anchored faces at x. The same single-face inequality gives $X_x^2 |f_x|^2\le8Q(f)$. For $f=D'^{-1}\delta_y u$ with unit spinor u, the right side is at most $16|f_y|$. First set $x=y$ and then use that bound at x. Undoing the conjugation yields

$$
 \Vert (D^{-1})_{xy}\Vert\le \frac{16}{X_x X_y}e^{-\lambda\ell_y(x)}.
$$

Each of the six faces $i<j$ has a private edge in direction j based at $x+e_i$. Since chord is at least $2|\theta|/\pi$, the conditional estimate gives $\Pr(X_x\le s)\le\min(1,(Hs/2)^6)$. Tail integration split at $(H/2)^4$ in the variable $X_x^{-4}$ gives $\mathbb E X_x^{-4}\le3(H/2)^4$. By Cauchy–Schwarz the prefactor has root mean square at most $16\sqrt3(17/2)^2$, even when the endpoints coincide. Apply this on the typical paths and use Cauchy–Schwarz once more on the exceptional event. The resulting bound is

$$
 16\sqrt3(17/2)^2 \left[e^{-\lambda r/4}+\sqrt{50}(.98)^{r/2}\right].
$$

Now $\lambda/4\ge t/[4(1+t)]\ge10^{-12}$, proving the claim. No thermodynamic limit or small-mass limit was interchanged. Any limit of these correlators inherits the inequality.

## 5. Meaning of the number

A bounded dressing or a Wilson connector of modulus one cannot evade this estimate. It also applies to projections with subexponential sums of absolute weights in separation. For fixed positive m, Wick contractions of fixed local polynomials with a net imbalance of singlet lines between separated supports must send at least one singlet propagator across. Bound the others by $1/m$ or the heavy inverse bound. This extension loses uniformity at zero m. Gauge invariance still requires a compensating charge, dressing or boundary prescription. A closed periodic box cannot hold a lone uncompensated charge.

Suppose an observable of this class admits a positive spectral representation along the chosen cut with nonzero weight arbitrarily near an electron threshold, and one layer corresponds to $1/\Lambda$ in natural units. Any positive weight below $10^{-12}\Lambda$ would eventually violate the bound, including a continuum edge with no isolated pole. For a two-layer transfer use separation 2n and duration $2n/\Lambda$. At the assigned $\Lambda=1.22089\times10^{19}$ GeV, the floor is $1.22089\times10^7$ GeV, **$2.389\times10^{10}$ times the electron mass**. Conversely the electron requires $\Lambda\le5.11\times10^8$ GeV under these premises. The cutoff and interpretation are inputs. This is a compatibility test, with no measurement of an absolute lattice pitch.

The same argument applies to any positive ensemble with uniformly bounded single-link conditional density H. Choosing $\delta=1/(1000H)$ gives rate at least $10^{-10}/H^2$ and a prefactor depending on H. For a finite Fourier degree bound with $H=2d+1$, even evading this weaker estimate at the chosen benchmark requires $d\ge772855$. This is a necessary condition on degree, not a required particle count. A highly concentrated gauge action changes H. A sign-changing measure defeats the probability step. Negative critical bare mass defeats the energy step. An exponentially rescaled open string, division by a decaying reference, neutral bound state, or different charged excitation need separate analysis.

## Relation and audit

The ingredients include the [Combes–Thomas method](https://doi.org/10.1007/BF01646473) and local magnetic frustration. The claimed contribution here is the particular conditional-density, path and endpoint estimate for this charged inverse. No priority is asserted. The two independent mathematical checks in this round concerned the positive-mass route and the weak-site counting. The six-face endpoint refinement and general H extrapolation are lead calculations for further review. The [stress checks](gap.log) test Fourier support on a small torus and edge counting, coercivity and conjugation on a larger one with amplified parameters. They do not estimate a physical mass numerically. Lean checks component inequalities. The operator, probability and spectral arguments above require human review.
