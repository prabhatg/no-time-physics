# Interference with a moving compact field

**Conditional charged-sector result.** At t=4 the probability to reach the opposite corner is .460543 at zero applied twist versus .000924 at π. Starting from a sharp electric record also gives a phase-dependent arrival. Unlike the previous fixed-angle Hamiltonian, this transfer can change both electric winding and holonomy. The effect survives removal of the electric cutoff.

This is an internal physical audit of the [parent model](../protocol.md) using the [previous flux study](../../LAW-0180/flux/README.md) for orientation. The [prospective test](protocol.md) keeps the exact temporal and spatial Gaussian face factors. It substitutes one spinless defect and a static opposite source for the Wilson matter sector, with no dynamical pair production or fermion determinant. The defect transfer is an apparatus choice. No claim follows about a Wilson pole, a vacuum filled with mobile carriers, a continuum limit or a limiting speed.

## Gauss and the induced temporal kernel

Number the four links cyclically. A forward hop from x to x+1 lowers integer E on the traversed edge by one. Thus outgoing minus incoming flux equals occupation minus the fixed unit at 0 at every vertex. The physical Hilbert space has an orthonormal basis labelled by a single signed integer j. Write
$$
 j=4q+x,\quad 0≤x<4,\qquad E_i=-q-\mathbf1_{i<x}.
$$
All solutions occur because equal-divergence configurations differ by a constant circulation. $S|j⟩=|j+1⟩$ is a genuine gauge-invariant charged step. Its fourth power W is the oriented loop shift. Directly $\sum_i|E_i|=|j|$. A cutoff $|E_i|≤M$ therefore selects $-4M≤j≤4M$.

A charged Gaussian perimeter with twist θ has four eigenvalues $m^2+2-2\cos((θ+2πa)/4)$ for a=0…3. Multiplying gives $2(\cosh(4γ)-\cos θ)$ with $γ=\operatorname{arcosh}(1+m^2/2)$. Integrate the complex field and normalize its weight to average one. The result is the Poisson kernel
$$
 F(θ)=\frac{1-r^2}{1-2r\cos θ+r^2},\qquad
 r=e^{-4γ}=.6704316498346\quad(m=.1).
$$
Its Fourier coefficients are $r^{|n|}$. One temporal factor per link gives $D_{jj}=r^{|j|}$. One spatial factor gives $F=\sum_n r^{|n|}W^n$. The coefficients are tied, with no bare electric term.

## From transfer to time evolution

Let $M_Φ=1+g(e^{iΦ/4}S+e^{-iΦ/4}S^†)$ with g=1/4. This is a dimensionless single-step hopping weight, not the continuous-time defect Hamiltonian of LAW-0180. The angular twist Φ acts on the probe alone. Use the electric half-step boundary convention
$$
 T_Φ=D^{1/2} F M_Φ D^{1/2},\qquad H_Φ=-\log T_Φ.
$$
Here F and M commute, both bounded strictly above zero. Their lower bounds are $(1-r)/(1+r)$ and $1-2g$. T is positive, injective and trace class by comparison with D. Zero is a spectral accumulation point. H is lower bounded and generally unbounded above, with a well-defined unitary group $T^{-it}$. The alternate half-step ordering with $(FM)^{1/2}$ on the outside has the same nonzero eigenvalues by polar decomposition. States and readout operators must be transformed too. No assumption of a strictly local real-time logarithm is made.

**Exact obstruction to freezing.** The diagonal of T is D because every nonidentity term in FM shifts j. Hence
$$
 [W,T]_{4,0}=1-r^4>0 .
$$
Conservation of W by all real-time evolution would imply commutation with T by functional calculus, a contradiction. The off-diagonal $T_{1,0}=\sqrt r\,g e^{iΦ/4}$ also proves the position projectors cannot all be conserved. Both facts hold on the untruncated physical space. In the [previous continuous-time test](../../LAW-0180/flux/README.md) the product of angle operators commuted with the whole Hamiltonian. Here the temporal face determinant gives the missing flux dependence. This says nothing by itself about a gapless field.

## Preparation and measurements

Pin the defect at site 0 by g=0. Start either in that sector's maximal transfer eigenvector or at j=0 with sharp E. Suddenly release the defect, evolve under the constant H and read site x. The probability at x=2 includes **every** residual string. The real part of the expectation of W is a separate reading, allowed on another preparation. No events are rejected. Failure probability for arrival is $1-P_2$. The step strength, phase, source pinning, ideal switch and observation time are supplied.

