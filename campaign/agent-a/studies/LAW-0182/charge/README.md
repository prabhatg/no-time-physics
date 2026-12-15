# When does a physical charge carry the measured momentum?

Independent challenge to the slab. This is a reduction with a spinless quenched unit probe, no Wilson sea, one periodic two-site direction, and two active spatial dimensions. All faces retain LAW-0181's compact weights. The test distinguishes three questions. Can the charge propagate? Can we see two different threshold energies? Can a reference hide the difference?

## Exact transfer before compression

Ground both planes at x separation 2. Orient left links into the middle (fluxes x,y), right links out (f,h), and two distinct periodic forward links between middle sites 0,1 (u,v). Gauss gives f−x+u−v=i and h−y+v−u=j for occupations i,j. Select left return flux x+y=−i−j and zero total right flux. A plane insertion at 0 creates i=1 and lowers x by one. Both final states from hopping to site 1, via u−1 or v+1, obey Gauss. Translation R interchanges sites and swaps each flux pair.

Write a=8 asinh(.1/2), r=exp(−a). In the electric basis D is diagonal with entries

    exp[−a (|x|+|y|+|f|+|h|+|u|+|v|) − κ (x²+y²+f²+h²)].

κ=0 keeps six temporal kernels. κ=1/4 adds a finite capacitance penalty at the material surfaces, varying the transfer explicitly. The four spatial Poisson weights ∑ r^|n| exp(inθ) multiply to F. In independent coordinates x,u,v the kernel at flux difference X,U,V is

    C = ∑_t r^(|t|+|t−X|+|t−U|+|t−X−V|).

Indeed the four face powers are t,t−X,t−U,t−X−V. The tails beyond the extreme shifts sum geometrically with ratio r⁴. Keep the entire sum. S advances the probe along a forward link and lowers its flux. Use

    T = √D F [1 + (S + S†)/4] √D .

For vacuum and pinned controls omit hopping. S is unitary on the full one-charge space. F commutes with S, is bounded and strictly positive, and the bracket is ≥1/2. Thus T is positive, injective and compact (D decays). For momentum sign η=± take charged states (w,ηRw)/√2. In the first component the hopping kernel on Rw is η/4 times C(X,U−1,V)+C(X,U,V+1). With hopping off both signs give exactly the same transfer. Scalar orientations, fixed ground and transfer slices are inputs.

Compress the whole T to |x|,|y|,|u|,|v|≤M with f,h derived. FFT convolution uses every needed shift, including the hopping margin, with padding. The neutral Perron vector is translation even. Shift it by the plane insertion and normalize within the retained space to get φ. The dropped norm squared is below 5×10⁻⁸ at M=10 for both costs (values below 10⁻¹² printed as zero). Let λ be the vacuum maximum and zη the charged maximum. εη=log(λ/zη), wη is squared overlap of φ with that normalized leading vector. Gη(d)=⟨φ|(Tη/λ)^d|φ⟩. Numerical eigenpairs and cutoff trends are evidence, without certified truncation error.

| κ at M=10 | ε0 | επ | ε pinned | w0 | wπ | Δε | t* | P floor | pinned visibility |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | −.281063 | .791112 | .117975 | .945880 | .956963 | 1.072175 | 2.930112 | .815125 | .887925 |
| .25 | −.090529 | .980167 | .307971 | .870073 | .878564 | 1.070696 | 2.934159 | .560457 | .871894 |

M=2 fails convergence. Relative to M=10 at zero cost all three gaps move by .041–.050 in magnitude and visibility by .106. At finite cost the even and pinned gaps move by .015 and .013, the probability floor by .016 and visibility by .075. M=4 to 10 changes each displayed diagnostic by <.01. Full lag and cutoff values in ground.log. The negative even gap **fails neutral vacuum stability** across the two sectors at zero source energy. Each sector separately has a ground. Multiplying the entire one-charge transfer by 2/3 (contractive normalization of the free hopping bracket) adds log(3/2) to every charged energy. This extra convention leaves motion unchanged and cannot establish a physical mass.

