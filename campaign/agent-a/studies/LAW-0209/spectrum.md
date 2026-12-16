# How fast must a fully induced charged spectrum grow?

[First follow-up](tower-plan.md) · [Finite-rate extension](rate-plan.md) · [Density test](density-plan.md) · [Lean](Shell.lean) · [Z3](shell.py) · [Intervals](towers.log) · [Response](density.log)

**Main analytical result.** In the static point-source model under the assumptions below, finite integrated shear forces collapse at full induction if the number of charged groups below squared threshold A grows only as O(A^¼). Requiring a finite first moment of shear raises the exponent to 7/4. These are sharp power thresholds for the permitted row filters. The converse is existence within a mathematical class. Fast growth alone does not ensure stability.

## Assumptions and scope

Use the [LAW-0208 action and table](../LAW-0208/budget.md). For arbitrarily many added unit groups, one Dirac and two complex scalar fields with equal mass and threshold a=4m_group², let β=√(1−a/t) above threshold. A common factor 0≤φ≤1 **within each group** multiplies both densities J=2β and T=β³/6. Each group can have a different filter. A finite collection of older massive rows has compact support. All charged thresholds have a positive lower bound, and counts are locally finite. Fix

    Q=k²,   z(Q)=∑∫φJ/(t+Q) dt,   0<Z=z(0)<∞,
    D(Q)=Z/[Q z(Q)],   H=p²/m−4πα FourierInverse[D].

No bare kinetic term, source smearing or four-body subtraction. This is instantaneous, nonrelativistic exchange tested over all momenta. Assume B_r=∑∫t^r φT dt finite for r=0 or 1. The first constraint is the gravity budget. The second uses a separate event-intensity conjecture. The measured electron mass m and soft α are inputs. The integer power results are [proved](shell-lean.log) in cleared units. The following functional argument extends beyond Lean.

## Necessity, including the logarithmic boundary

In the shell A≤t<2A, A=2^n, let b_n=∑∫φJ dt/√A, H_n=∑∫t^r φT dt. Let N(2A) bound the number of thresholds up to 2A. Split each row at t−a=δ A^(1/2−r), δ>0.

* Below this split integrate 2√(t−a)/A. Its contribution to b_n is at most (4/3)δ^(3/2) A^(−1/4−3r/2) **per group**.
* Above it J/T=12t/(t−a)≤24 A^(1/2+r)/δ. The total is at most 24 H_n/δ.

Set p₀=1/4+3r/2. If N(2A)≤C A^p₀, sending n to infinity and then δ to zero gives b_n→0. The quantity F_n=√A z(A) is bounded above by a convolution of b_j with 2^(−|j−n|/2), up to an exponentially decreasing term from fixed low shells. Hence F_n→0. For a Gaussian of inverse size K=√A the density transform is uniformly positive on [K,2K]. Since z decreases, attraction on this band is bounded below in magnitude by a positive constant times K²/F_n. It beats the O(K²) kinetic term. A subsequence with F_n→0 suffices.

**Sharper analytical attack by the stress reviewer.** Even N(2A)≤C A^p₀ (1+n)^p with 0≤p≤3/2 forces collapse. Optimize δ to obtain b_n≤C′(1+n)^(2p/5) H_n^(3/5). Thus ∑b_n^(5/3)/(1+n)^(2p/3) is finite. This remains true replacing b by F. Divide the convolution by (1+n)^(2p/5) and use the summable kernel 2^(−|j−n|/2)(1+|j−n|)^(2p/5) on ℓ^(5/3). As ∑(1+n)^(−2p/3) diverges, liminf F_n=0.

**A second obstruction.** For general nonnegative squared charges r_i multiplying J, with the same shear per group and ∑r_i finite, the conclusion survives **any** multiplicity. The thin estimate uses ∑r_i instead of N. For the thick estimate multiply by sup r_i. The same upper bound on J covers neutral or less charged partners with r_i the maximum squared charge in the group. Thus even a tower of arbitrarily small charges with a finite positive unfiltered one-loop magnetic coefficient cannot rescue this point-source model. Cancellations with new types of fields, changed vertices or independent terms are outside the argument. This rules out imposing the old positive finite coefficient 75 together with this type of UV rescue.

## Sharpness and price of an escape

Take a_n=4^n with multiplicity proportional to a_n^p₀ (1+n)^p rounded up. Keep t from a_n to a_n+a_n^(1/2−r)(1+n)^(−d). At p>3/2 choose (p+1)2/5 < d < 2p/3. The stress moment per band scales as (1+n)^(p−5d/2), summable. The current integral divided by √a_n grows as (1+n)^(p−3d/2). The soft charge converges by another factor 1/√a_n. Any large Q lies within a factor four of such a band. Thus √Q z(Q)→∞.

For clarity about positivity, Qz(Q) is an integral of Q/(Q+t) against a positive measure. Its reciprocal is Stieltjes. One can approximate by finite sums whose zeros and poles interlace and whose propagator residues are positive, then take the weak limit with weight 1/(1+t). A limit at infinity can leave a nonnegative constant. Here √Q D(Q)→0 forces that constant to vanish. The residue at zero is one. With spectral mass measure dμ including the photon,

    |V(u)|=α/u ∫exp(−u√s)dμ(s) ≤ α D(1/u²)/u³

