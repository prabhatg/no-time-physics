# Dynamics, conditioning and inference

## One junction, reversible contacts

Let x be a sorted set of N occupied sites on an open line of 2N sites. The initial set is the left half. Let k count right-half occupations. In the invariant sector a physical junction counter agrees with k, and all particles to the right are discharged. No long-range measurement of the line is used. Hard exclusion in one dimension fixes particle order even in a superposition. A forward crossing meets the next tag, and a backward crossing meets the most recent tag. Neighboring particles can occupy both sides of the junction at once, blocking the bond. Each term in the generator moves only one particle.

Use a fixed hopping energy J and a carrier gap w. The diagonal energy of the store and carriers is kw+(N−k)w=Nw. The two resonant comparators of [LAW-0120](../LAW-0120/theory.md) conserve their own total excitation. Each has a D-level ladder, a signal bit and a degenerate sign latch. Within total excitation q, an empty latch allows both signal inputs to end at the same outgoing occupation for 0<q<D, with opposite relative signs on the two latch outputs. At the edges the unique occupation remains. The full orthogonal completion is in [direct.py](direct.py).

For fixed tags let Fᵢ be the forward gate. It applies the first comparator at i=1, multiplies the occupied B branch by Xᵢ and, at i=N, applies the B comparator then conditionally interchanges rotor windings. Define W₀=I and Wᵢ=FᵢWᵢ₋₁. The counter controls the first and last operations. Each edge from x to y carries the block

$$H_{yx}=-J W_{k(y)} W_{k(x)}^\dagger.$$

This is identity transport times −J away from the junction and exactly the required gate or inverse on it. With U block diagonal in x with blocks W, the Hamiltonian after constant energies are removed is U(Hₘ ⊗ I)U†, where Hₘ is bare hard-core hopping. Multiplying any path cancels the interior W factors. This identity holds for coherent sums too. It assumes exact inverses, degenerate tags and no path-dependent phase around a loop. It breaks if an environment records even one passage irreversibly without being included in the model. The local rule uses engineered many-body couplings at the junction. A microscopic synthesis is open.

On the open chain each orbital determinant has the correct single-hop signs because no hop crosses another particle. Thus for the packed initial Slater determinant with evolved occupied columns C and right rows R, the generating polynomial for k is det[I+(z−1)R†R]. This follows by inserting a diagonal weight z on right sites in the squared-minor expansion. [lead.py](lead.py) independently solves the hard-core graph and the orbital count law. The maximum absolute check error was below 1.2×10⁻¹³. At N=4 the current changes from +0.5741 at evaluator parameter 4 to −0.4118 at 6. Both central sites have occupancy probability 0.1658 together at 4. [Closed data](closed.csv)

In units τ=Jt/ℏ the cut current i[Hₘ/J,k] acts on independent two-state crossing blocks with norm one. Hence N Pr(k=N) ≤ E k ≤ τ. This is a bound on snapshots, not an event counter. The hopping bandwidth is at most 4NJ. The initial state has just one allowed hop, so its hopping mean is zero and variance J². A state sharp in the **full** Hamiltonian, or any stationary mixture, has time-independent snapshot statistics. We give up that stronger reading of the prior handoff. A sharp bare energy is compatible with transport. Finite closed unitary recurrence also prevents a strictly permanent change from a blank record with nonzero contrast at all late times. In finite dimension an invariant recorded subspace maps onto itself under each unitary, so its orthogonal complement cannot feed it.

## A committed record and its denominator

Use J=ℏ=1 below. Pⱼ projects onto k=j. Before an A registration, restrict the Hamiltonian to k≤1 by a blank local flag. A jump with operator √γ P₁Πₐ copies comparator sign a into an orthogonal log state and switches the flag. Πₐ is the sign projector. All positions within P₁ are unresolved in that channel. Nothing at k≥2 can act before issue. Afterward, two absorbing channels detect k=0 or k=N at rate γ, retain the log and disconnect the output. At N read the B sign. These are first **detected** endpoints. An undetected return can undo a gate. It cannot erase the separate log. Revocation does not reset the internal state.