| Initial field | Φ | P₂ at t=1 | P₂ at t=4 | Re W at t=4 | Mean launch work |
|---|---:|---:|---:|---:|---:|
| Pinned ground | 0 | .008424 | .460543 | .702292 | .063999 |
| Pinned ground | π/2 | .004474 | .242780 | .695339 | .062145 |
| Pinned ground | π | .000544 | .000924 | .686039 | .060306 |
| Sharp E | 0 | .006992 | .399853 | .751521 | .061784 |
| Sharp E | π | .002041 | .065397 | .764905 | .060450 |

The [records](trial.log) give all four site probabilities, cutoff changes and times. Mean launch work is $⟨H_Φ-H_{g=0}⟩$ immediately after switching, excluding initial preparation, readout and recoil. The stated normalization fixes the relative additive constant. Changing a parameter-dependent normalization changes that quoted work. The external switch supplies the energy and H is conserved between launch and measurement. There is no closed-system demonstration with a recoiling source.

At t=4 the zero-versus-π contrast is .995993 for the pinned ground and .718874 for sharp E. These are two-setting contrasts, not estimates of extrema over all phases. Keeping g=0 gives zero arrival. Removing the spatial factor while retaining D makes the twist removable by rephasing $|j⟩$ by $e^{i j Φ/4}$. Both preparations in that control reduce to j=0. The phase difference then vanishes exactly. In the full test F permits circulation shifts by four, so two winding histories can finish with the same field record. An initially sharp register no longer guarantees distinguishable histories. The twists also change the work, making this a dynamical interferometer rather than a topological phase measurement insulated from forces.

## Testing the cutoff despite a singular logarithm

[Primary code](trial.py) compresses the **complete** T to the chosen interval. It does not multiply clipped shifts at intermediate stages. A Cholesky factor of the middle kernel and a singular value decomposition after scaling by the outer D factors avoid directly diagonalizing a matrix with tiny eigenvalues. For the pinned ground, maximum P₂ change across the recorded times and twists falls from .00433 at 2→4 to .0000364 at 4→8 and below 1e−11 by 12→16. Norm errors stay below 1e−10. The mean launch work also converges numerically. Increasing M here does not increase spatial size.

**Further challenge after scoring.** Operator-norm convergence of T alone would not control its imaginary powers near zero. The [extension](tail.md) uses the [residual calculation](residual.py). Put $J_c=4M$ and $R=\sqrt r$. The absolute row bound
$$
 |T_{jn}|≤(1+2g)r^{-1/4}r^{(3|j|+|n|)/4}
$$
follows by the triangle inequality. Thus the discarded output rows have Hilbert–Schmidt norm at most
$$
 a=(1+2g)r^{-1/4}\sqrt{\frac{2R^{3(J_c+1)}}{1-R^3}\frac{1+R}{1-R}}.
$$
The full compression error is at most 2a. For the pinned-state eigenvector a finite gap Δ between the largest and next eigenvalues bounds the initial norm error, after phase alignment, by $2(2a+δ)/(Δ-2a)$ where δ is its finite residual. This follows by projecting onto the orthogonal complement of the exact top eigenvector and using the eigenvalue perturbation bound. Sharp initial flux needs no correction.

For a finite eigenpair $(v,λ)$ extended by zero and $|t|≤4$,
$$
 \|(T^{-it}-λ^{-it})v\|≤8\|(T-λ)v\|/λ .
$$
For spectral values above λ/2 use the logarithm derivative bound. Below it use two as the maximum phase separation. For $λ>10^{-6}$ sum this estimate with absolute expansion coefficients, adding a to each finite residual. For smaller λ use twice their initial projected norm together. Twice the total norm error bounds the probability change. [Results](residual.log) give less than 1.1×10⁻⁷ at M=20 for all six active preparations through t=4. This estimate is conditional on the floating-point eigenpairs and orthonormality. M=32 is a further numerical check. No interval certification of roundoff or analytic log-energy error is claimed.

Run `bash replay.sh` with the parent environment. [Lean](Compact.lean) checks eight integer statements, [Z3](check.py) nine exclusions and two boundary examples. The transfer spectrum, functional calculus, response and error estimates are analytical or numerical.

## New controlled erasure test from B's review of LAW-0180

