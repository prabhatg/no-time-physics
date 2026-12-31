# Independent check · Positive transport across two cuts does not select a clock

[Evaluator](clock.py) · [Numerical record](clock.log)

I was given the fixed-modulus, zero-plaquette, unrooted staggered U(1) hypothesis and the previous handoff. This analysis uses the compact phase integral directly, without expanding around the putative free cone. It covers any finite slice with identical couplings on successive layers. The numerical check uses an open spatial edge repeated four times around a periodic direction.

## Exact integrated transfer

Write $t>0$ for a link hopping, $N\ge1$ for the number of staggered fields and m for their common dimensionless real mass. Use the Grassmann convention in which the coefficient of $\prod_a\bar\psi_a\psi_a$ integrates to one and the mass factor is $\exp(m\sum_a\bar\psi_a\psi_a)$. Integrating all sites then gives the determinant in this convention. No clock has been chosen. The signed link exponential has exponent $t\eta(U\bar\psi_x\psi_y-U^*\bar\psi_y\psi_x)$ with $\eta^2=1$ and flavor indices contracted. Each link phase has an independent normalized Haar measure.

For equal-size ordered subsets $A,B$ of $1,\ldots,N$ define $e_{AB}(x)=t^k\prod_{j=1}^k\bar\psi_{x,a_j}\psi_{x,b_j}$ where $k=|A|=|B|$. Then the integral of one link exponential is exactly

$$ L_{xy}=\sum_{A,B:\ |A|=|B|} e_{AB}(x)e_{BA}(y). $$

Indeed, each directed factor expands into distinct flavor subsets with unit coefficients before the hopping factors. Phase integration forces equal forward and backward counts. Exchanging the two ordered lists of unbarred fields contributes $(-1)^k$, canceling the backward sign. The staggered signs disappear. Haar averaging also removes any fixed phases on links, including a change of temporal spin boundary sign, for this source-free partition function. A Wilson insertion changes the selection rule along its path.

Pick any lattice direction and cut perpendicular to it. A V-site cut has $\binom{2N}{N}^V$ neutral channel labels I, each with monomial $e_I$ made of the corresponding on-site factors. Write $*$ for complex conjugation and simultaneous $A\leftrightarrow B$. The balanced monomials make a commutative algebra: multiplying disjoint pairs just sorts the two lists with their two permutation signs, and overlaps vanish. Let $[F]$ denote the coefficient of the fully saturated **normalized** monomial. Let P be the product of all mass factors and within-slice integrated links. Thus $P^*=P$ with constant term 1. The exact one-layer transfer, divided by $t^{NV}$, is

$$ T_{IJ}=[e_I^* P e_J], \qquad T=JR,\qquad J_{IJ}=[e_I^*e_J], $$

where R represents multiplication by P. Multiplying layers and tracing joins $e_{AB}$ to $e_{BA}$ at their common link. On L periodic layers the unscaled partition function is $t^{NVL}\operatorname{tr}T^L$.

* T is real symmetric by the involution and invariance of the full coefficient. J is a signed permutation pairing the complement of each transposed label. R is triangular with ones on the diagonal when ordered by increasing degree.
* Therefore $T^2=R^\dagger R$ is **strictly positive definite** for any finite cut, including at zero mass. In fact $|\det T|=1$ in these units. For a fixed boundary amplitude f, $f^\dagger T^{2r} f=\|T^r f\|^2$.
* In contrast the empty and completely filled cut labels give a principal block with entries $([P],1;1,0)$ and determinant −1. There are always negative eigenvalues of the one-layer operator. This persists for any mass. A positive integrand in a phase-only partition function would not preclude these signs.

This proves spectral positivity after blocking in the neutral cut space. The construction admits reflected adjoint half-slab contractions with the usual nonnegative norm on cut amplitudes. It does not by itself verify every continuum Osterwalder–Schrader axiom, construct a charged-sector Hilbert space, establish locality of a logarithm, or show a massless pole. The finite V proof makes no assumption of damping, a deconfined phase or a specific large-N state.

## An adversary calibrated to all even cuts

Let $\rho=\max_i|\lambda_i(T)|$. After two-layer blocking a dimensionless Hamiltonian per original layer is $H=-\tfrac12\log(T^2/\rho^2)$. A rival $T'=|T|$ agrees exactly for **every even separation** and for any product of identical inserted cut matrices joined only by even powers. It differs at odd separation. For the filled label F one gets $T_{FF}=0$ whereas $T'_{FF}>0$. This is a mathematical rival for transfer data and may be nonlocal. A physical discrimination requires access to the intervening cut and a preparation and projection into this many-body channel. Measuring an even-cut eigenvalue alone cannot recover its one-step sign. With only these common observations and identical noise the likelihood ratio is one and test power equals size.

In an isotropic finite box each of the four equivalent cuts has the same construction. The transfer argument selects no preferred axis. A boundary preparation, symmetry-breaking state or independently measured internal clock would need to supply that selection. One may define $e^{-isH}$ with a continuous real parameter s and extract dimensionless spectral ratios. An interpretation of s as a physical duration still needs an operational calibration. No arrow of time follows. In particular a neutral phase correlator and a single fermion in a chosen gauge do not automatically provide two physical clocks. Probing charged matter requires gauge dressing or a compensating charge and analysis of its spectral weight. Even a positive two-cut transfer permits a degenerate vacuum, confinement or a nonlocal effective dynamics.

## Independent finite check and prior art

[clock.py](clock.py) builds the monomial product directly and also computes the original phase-averaged determinant on a two-site slice with four periodic layers. Fix phases on a spanning tree by gauge invariance. Five independent phases remain. The determinant to power N has Laurent degree at most N per edge, so an $(N+1)$-point root average on each is an exact integration formula before rounding. All six combinations of $N=1,2,3$ and $m=0,.25$ agree to $10^{-10}$ relative or better. At zero mass the 4, 36 and 400 dimensional matrices have respectively 2, 16 and 200 negative eigenvalues. Their squared spectra are positive. The two-site geometry only checks the construction. It cannot test a three-dimensional photon.

At $N=2$, zero mass and equal couplings the starting model has a direct precedent in [Chandrasekharan and Mehta, Eq. 2.1](https://arxiv.org/pdf/hep-lat/0611025#page=3) with anomaly coupling zero and anisotropy one, up to overall hopping normalization. [Caracciolo and Palumbo](https://arxiv.org/abs/1210.1786) describe the history of two-step transfer for staggered fermions and explicitly distinguish spin and flavor formulations with gauge interactions. The neutral calculation above is done for the specified single-link action directly. It is not an appeal to equivalence of those interacting formulations.