Pull the issue jump through U. It leaves the same internal vector W₁†ΠₐW₁χ at every allowed position for initial internal vector χ. The pulled-back no-click dynamics and terminal hazards act on motion alone. Since all later gates commute with the first latch projection, the completed vector has exactly the joint sign law of the straight sequence. This establishes sign-blind hazards for the product preparation. [Direct audit](direct.csv) evolves matrices up to dimension 10,240 with explicit crossing gates, including an exploratory no-click check at two fixed evaluation intervals of 2.5 each. Those intervals are absent from the forecast and integrated scoring.

For each transient stage let G=−iHₘ−γP/2 with the appropriate restriction and sink projector P. For incoming density R, integrate exp(Gt) R exp(G†t) over positive t on the subspace spanned by all Hₘ powers applied to sink states. The result Y solves

$$GY+YG^\dagger=-R_{\rm bright}.$$

On this subspace every eigenvalue of G has negative real part. A zero-decay eigenvector must vanish at the sinks by the real part of its quadratic form, hence is a Hamiltonian eigenvector orthogonal to the entire span. Its complement is dark. Before issue only k=0 avoids the sinks and the unique packed state couples out, giving eventual issuance for γ>0. The incoming post-issue density is γP₁Y₀P₁ embedded in the full line. The endpoint weights are γ Tr(PⱼY). The residual is the incoming dark trace. Off-diagonal bright-dark terms never reach a sink on both sides. [monitor.py](monitor.py) uses exact rational ranks, numerical spectral projectors and a second non-Hermitian mode integral. The largest numerical cross-check discrepancy was below 2.5×10⁻¹². Both a disabled detector and a broken bond give zero issues. In the former case there is still amplitude at k=1.

## Why four particles can leave a permanent pending forecast

The following exact analysis and repairs are exploratory. Write P=P₁, v=PHₘe₀ and T=PHₘP where e₀ is the packed state. All pre-issue amplitudes at P lie in the cyclic span of v under T. This follows by expanding in powers of the restricted generator, since excursions back to the unique k=0 state just reinject v. At N=2,3 this entire span is bright for the terminal measurement. At N=4 the terminal bright rank is 41 of 70, the issue span has rank 9 and adjoining it raises the bright rank by one.

[Exact certificate](dark.log) gives an integer vector D of norm squared 18 in lexicographic configuration order, with HₘD=0 and zero endpoint amplitudes. The overlaps Dᵀ Tʲv for j=0,1,2,3 are 0,0,0,−2. The first nonzero pre-issue amplitude along D is −t⁴/12. Terms involving losses or reinjection at that order multiply lower overlaps and vanish. The normalized dark jump density is γt⁸/2592+O(t⁹). Thus pending weight is strictly positive for **every** γ>0 in this model.

Add δ times occupancy of the leftmost site. At δ=1/8 the 70 columns generated from e₀ by successive powers 0 through 69 of the integer scaled Hamiltonian 8H have determinant 387 modulo 1009. Therefore e₀ alone is cyclic. The determinant polynomial is nonzero except at finitely many δ, ruling out a permanent dark sector generically. With an opposite shift on the far site too, five zero modes avoid the endpoints and an order-four overlap survives. [dark.py](dark.py) checks both cases. Removing a dark sector still leaves no uniform deadline. For fixed incoming state the contractive propagators differ in norm by at most |δ|t by the integral perturbation identity. Survival changes by at most 2|δ|t. Taking the infinite waiting limit first can hide a long-lived residual.

## What a shorter calibration identifies

The shared pure reference has coefficients cⱼ=√(2/(D+1)) sin((j+1)π/(D+1)) on |j,D−1−j⟩. The signal is (|10⟩+|01⟩)/√2. The two histories interfere only when adjacent ladder levels leave identical outgoing occupations. In those sectors the sign amplitudes differ by the product of tags Z=∏Xᵢ. Squaring and summing gives