For Hη=−log(Tη/λ) use real time t*=π/Δε. The translated-launch amplitude is half the difference of the two return amplitudes. Leading phases are opposite. The two tails have combined modulus at most 2−w0−wπ. Hence the site-1 probability including all fields is at least max(0,w0+wπ−1)² at t* in the compressed model. This is a spectral bound evaluated with numerical weights. No Euclidean delay has been substituted for t*. Two momenta on a two-site ring supply no limiting velocity.

## A matched reference

Allow a degenerate spectator on the support, translated by a swap. Start in the symmetric state and prepare normalized records r0,r1 related by that swap on the two launch branches. Controlled rotations realize any real overlap c in [−1,1]. Subsequent evolution is identity on the spectator. Gauge charges are unchanged. The total momentum correlator becomes

    Gη,c = [(1+c)Gη + (1−c)G−η]/2.

The sum is invariant for all spectral functions. Each local launch has unit norm after compression and the same local spectral measure, mean energy, and response to a uniform lapse multiplying H. Any localized site measurement after launching there is unchanged. This matches the specified local controls only. A resolved record or a coherent translation test distinguishes the apparatuses.

At c=1 recover the original splitting. At c=0 both total momenta have identical spectra. Even for 0<c<1, both thresholds equal ε0 although amplitudes differ. A translation experiment on the bare probe plus field can still resolve both. With equal prior for total sign and the orthogonal record, read spectator swap sign τ. Joint spectral weights in order (++,+−,−+,−−) are (G+,G−,G−,G+)/4. At d=0 all outcomes have probability 1/4. Subsequent Euclidean weights are unnormalized, sometimes above one. Retaining τ=+ succeeds half the time. Keeping τ=− too and relabeling ητ loses no launches. Such a coherent support read needs access to both tag positions, a resource absent in an unread plane. The model assigns zero tag splitting and does not supply the readout dynamics. Independently resetting a fair bit without side information costs at least kBT ln 2 in the ideal isothermal limit. Conditional reversible uncomputation need not pay that independent reset cost.

## Direct path check

Start in the pinned charged ground and coherently shift along either link, leaving the output flux uncompressed. The overlap V is the autocorrelation at simultaneous unit displacement in u,v. A sharp flux state gives zero. With an additional orthogonal arm tag and balanced rail and tag readouts s,t=±, probabilities are (1+st V cos θ)/4. All four at θ=0 are logged including zeros. Unread tag gives no fringes, a resolved tag gives visibility V with opposite signs and equal acceptance, and sign feedforward recovers V. A controlled closed-loop shift (u,v)→(u−1,v−1) on the second path exactly aligns both fields, even for sharp input. This externally driven operation preserves Gauss but need not preserve energy. In the corrected sharp case at zero phase the middle two outcomes vanish. Neither tag erasure nor the loop shift follows automatically from mobile propagation.

The arrival time comes from the transfer generator and the separation from the chosen graph. No independent emergence of either follows. The fixed-metric model itself supplies a rival.

Run `bash replay.sh` here with Lean 4.19, Python, NumPy, SciPy and z3-solver. Lean checks momentum decoding and sharp-field erasure. Z3 excludes counterexamples to the listed algebraic statements under satisfiable premises. Neither verifies the floating-point spectrum. The log lists M, κ, dropped weight, gaps and residues in even, odd, pinned order, then delays 1–3 in the same channel order.

## B's extension · a mobile Wilson detector on one open square

[Plan](mobile.md) · [implementation](mobile.py) · [all outcomes](mobile.log). The loop permits conditional interference from a sharp initial field, at substantial loss. At t=4 the selected record has **visibility .688861 with only .013915 of preparations accepted**. The other .986085 must be counted. This is a second experiment, separate from the strip.

Use the LAW-0181 square with one irreducible planar spinor, m=.1, independent square mass .10652. Take the entire five-particle sector of eight slots, including all allowed lower-slot holes and particle excitations. The initial occupation has all four lower slots filled and the upper at 0, with zero flux. A fixed opposite charge sits at 0. For occupation I let q be the local counts less one per site and less the compensator at 0. The four electric fluxes are Eᵢ=n+∑_{j≤i} qⱼ. A balanced external rail opens matter links 0,1 on one branch and 2,3 on the other around the oriented cycle. Each branch has a unique simple path from 0 to 2. Neither the intermediate states nor the final arrival are prescribed. Both branches retain the whole gauge square. The gates can do work.