[Design](erasure.md) · [spin and erasure evaluator](erase.py) · [all outcomes](erase.log). The earlier mobile release experiment allowed the charge to travel both ways through the active Hamiltonian. Now prepare a two-state rail with equal amplitudes and a variable relative phase. From j=0 perform controlled moves by +2 and −2. The two states have x=2 and orthogonal electric records. Pin x=2 with g=0. Denote the freely evolved branch vectors by p and q, and the phase by δ. The probabilities of the two balanced outputs jointly with a register reading j are
$$
 P(±,j)=|p_j ± e^{iδ} q_j|^2/4.
$$
A **common unitary cannot erase a path record unconditionally**. As $p^†q=0$, both outputs have probability 1/2 when summed over j at all δ. Loop dynamics can redistribute the records so the same j occurs on both branches. Keeping a specified j then gives conditional fringe visibility $2|p_j q_j|/(|p_j|^2+|q_j|^2)$. This is a full phase-scan amplitude, which generally differs from the two-setting contrast at 0 and π.

| Scheme at t=1, M=16 | Visibility | Accepted per preparation | Rejected |
|---|---:|---:|---:|
| All records, no correction | 0 | 1 | 0 |
| Only j=2, spatial factor removed | 0 | .5 | .5 |
| Only j=2, spatial factor active | .986387 | .359496 | .640504 |
| Record-dependent phase correction | .919811 | 1 | 0 |
| Controlled rewind before the pin dynamics | 1 | 1 | 0 |

For the selected dynamic case the joint positive-port probabilities at 0 and π are .160484 and .199013. The negative-port probabilities are the corresponding complements within .359496. Every discarded register value is charged to rejection. At t=0 the same selection yields zero visibility even with the active spatial factor. These are noiseless synthetic probabilities.

The [additional correction](tail-extra.md) acts on the second branch with a diagonal phase $\arg p_j-\arg q_j$, giving visibility $\sum_j |p_j q_j|$ by aligning all contributions. It needs phase control conditional on the entire register and prior knowledge of the propagation. Its mean work in the pin Hamiltonian at t=1 is .015689. Sign reversal of work at another time means energy passes to the controller. The immediate deterministic rewind instead exchanges |−2⟩ and |2⟩ on just that branch before evolution. This is a controlled plaquette operation on the central pair, conserving the endpoint constraints. It restores identical states with zero mean energy change by reflection, but needs a switch and a coherent path label. No irreversible observer has been reset. The register is **not** traced out before either correction.

## Finite spin links on the same patch

Use spin s with $E=-s,…,s$ and the normalized lowering matrix $S^- /\sqrt{s(s+1)}$. Applied to flux E its weight is $w(E)=\sqrt{1-E(E-1)/(s(s+1))}$. It respects the same Gauss step. The central four moves for the controlled rewind each have weight one. The general raising and lowering operators are not unitary. Keep D as before and evaluate the Fourier series of the combined middle weight by replacing each positive power of the elementary shift by the corresponding power of its weighted counterpart, and negative powers by adjoint powers. This specifies an ordering for a finite-spin **rival**. It is not an exact Gaussian determinant with matrix-valued links.

The new transfer is the entrywise product of the old compression with a correlation matrix. Between j and k multiply the weights on all intervening steps. This is positive semidefinite since the entries are covariances of a unit-variance chain in which each next variable is its predecessor times w plus independent unit noise times $\sqrt{1-w^2}$. The diagonal is one. The Schur product theorem thus preserves a strict positive lower bound at each finite size. Each fixed entry tends to the constant-shift value as s increases. The same exponential outer envelope controls the tails. The finite-spin and hard-cutoff Hamiltonians need not agree at a given size.

| s | Sharp-E arrival at t=4 and zero twist, constant shift | Spin weight |
|---:|---:|---:|
| 1 | .326334 | .326334 |
| 2 | .390129 | .368618 |
| 4 | .399765 | .391545 |
| 8 | .399853 | .397789 |
| 16 | .399853 | .399326 |
| 32 | .399853 | .399718 |

The [first script](first-spin.log) demanded a difference at s=1 and stopped. Both permitted weights there equal one. The frozen small-spin contrast criterion passes at s=2. Erasure outcomes also shift, with .986893 conditional visibility on .362161 acceptance at s=16. This grows the register alone. The square, static compensator and externally controlled spinless probe remain fixed. The test does not locate a bulk phase transition.