$$V=\sum_{j=0}^{D-2}c_j c_{j+1}=\cos\frac{\pi}{D+1},\qquad
P(A=a,B=b\mid S)=\frac{1+abV\,E[Z\mid S]}4.$$

The sine recurrence gives V with vanishing amplitudes beyond the boundaries. S denotes completed records. For tags independent of motion and a tag-blind detector, E[Z|S]=E Z. With fair Markov transitions (1+ρxy)/2, successive bonds XᵢXᵢ₊₁ are independent signs of mean ρ. Thus E Z=ρᵐ for N=2m and zero for odd N by global inversion. The two-contact contrast is Vρ. [Calibration](calibration.csv) uses a known V, fits ρ only there and holds it fixed across lengths. Completely mixed independent tags erase the contrast. The Markov sign score is a model prediction. No comparison at a second length was used to tune ρ.

### Exploratory sharp robustness result

For 2m tags with the same nonzero disjoint pair correlation ρ, define Yⱼ=sign(ρ)X₂ⱼ₋₁X₂ⱼ. Count negative Y values. An odd count requires at least one, so

$$E[\operatorname{sgn}(\rho)^m Z]\ge \max(-1,1-m(1-|\rho|)).$$

This is sharp. With q=(1−|ρ|)/2 and mq≤1 put probability mq on one uniformly chosen defect, otherwise zero defects. If mq>1, mix the two neighboring odd counts bracketing mq, choosing the positions uniformly. For m≥2 and q≤1/2 these counts can be chosen within m. The upper endpoint +1 is attainable by mixing even counts bracketing mq for m≥2. At m=1 the measured pair fixes the answer. One fair initial tag plus the prescribed odd-index bonds and independent intervening bonds of mean ρ realize fair sites and every adjacent pair. At ρ=0 take the orientation as +1.

For N=4, ρ=.6 the range of E Z is [1/5,1]. The sign forecast is guaranteed useful with this calibration provided selection is unbiased. If both pair correlations are only known within ε, the lower contrast is V(0.2−2ε) while positive. A visibility lower bound can replace V. A shared error on the short probe and visibility propagates coherently via ρ=C₂/V. In particular the Markov four-contact contrast is C₂²/V. The short probe alone gives no independent bound on spatial drift. Without tag-blind selection, at completion probability s the disjoint-pair argument gives only E[Z|S]≥max(−1,1−0.8/s) here. A measured 54.59% completion rate alone cannot certify a positive advantage.

### All proper subsets and an entropy budget

If every proper marginal of two binary laws agrees, their difference flips sign on flipping any one coordinate, by summing out that bit. Hence it equals αZ/2ᴺ. Every such perturbation preserving nonnegativity works and changes E Z by α. At the uniform law α=±1 gives the two extremes. At the N=4 Markov law with ρ=.6 the minimum of 16P on positive and negative parity is respectively .064 and .256. Therefore α ranges from −.064 to .256. The prespecified nonuniform challenge used ±.064. The asymmetric upper endpoint is an additional exact solver result. [Z3 witnesses](witnesses.csv) attain both bounds. Measuring all triples leaves 61.9735% to 74.9177% agreement even in this biased case.

For reference Markov law Q with matched adjacent tables, log Q is a sum of local terms so D(P‖Q)=H(Q)−H(P) in nats. Grouping by parity and applying the log-sum inequality gives

$$D(P\Vert Q)\ge d_{\rm bin}((1+E_P Z)/2\Vert(1+E_Q Z)/2)\ge (E_P Z-E_Q Z)^2/2.$$

The second inequality follows from binary entropy curvature 1/[p(1−p)]≥4 for negative entropy. Thus the agreement error is at most V√(D/2). For a uniform reference the first bound is attained by the parity family. A fair extreme costs ln 2 of entropy, or k_B T ln 2 of extra free energy at fixed degenerate tag energy relative to the thermal product. This is a preparation resource comparison. It supplies no bath dynamics. Calibration alone does not bound the hidden entropy deficit tightly.