In the planar Wilson transfer take B diagonal 3+m, −1/2 on enabled bonds, C antisymmetric on the enabled oriented edges with entries (1,i,−1,−i)/2. Put the tree-gauge angle θ on edge 3, conjugating transport for the reverse entry. Eliminating the upper time row gives the one-particle block

    Q = [[B⁻¹, −B⁻¹C], [−C†B⁻¹, B+C†B⁻¹C]].

This is positive by the triangular factorization with diagonal B⁻¹,B. Set P to det(B) times all fifth minors of Q at θ=0 divided by 10000 (common phase convention after continuation). The winding coefficient is exact. On the first tree let h(I)=0. On the other let h(I) count occupied slots at sites 2,3. A frame rotation there removes θ, so the angled minor gains exp[iθ(h(I)−h(J))]. The code checks the factor at three angles. With r=exp[−8 asinh(.10652/2)] and d=n−n′−h(I)+h(J), the full compressed transfer entry is

    T(n,I;n′,J) = r^[(‖E‖₁+‖E′‖₁)/2] P(I,J) r^|d|.

The final factor sums the spatial face exactly. Removing it means replacing it with the indicator d=0. Then n−h is conserved. At the target, all lower slots again filled and the upper at 2, the two paths require n=0 and n=1 respectively. No matter-selected record can yield interference there. The active spatial face lifts this restriction. The controlled branch dynamics differ, so no common-unitary erasure of orthogonal states is implicated.

For each branch diagonalize the compressed matrix and apply T^(−it). With amplitude arrays A,B over every final record, the joint port and record probabilities are |A ± exp(iδ) B|²/4. For exact target matter and winding n use pₙ=(|Aₙ|²+|Bₙ|²)/2 and gₙ=Aₙ* Bₙ, averaging these over shots for the parity control. Phase-scan visibility for any chosen set is |∑gₙ|/∑pₙ. Ideal n-dependent rail phase correction can replace the numerator by ∑|gₙ|. It requires an additional controlled operation. In mobile.log each phase row gives selected, other target, wrong matter at the positive port followed by the same three at the negative port. Phases +1 and −1 mean δ=0 and π. The six probabilities sum to one. The missing-arrival outcomes may have rail fringes of their own.

| t | spatial face | selected n=0 | other arrival | wrong matter | V selected | V all arrivals | V corrected |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | off | .000731 | .000226 | .999043 | 0 | 0 | 0 |
| 1 | on | .000356 | .000627 | .999017 | .875851 | .508972 | .783137 |
| 4 | off | .020759 | .004535 | .974706 | 0 | 0 | 0 |
| 4 | on | .013915 | .024166 | .961919 | .688861 | .571501 | .672629 |

At t=4, face on, δ=0, the selected joint probabilities are .011743 and .002172. At π these swap. Turning off the carrier hops gives no arrival. From |n|≤6 to 8 the listed single-spinor diagnostics change by less than 0.000001. This is numerical convergence with no certified bound on the logarithm near zero. Z3 checks balanced-port normalization, the visibility identity and the final disjoint winding condition.

**Parity check failed on the original single spinor.** The [first run](mobile-first.log) stopped on an extra equal-yield assertion. At t=4 with active face the individual arm yields are .064427 and .011736. A single planar representation distinguishes opposite senses of turning. In the [additional test](parity.md) mix equal numbers of shots of each Clifford sign, complex conjugating P while retaining the same flux convention. Each arm now yields .038081. The selected visibility is .661556 at .014665 acceptance, with .527547 over all arrivals. With face off both visibilities still vanish. This control averages shots and omits the simultaneous second spinor in the determinant. The test uses external launch, rail, timing and readout and a static compensator. It supplies no bulk detector efficiency or autonomous clock.