since exp(−x)≤1/(1+x²) for x≥0. Consequently u²|V(u)|→0 at zero separation. Hardy's inequality and boundedness away from the origin give a lower bound on the Hamiltonian. This argument establishes existence at the logarithmic boundary. It does not assign the tower to a local field theory.

If every row instead has a **single universal filter** and N(A)≤C N(A/2) for large A with bounded charges, the many thresholds below t/2 give total shear ≥constant × N(t/2). The total current is ≤constant × N(t). Finite shear then implies finite zeroth current moment and an unavoidable contact. The narrow windows below explicitly give up this universal-filter assumption.

## Two calibrated infinite examples

For n≥0 take a=4^n and add the following fields to the five-group, log-adjusted visible **base** of LAW-0208, keeping the Maxwell cut at 1. The window starts at a. Each added free group retains the flat and Newton cancellations before summing by group. There is no finite unfiltered magnetic coefficient for the full sequence. The old B=8 log 2/3 and Z=4π×137.036 are supplied. Refit the base threshold and multiplier to the residual two budgets. No old charge, production or lifetime data are refit independently.

| Quantity | Tail 0 | Tail 1 |
|---|---:|---:|
| Number at a | a^.5 | a² |
| Width | .1 a^.36 | .1 a^−.64 |
| Shear per band, asymptotic | a^−.10 | a^−1.10 |
| Integrated current per band | order a^.54 | order a^.54 |
| Total added shear | .001595740 | .000248368 |
| Added soft coefficient | .08491884 | .08572579 |
| Five-group base mass in GeV | 54.09639 | 54.15708 |
| Relative 1% crossing in M_P | .04700346 | .04699818 |
| Paired crossing in M_P | .11342608 | .11342376 |
| Static binding increase, upper fraction | .000022662 | .000022662 |
| First stress moment | divergent | 1.5736 ± .00005 including base |
| Conditional causal momentum in M_P | undefined | .134644 ± .000001 |

**Certified intervals under the stated reduction.** [Calculation](towers.py) uses 1024-bit Arb. With fractional width h and multiplicity N, shear is N a h^(5/2)/15 times a weighted mean of (1+h y)^(−3/2) for 0≤y≤1. The first moment replaces a by a² and the exponent by −1/2. The soft coefficient is 4N h^(3/2)/3 with exponent −3/2. Bound terms n≥40 by geometric sums and the endpoint factors at n=40. The first 40 terms are integrated with β primitives, with first moment bracketed by endpoints. In the wave integral ∫φT/(t+Q) the remainder is between zero and B/4^40. Matched mass brackets have opposite charge residuals after enforcing stress. At each fixed mass the stress cost decreases with multiplier. At fixed multiplier it decreases as the new mass increases, by writing x=t−a. This brackets the intervening multiplier. See [original definitions](../LAW-0208/budget.md) for the two crossings. The paired test increases pointwise. The [relative test proof](charges/README.md) applies up to k=.05 M_P since every massive cut ends beyond 16Q there and the shear is nondecreasing through 16Q.

**Whole ground state.** Let S=2/π ∫₀^∞ [D(k²)−1/k²] dk and L=∑∫φJ/t² dt/Z. Then S=∫dμ_extra/√t. Use the [Hardy comparison](../LAW-0208/photon.md) with c=4αmS/e, e the exponential base. For K₁=1 GeV and K₂=10⁸ GeV use Y_j=Z/z_base(K_j²)−1 as an upper bound for k²D−1 up to K_j. Up to k=1 tower unit use z≥z_tail(0)/2 for the remaining interval. On 2^n≤k≤2^(n+1) the nth band gives z≥Jmin a^.54/(5.1a), Jmin=4(.1)^1.5/(3√1.1). Thus with K=√(Y₁/L)<K₁,

    πS/2 ≤ LK+Y₁/K+Y₂/K₁+2Z/[z_tail(0) K₂]+5.1Z/[Jmin(1−4^−.04)].

The first, coarser split at m and K₁ gave upper fractions above .16 and was inconclusive. The refined bound gives B_atom/B₀−1≤c/(1−c) below .000022662. This uses the entire static ground energy. The proof concerns the infinite measure first. Every finite truncation at exact induction still has a contact. The [other passive construction](rival/README.md) demonstrates why interchanging limits is dangerous.

**Failed common-origin test.** [Density calculation](density.py) uses ν=∫tφT and the inherited conjecture .0652038379215 ν^¼/M_P. The finite example misses the paired crossing by 18.7% and the relative crossing by about 186%. Multiplying just window 40 by ten adds .00025959 intensity for about 2.15×10⁻²⁸ shear and 1.08×10⁻¹¹ soft coefficient. Refitting B and Z moves the conditional causal momentum to .134650 M_P. Absolute rate, units, metric, conversion and species-dependent filters remain inputs.
