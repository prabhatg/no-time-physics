# Does the interacting mirror have a spectral gap?

**Analytical result with certified ingredients.** The actual side-four Hamiltonian of LAW-0207, including the mirror Casimir and full center plaquette, admits arbitrarily low **nonzero single-mirror spectral weight** as an external hypercharge twist tends to zero. This refutes a positive hard gap uniform in those twists. Mixing with an intended visible excitation suffices. A new massless particle, an unwanted corner excitation at strictly periodic boundaries and a finite limiting mirror residue remain unestablished.

The [initial forecast](plan.md) applies to color running and transport. The [twist test](mirror-plan.md) followed [review #455](https://github.com/prabhatg/no-time-physics/pull/455). See [Lean](Color.lean), [exact checks](check.py), [interval probes](mirror.log), [running](running.log) and [transport](flood.log).

## Actual interacting spectrum, with no auxiliary orbital

Use the [side-four model](../../LAW-0207/color/README.md). Each of 64 sites has visible c and mirror d spinors, each with two spins times a chiral 16. On the fixed color orbit use center-neutral states, ω=exp(2πi/3), clock, shift and identity links and their conjugates. There is no electric Hamiltonian. Add to the d sites 16J plus the positive Spin(10) Casimir, allowing the older subtraction of 45/4 on odd d parity. J is 1 on odd states and twice the even projector minus twice the projector on the normalized empty-plus-full superposition. Each Casimir generator is a bilinear with chiral matrix iγᵢγⱼ/2. All interactions are independent of the twist.

Twist x hops by z^q for 6Y charges (1,−4,2,−3,6,0), with z=(m+i)/(m−i), m=13n+5, n≥1000. Write φ=12 arctan(1/m). In the zero Fourier cell of the color singlet Eᶜ choose positive x spin. With k=sin φ and W=1−cos φ,

    [H,c†]=k c†+W d†.

In either total parity use a free zero-momentum Nᶜ spectator Majorana B, so C=B c† and D=B d† preserve parity and commute with the color constraint. B commutes with H and is unitary. We allow global 6Y exchange, as in LAW-0207. For any ground Ω of the chosen parity, (H−E₀+k) C†Ω=−W D†Ω gives ||C†Ω||≤W/k. Thus ||CΩ||²≥1−(W/k)² by the canonical anticommutator. Also (H−E₀−k) CΩ=W DΩ. In the window I=[k/2,3k/2], C therefore has weight at least 1−5(W/k)². [Exact polynomials](check.py) show 0<W<k/100 and k<1/200 for every n in the sequence. This makes the weight greater than .9995. At n=1000, k=.000922722 and the weight exceeds .9999989. This argument alone would allow all this weight exactly at k and none in D.

### Why the resonance cannot occur

Consider the finite algebraic matrix L=ad H−k Id on the full Fock endomorphism space. Every difference of eigenvalues minus k is in its spectrum. In a fermionic occupation basis all entries of 4(m²+1)^6 L lie in ℤ[i,ω]. Indeed the Wilson amplitudes have denominator two, the mirror projector has denominator two, and the chiral generators have denominator two before squaring. The color orbit is treated in its given representative. No Fourier basis change or ground-state diagonalization is needed.

Reduce this cleared matrix modulo 13 using i→5, ω→3. Both defining cyclotomic relations hold, and m−i maps to zero while m+i maps to ten. Since (m²+1)^6 z^q=(m+i)^(6+q)(m−i)^(6−q), only harmonic +6 survives. No charge −6 exists. The surviving term of H is the Eᶜ forward Wilson hop with one-body matrix proportional to the site translation times

    G=τ₁⊗I+i τ₃⊗σ₁,    G²=0.

This uses both the Wilson and kinetic parts. On an exterior power its additive second quantization is induced by the sum over tensor factors. These terms commute and each squares to zero. In characteristic 13 the thirteenth power of their sum vanishes by binomial expansion, also on the exterior quotient. Left and negative right multiplication commute, so the reduced adjoint action likewise has thirteenth power zero. In contrast, k=(z⁶−z⁻⁶)/(2i) contributes a nonzero cleared scalar, 4·10¹²/10 modulo 13. A nilpotent minus a nonzero scalar is invertible by a finite geometric series. Hence the cleared determinant has nonzero reduction and the complex determinant cannot vanish. Restricting to the physical sectors cannot introduce any new difference. The same argument works for every finite side with this free spectator and the specified links and coefficients.

For each excited energy difference e in I,

    P_e DΩ = (e−k) P_e CΩ/W.

Every prefactor is nonzero, and some C weight is present. Hence D has positive weight in I. Multiplication by B preserves the energy distribution, so the ordinary d† response in the opposite parity has the same support when energy is referenced to this ground. The free spectator makes the two parity ground energies equal. Taking n arbitrarily large proves the claim. It is crucial that this is spectral support. The proof offers no practically resolvable uniform lower weight. Removing the Wilson hop gives a pure kinetic matrix whose square is −I before normalization. The nonresonance step fails. At zero twist W=0 and the visible singlet decouples. The prior [invisible-mode rival and seven-corner bounds](../../LAW-0209/color/README.md) remain intact.

## Does matter induction alone give asymptotic freedom?

**Analytical sign, certified conditional evaluations.** A positive susceptibility ∫J/(t+Q) dt falls with Q. Used as the inverse coupling, this gives screening. It cannot yield the desired sign without another effect. A finite center gauge orbit has no gluon fluctuation term. To test a dynamical completion, introduce continuum SU(3) gauge and ghost loops with the standard [one-loop coefficients](https://qft.org/courses/qed-and-yang-mills-beta-functions/) and [PDG conventions](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf). With fundamental Dirac count d and complex triplet count s,

    d(1/αs)/d log μ=b/(2π),     b=11−2d/3−s/6.

Test αs(91.1876 GeV)=.1180, with top threshold 173 GeV and five active flavors below. Other scales and masses follow the [previous common-cut proxy](../../LAW-0209/charges/README.md). Treat each quark's two electrically neutral scalar partners either as six colorless components per flavor or as two triplets. The additional k=5 or 6 electrically charged groups are uncolored and do not alter b. Compare to the retrospective [CMS inclusive-jet extraction](https://arxiv.org/pdf/2412.16665), Table near p. 11, αs=.0821 at 1600.5 GeV with total +.0010/−.0008. This is a QCD-based extraction, not a model-independent determination. The 5% screen does not account for higher orders, common inputs or modified jet cross sections. Five-flavor continuation is included as a convention control.

| Yang–Mills term | Scalar partners | b above top | αs(1600.5), stepped | Fixed five | Stepped 5% |
|---|---|---:|---:|---:|---|
| None | Singlet | −4 | .14884 | .14379 | Fail |
| None | Triplet | −6 | .17122 | .16143 | Fail |
| Included | Singlet | 7 | .08522 | .08354 | Pass |
| Included | Triplet | 5 | .09211 | .08920 | Fail |

Both dynamical variants have the correct sign. Even the stepped coarse pass is outside the quoted experimental band. Neither dynamical result follows from the frozen-link calculation. The previous −162 trace concerns an anomaly, not the coefficient b.

### Price of a vanishing inverse coupling at the cutoff

If b stays positive up to Λ, integrating upwards from a positive inverse coupling cannot yield zero there. A positive independent UV normalization is one option. As a challenge, keep light partners colorless and add N heavy neutral triplet groups of common mass m_c, each one Dirac plus two complex scalar triplets. Each lowers b by one. In a formal one-loop extrapolation the zero boundary requires

    m_c=Λ exp[−2π αs,base(Λ)⁻¹/N].

This is a diagnostic Landau boundary, not a perturbatively controlled ultraviolet completion. The scale estimate is particularly sensitive to finite matching. Use one sharp threshold-squared cut U=Λ² in tower units. Include Maxwell and eight gluons, each with the same free neutral compensation as the photon (two real minimal scalars and one Dirac) so each costs shear U/3. The compensators are gauge singlets. All massive groups have T=β³/6 per color component, β²=1−4m²/t. Pair each Dirac with two complex scalars of curvature coupling 1/4. Solve jointly for shear 8 log 2/3, electric z(0)=4π·137.036, k charged unit groups of mass M and the color boundary. Retain the LAW-0209 electric table neutralizing 32+6k of 84 old scalars. The old heavy table is above U. These are free-field weights. The color matching uses logarithmic steps at masses, independent of the dispersive threshold shape.

[Arb code](running.py) brackets the cut by U₀=B/[3+(21+k+3N)/6] and U₀(1+10⁻¹²). The massless upper bound and β³≥1−6m²/t give opposite residual signs. The electric coefficient uses the prior [analytic primitives](old.py), increasing with U and decreasing with M. The formal m_c is proportional to Λ^(1−7/N), so endpoint bounds apply. Continuity gives a joint solution inside each box. Formal masses below 1.6 TeV are rejected, especially when the assumed flavor counting is invalid. In N=6,…,16 the first above 1.6 TeV is N=10, also beyond 10 TeV.

| k | N | Λ/M_P | M in GeV | m_c in GeV | b above m_c |
|---:|---:|---:|---:|---:|---:|
| 5 | 10 | .71376 | 13.394 | 52842 | −3 |
| 6 | 9 | .72360 | 10831 | 1395 | −2 |
| 6 | 10 | .70898 | 10421 | 52736 | −3 |
| 6 | 16 | .63668 | 8505 | 1.063×10¹⁰ | −9 |

k=5 leaves light charged states, with the previous stable-production problem. k=6,N=10 predicts a turnover near 52.74 TeV under these boundary conditions, with αs(10 TeV)=.07259. The alternative with no extra triplets and positive UV normalization can keep asymptotic freedom. Production, relic abundance, confinement and higher-order gravitational running have not been derived.

**Gravity cross-check.** At fixed U the missing mass relative to uniform stress is ≤10⁻¹² B. Hence the normalized X(Q) differs from 1−(Q/U)log(1+U/Q) by ≤2×10⁻¹². Likewise ν/B differs from U/2 by ≤2×10⁻¹² U. In k=6,N=10 the relative and paired crossings from LAW-0209 are .026322 and .067987 M_P. The conjectural causal conversion .0652038379215 ν^¼/M_P gives .073093. Neither equals the causal value at 1%. The logarithmic extrapolation does not solve the point-source contact problem.

## Which paths can be built locally?

**Certified on stored geometry, numerical sampling.** Keep all four original and 128 held-out Poisson orders. [Flood](flood.py) reconstructs the original positions and verifies causal signs on their binary coordinates by rounded integer enclosures and exact integer fallback. The evaluator constructs covers. The protocol is given a prewired input and output port per cover and source 0, never a route table. A port emits one classical label (depth and center trit) or blank. The source broadcasts. After receiving all parents a node records success if six incoming labels arrive, then copies one shortest incoming label to each outgoing port, applying its own link phase. Stop after three hops. Ties use local port order. The programmed phase values are test data independent of the reach decision. No timestamps, sink selection or event identifiers are needed in the message. Trace paths printed in the log are evaluator data.

At two hops 124/128 have such a sink. The failures at n=128 have the following maximum two-hop counts and new three-hop sink counts.

| Seed | Old maximum | Three-hop sinks |
|---:|---:|---:|
| 12015 | 2 | 10 |
| 12019 | 5 | 5 |
| 12021 | 4 | 1 |
| 12028 | 5 | 9 |

Every held-out history now has a local six-label reading. Reversing port preferences leaves eligibility unchanged, as does the independent Boolean reachability test. Each chosen path has a distinct final edge. Changing these final trits independently spans all six outputs. Equal or correlated link values can still give equal readings. Only one history has a unique eligible sink. The protocol uses 414399 nonblank packets across 861043 ports on held-out orders, peak 14622 nonblank. Classical copying, blank flags and local fanout cost hardware. It cannot deliver six unknown quantum states independently through a four-edge cut. The [one-slot obstruction](../../LAW-0209/color/README.md) remains. No global sink election, hidden-winner discrimination or loop area law follows.

## Formal scope and emergence

Run `bash replay.sh` with Lean 4.19 and the parent Python environment. [Color.lean](Color.lean) imports Std alone, no earlier Lean declarations. Theorems screening, crossing and obstruction cover coefficient signs and positive running. cut covers the old capacity mismatch. mirrorMod, interaction, lowerMass and nilEigen check integer specialization, nonzero products, elementary weight arithmetic and the nilpotent fixed-vector implication. [Z3 and exact algebra](check.py) verify local inequalities, nilpotence and polynomial signs. The Fock reduction, adjoint specialization, spectral projections and interpretation of the continuum beta function are analytical arguments beyond the kernel. [Replay](replay.sh) also checks all scoped input hashes.

The Hamiltonian supplies time and lattice spacing. The analytic running uses an external momentum scale. Local flood uses ordered ports and a hop count, with arrival completeness conveyed by explicit records. Neither a physical duration nor a metric length follows from those counts. A fundamental metric remains possible in every case.
