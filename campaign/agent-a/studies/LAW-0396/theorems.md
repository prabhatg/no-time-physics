# LAW-0396 · Theorem ledger and clock construction

## What the factor means

Use forward Heisenberg conjugation by exp(i s K), K = −log ρ up to an additive scalar. The opposite modular convention reverses s. In a relativistic vacuum with the usual spectrum, locality, covariance and wedge-algebra hypotheses, modular rapidity has magnitude 2πs. See Bisognano and Wichmann [1975](https://doi.org/10.1063/1.522605) and [1976](https://doi.org/10.1063/1.522898). For a right half-space at t = 0, B = ∫ x T₀₀ dx/(ℏv), v the limiting speed. This is a geometric generator with an independently normalized energy and coordinate. The wedge theorem concerns modular automorphisms. A continuum wedge need not have a trace-class density matrix.

A uniformly accelerated observer at radius ξ has (vt,x) = ξ(sinh η, cosh η) in the supplied 1+1 Minkowski metric. Thus dτ/ds = 2πξ/v, acceleration v²/ξ and kBT = ℏv/(2πξ). Reversing direction reverses elapsed oriented time. At fixed ξ, a calibrated gap E contributes phase 2πξEs/(ℏv) to a comoving detector clock. A point detector in the stationary idealization has excitation/de-excitation ratio exp(−2πξE/(ℏv)). Equal downward weights at half and three halves the radius give a ratio larger than the central prediction by cosh(1/2) = 1.127626 at unit central exponent. Aperture and switching matter.

A ball or interval also needs conformal dynamics. For radius R on the line its time-zero weight is (R²−x²)/(2R). At the center integrate v dt/ds = π(R²−v²t²)/R to get vt=R tanh(πs). On a circle of circumference P the null coordinate map replaces y by tan(πy/P), hence vt=(P/π) arctan[tan(πR/P)tanh(πs)] for a centered arc of length 2R < P. It is the initial derivative that the bond weight uses. Extending the wedge's constant clock rate to the whole interval would overrun the causal diamond. These continuum formulas supply a benchmark. A lattice with a bounded band lacks global Lorentz boosts.

[Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019) motivate testing state-dependent flow. LAW-0185 needed an external lag, 0188 an activation rule and 0194 a momentum standard. The 0171, 0206, 0207, 0213 and 0386 detector work makes a response and the choice of detector distinct. Here the sea is stationary. Removing switching and a phase reference leaves no ticking observer. A chain traversal at the calibrated wavefront speed takes a/v per record, so a wedge orbit at ξ = n a gives 2πn such units per modular parameter. Counting error falling as M^(−1/2) in 0389 cannot erase a deterministic finite-cut bias. For example a 1/√M fractional error drops below the L=8 held-out gap error at about 12,000 independent records for unit prefactor. No elapsed-time equality between the two systems follows without synchronizing them.

## Analytic reconstruction, exact half-line

Take a periodic nearest-neighbor spinless fermion chain with H = −J Σ B_j, B_j = c†_j c_{j+1}+h.c., a supplied spacing, v = 2Ja/ℏ at half filling. First take the infinite-line Fermi vacuum and retain sites 0,1,…. Its correlation matrix is Toeplitz with c₀=1/2 and c_d=sin(πd/2)/(πd). For a number-conserving Gaussian state the one-particle entanglement matrix is k=log[(1−C)/C], by diagonalizing the independent Bernoulli modes.

The half-line Jacobi matrix T has zero diagonal and T_{n,n+1}=n+1. The physical cut sits between sites −1 and 0. Weighting each bond by distance in units ℏv gives B=−T/2 at one-particle level. This special exact boost is prior art, see [Eisler](https://arxiv.org/abs/2410.16433). Here is a short independent derivation.

1. Generate orthogonal polynomials by F(z,λ)=exp(λ arctan z)/√(1+z²)=Σ P_n(λ)z^n. The identity (1+z²)F′=(λ−z)F gives multiplication by λ as T. The measure dμ=dλ/[2 cosh(πλ/2)] has moment generating function sec t for |t|<π/2 by the beta integral. Hence ∫F(z)F(w)dμ=1/(1−zw) near the origin. Exponential tails imply completeness by analyticity and Fourier uniqueness. The reciprocal hoppings have divergent sum, fixing the self-adjoint closure.
2. Put g=(1+tanh(πλ/2))/2. Integrating by parts using μ′/μ=−π tanh(πλ/2)/2 gives ∫g F dμ=1/2+arctan(z)/π. Its coefficients are exactly the first row of C.
3. Both matrices g(T) and C commute entrywise with T. For C, the difference is proportional to (d−1)c_{d−1}+(d+1)c_{d+1}=0. A first row fixes the next by the nonzero Jacobi recursion and so fixes all rows. Therefore C=g(T) and k=−πT=2πB by spectral calculus. The endpoint limits 0 and 1 do not represent normalizable pure modes. Translating or reflecting the cut reproduces the result.

This derivation uses the dispersion, filled sea and tensor factorization. It does not derive the boost clock from unlabelled adjacency. A product vacuum or the maximally mixed state with the same graph has no such nontrivial flow.

## Finite clock, what is exact

Let N=4m+2, α=π/N, 2≤L≤N/2. With no Fermi-point degeneracy, sum the occupied plane waves to obtain c_d=sin(πd/2)/(N sin αd) for d≠0, c₀=1/2. Translations exhaust all contiguous regions at each length. Beyond half size some modes are pure and have infinite costs, so the finite full-support test stops at half size. The circle conformal proposal in lattice units has B_{j−1,j}=−sin(αj)sin(α(L−j))/(2α sin(αL)), j=1,…,L−1. Diagonal and further hops vanish.

**Shape rigidity in the nearest-neighbor class.** Let a Hermitian tridiagonal matrix commute with C. The diagonal commutator forces imaginary hopping constant and zero by the edge. The first off-diagonal forces constant diagonal since c₂=0. With end bonds t₀=t_L=0, the second off-diagonal gives

    c₃(t_{i−1}−t_{i+2}) + c₁(t_i−t_{i+1}) = 0,  i=1,…,L−2.
    t_{i+2}=R t_{i+1}−R t_i+t_{i−1},   R=−c₁/c₃=1+2 cos(2α).

The roots 1, exp(±2iα) and the two independent end conditions leave exactly the sine product above up to scale. L=2 is immediate. For a general offset d, the two bond differences factor into a common sine times sin((d±1)α), canceling after multiplication by c_{d±1}. Thus the shape actually commutes. In the infinite-line limit at fixed L it becomes j(L−j). Commuting is weaker than being the logarithm. See [Eisler and Peschel](https://arxiv.org/abs/1703.08126) and [finite rings](https://arxiv.org/abs/1805.00078).

**Arithmetic obstruction, scoped deduction.** C and 2πB have algebraic entries. The restricted occupied and empty Fourier matrices have full row rank by consecutive Vandermonde minors. Thus 0<C<I. Each nonzero k eigenvalue is a logarithm of a positive algebraic number and is transcendental by Hermite–Lindemann. The proposed 2πB eigenvalues are algebraic. Exact equality fails on every tested nontrivial interval, independent of numerical precision. The many-body scalar shift cancels in the cost of adding one mode.

Even a free common slope fails already on lengths 2 and 3. The ratio of the positive B eigenvalues is √2 q with q=sin²(2α)/(sin α sin 3α)=1+1/R. At N=10, q=(5−√5)/2. At 18 and 34 the real cyclotomic degree of R is φ(N)/2>2, incompatible with rational q². Thus √2 q is algebraic irrational in all three cases. A ratio of two nonzero real logarithms of positive algebraic numbers cannot be algebraic irrational by Gelfond–Schneider. This excludes the proposed common scale on these rings, without excluding larger operator bases.

## Numerical and formal scope

[All 28 comparisons](chain.log) use 75 decimal digits, commutator norm below 10⁻⁴². Compare the smallest strictly positive costs (skip the odd-length zero) and ‖k−2πB‖F/‖k‖F. Only N=10,L=2 fails the 5% low-cost cut at 5.147%. For N=34, L=4,8,17 the slopes are 6.19914, 6.25638, 6.27172. Calibrating on 4 underpredicts the cost at 8 by 0.915%, with 4.775% operator error. This tolerance does not license exact equality.

[Lean](Work.lean) proves the finite positive eigenvalue-path first law on fixed support from differentiation and zero trace derivative, pairwise modular differences iff equality up to a scalar in a common basis, the two-transfer determinant criterion, wedge arithmetic, the recurrence implication, recoil, power, turning-point and continuity identities. It assumes the physical inputs. [Z3](check.log) exhibits nonzero witnesses and excludes other shapes for L=4,8,12 at R=3 over reals, and finds a three-mode dispersion rival. The analytic spectral, number-theoretic, gravitational and infinite-volume arguments are outside the Lean and Z3 claims.
