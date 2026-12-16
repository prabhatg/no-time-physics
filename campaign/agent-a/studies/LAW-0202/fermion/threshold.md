# Reference energy and finite certificates

## Threshold after matching the independent charged lines

In the projection fix the isolated one-body energies by an on-shell condition. The input is the physical free overlap pole after rest-mass renormalization. This absorbs the separate self-energies and fixes the moving dispersion as an extra hypothesis. No independent measurement of the full interacting dispersion is claimed. Use the same law in the pair intermediates, the source and the independent asymptotic channel. Infinite separation removes inter-line exchange. At P=0,1,2,3 this channel has edge 2ω(P/2), even allowing additional free lattice photons at the tested pitches. Here P is axial.

At r=ρ=1 take m₀=2 tanh(a/2) in lattice units. For a>0 define

    b=Σ(1−cos(apⱼ)),   s=Σ sin²(apⱼ),   δ=tanh²(a),   C=cosh(aω).
    C²=1+s+δ(C−b)²,    C>b.

The last condition selects the physical pole of the continued subtracted overlap propagator. Solving gives C=[√((1−δ)(1+s)+δ b²)−δb]/(1−δ). At rest C=cosh(a), and at a=0 use ω=√(1+|p|²). Only the positive physical pole enters. Continuum cuts of the overlap kernel are not part of this reduced Hilbert space.

**Analytical reduction and certified intervals.** Suppose any escaping configuration has energy below T=2ω(P/2). For t=aT, [edge.py](edge.py) checks t<.4. On each fermion line s≤sinh² t and b<cosh t. A negative cosine would require b≥1+√(1−sinh² t)>cosh t. Thus every component lies in |apⱼ|≤arcsin(sinh t). Implicit differentiation gives

    ∂C/∂(apⱼ)=sin(apⱼ)[cos(apⱼ)−δ(C−b)]/[(1−δ)C+δ b].

The bracket stays positive as any component drops towards zero, by the same interval bound. Dropping transverse components therefore gives lower bounds. For a photon with axial component x in lattice units the cost in those units is at least 2 asinh(|sin(x/2)|). Any photon with cost below t has |x|<.42. The latter function divided by |x| is decreasing by concavity on this interval and exceeds .97 there. Consequently the sum of absolute axial photon momenta is at most t/.97 in lattice units. The bound 2 arcsin(sinh t)+t/.97<2π−aP rules out an axial wrap.

Replace signed axial momenta by nonnegative absolute values and reduce their sum to P. Monotonicity permits this for fermions, and photon cost has the linear lower bound already given. The fermion energy is strictly convex on [0,P] for these settings. The [interval checker](edge.log) verifies (C″(C²−1)−C(C′)²)/a²>0 by subdivision, with primes denoting differentiation in ap. It checks ω′(P/2)<.9. Jensen's inequality bounds the two fermions at remaining momentum P−w by 2ω((P−w)/2)≥T−.9w. Radiation costs at least .97w. The resulting contradiction excludes a lower edge. For P=0 the initial monotonicity suffices. At a=0 use convexity and the unit-speed photon directly. The log gives P, inverse pitch, interval count, lower bound on the convexity test in 10⁻⁴ ticks, and T in lower 10⁻⁹ ticks. This test concerns independent asymptotic states. The discrete relative nodes need not contain the minimizer.

## Finite projection

For each radial midpoint t=(i+1/2)/n put r=R t² and radial weight r²R t/(π²n). The directions are signed coordinate axes, cube vertices and optionally edge centers projected to a sphere. For 6 directions each receives 1/6, for 14 directions axes have 1/15 and vertices 3/40, for 26 directions axes have 1/21, edge centers 4/105 and vertices 9/280. The weights sum to one. In the even transverse permutation and sign subspace, for orbit a use the normalized sum of basis states. A scalar kernel constant under the group then has projected element √(|a|/|b|) Σⱼ∈b Kᵢⱼ, i any representative of a. This accounts for all represented nodes without assuming full rotational symmetry at finite pitch.

We exclude exactly equal incoming and outgoing momenta from the internal photon transfer. The direction grids do not control the singular integral near coincidences. In fact fixed angular resolution with arbitrarily many radial nodes is a bad limiting prescription. For adjacent radii on one ray, weights scale as 1/n and the inverse squared transfer as n² in the interior. The Gauss matrix element can then scale as n. A convergent continuum study would need a common cell average or subtraction and controlled angular refinement. The finite exclusion is a distinct model, including the supplied cutoff. It gives no finite-volume error estimate or rigorous continuum prediction.

## Certificate map

[model.py](model.py) uses 140-bit Arb balls for nodes, physical-branch energies, trace contractions and exchange. [scores.py](scores.py) uses a floating diagonalization and scalar bracketing only to propose a root. The actual test checks B(P,E_low)<c<B(P,E_high) by Arb linear solves and verifies positive definiteness of H−E_high. At rest H−m is also tested. For each positive-definiteness test an approximate inverse Cholesky congruence is applied in interval arithmetic. Strict diagonal dominance with positive diagonal of the transformed symmetric matrix proves positivity, and even implies the proposal is invertible. Both signs give a strictly increasing B for E>0 below the first H eigenvalue. The rank-one secular equation therefore yields the lowest positive pole, and the connected residue is positive.

In [boost.py](boost.py), approximate symmetric Y for √H is certified by H>I, Y>I from diagonal dominance and ‖H−Y²‖F<2×10⁻¹². The Sylvester operator √H Z+Z Y has inverse norm at most 1/2 in Frobenius norm. Add 10⁻¹² radius to every entry. For the squared-frequency variants use the same positivity and crossing checks on X−E² and B. The composed poles are enclosed independently of the trial diagonalization. Preliminary rounding of photon energy differences across zero produced indeterminate powers in Arb. Direct interval products replace those powers. An initial cross-table lookup requested a full grid for an unrun pitch. The overlap check now uses only settings that were generated in both tables.

An initial Clifford test compared unevaluated complex expressions structurally. Expanding their difference gave a zero polynomial in every case. Lean checks the longitudinal Ward projection, denominator, phase-contact, mass-shell and transport algebra. Z3 checks the real identities, energy and threshold implications, transverse alternative, and sign controls. Neither formalizes continuum QED. The data are synthetic. Run bash replay.sh with the parent dependencies to compare the full logs, including searches, certificates and failed physical gates.
