# Which extension earns a place on the theory card?

[Review response plan](B.md) · [Exact roots](match.py) · [Opposite coupling](odd.py) · [Results](odd.log) · [Gauge integration](running.py) · [Enclosures](running.log) · [Thermal calculation](heat.py) · [Output](heat.log)

## Two proposed repairs

The new fermions are odd under an imposed Z₂. The Standard Model and Φ are even. Let their PQ charges be l,c,n for L,Lᶜ,N. A constant Majorana mass gives n=0. A Yukawa requires l=0 or c=0 with neutral Higgs. With winding w, l+c=−w. [Z3](constraints.log) enumerates five assignments over w=−1,0,1 with fixed unit color anomaly, allowing either orientation. The bare neutral pair permits both Yukawas. An exact new parity forbids ordinary lepton mixing. PQ alone does not. With Q winding q, common normalized weak and color anomalies would require 3q+w=1. A bare L cannot satisfy this with integer q in this family. D₁ and L with positive unit winding and bare Q,D₂ give common anomalies, E/N=8/3 and N_DW=1 under the parent normalization. A neutral L keeps N_DW=1 and E/N=2/3. Their solar photon targets are respectively 5.74 and 9.63 × 10⁻¹³ GeV⁻¹ with the [same QCD subtraction](../LAW-0262/force/photon.md).

Use real neutral mixing entries u=yv/√2, w′=y′v/√2. The matrix rows are (0,m,u), (m,0,w′), (u,w′,N). Its characteristic polynomial is (x²−m²)(x−N)−x(u²+w′²)−2muw′. At w′=0 and N>m, write signed roots r,−r−δ,N+δ. Coefficient matching gives

    r(r+δ)(N+δ)=m²N,    u²=δ[(N+δ)−m²/(N+δ)].

This corrects the heavy formula near degeneracy. Only for N≫m and δ≪N does the fixed-gap hard sensitivity y²N² approach 2δN³/v². The [Lean results](Response.log) verify the cleared characteristic and scaling identities. Arb brackets both light roots with opposite signs in disjoint intervals. The remaining root follows by trace. For m=1100 and fixed gap 1.991465 MeV the table uses μ=N.

| N in GeV | y | Direct linear correction / H² | Higgs parameter shift in GeV² | Light Higgs derivative magnitude |
|---:|---:|---:|---:|---:|
| 1555850 | .32 | −191771088 | 3.14×10⁹ | 8.10×10⁻⁶ |
| 10000 | .025499 | −50.303 | 823 | 8.99×10⁻⁶ |
| 2000 | .009582 | −.2841 | 4.65 | 1.25×10⁻⁵ |
| 1250 | .004308 | −.02244 | .367 | 1.52×10⁻⁵ |

The last row passes the direct .052662 H² test. A lighter N still leaves the [gauge contribution](matching.md) if L is linear. Choosing N freely after imposing N=G reopens one continuous input. A PQ-neutral **constant** mass removes these L contributions without requiring a light N. PQ still allows higher powers of |Φ|² multiplying the bare mass.

At fixed y²+y′² and y′/y=0,+1,−1 the 10 TeV gaps are 1.991, 2.211 and 1.772 MeV. For N=1250 the negative choice instead gives .239 MeV, below the [Xe-136 .404 MeV endothermic ceiling](../LAW-0262/dark/README.md) at 800 km/s. With opposite equal couplings the light eigenstate decouples from the Higgs at tree level. Values below 10⁻²⁰ for the derivative are numerical noise. Different CP phases remain untested. Use |g_h|=|eᵀ(dM/dv)e| for a normalized real eigenvector. The illustrative cross section μ_n²[.30 m_n g_h/(v m_h²)]²/π stays below 5.5×10⁻⁵² cm² in this grid. Loop amplitudes and inelastic scattering remain separate.

Add the [heavy-doublet one-loop limit](https://inspirehep.net/files/61bb12bcf56cbcd3ce539466f1506940) α m_Z/2≈355 MeV to m−m_light. This gives 355–359 MeV, subject to finite-mass and [higher-loop shifts](https://arxiv.org/abs/0906.5207). It motivates a soft pion and short charged track. The unbroken-phase two-body width proxy (y²+y′²)N(1−m²/N²)²/(8π) gives lifetimes ≤1.41×10⁻²⁰ s. It ignores finite Higgs masses, interference and thermal blocking. At 1250 GeV the 150 GeV gap leaves bosonic channels open but the massless formula is imprecise. The heavy singlet poses no obvious late-decay problem. This says nothing about the excited doublet's slower [conversion and decay](../LAW-0262/dark/README.md). At 41 GeV the 1250 singlet to doublet equilibrium ratio is .0078, so a precision relic calculation must include it.

## Common return to running and entropy

Use the [parent two-loop equations](../LAW-0262/gauge.md), inherited [group factors](gauge.py) and [interval flow](interval.py). D₁ and Q are at 45 TeV unless specified. Each actual threshold is integrated in order, including N below Q. Numerical shooting brackets an α₁=α₂ crossing. Arb validates the enclosing differential equations with order-seven interval remainder, endpoint signs and monotone difference on the final bracket. This certifies a crossing there. It assumes the parent effective matching, with no new charged states at f, no finite threshold jumps and only the indicated Yukawa. At y′=0 the bare and winding choices coincide to this accuracy. Nonzero y′ would require its coupled running.

For N=10 TeV, D₂=37.123 PeV, increasing the squared spectator mass by factors 1,2,3 gives gaps ≈.052,.102,.131. All three meet |gap|<.25 above 10^15.5 GeV. A stressed input (59.05,29.52,8.57,.96) instead gives .270 at the original mass. Lowering D₂ to 10 PeV gives −.137 and +.081 centrally and at that corner, with central μ≈6.148×10¹⁵ GeV. This exploratory move reduces the colored MS-bar term to −.02143 H² using g₃=.797, at fixed ℓ. It is not an independent mass prediction. D₂ is paid for by gauge agreement. The [proton benchmark](proton/README.md) holds D₂ at 37.123 PeV and rounds y to .026 for N=10 TeV. Its lifetime must not be transferred unchanged to the lower D₂ point.

Reintegrate the [parent fluid equations](../LAW-0262/heat/README.md) with the relocated masses in the pressure and p_L=d ln m_L/d ln r at f. At N=10 TeV and D₂=10 PeV, the bare p_L=0 case has peak visible T≈378 TeV, shift −.12547, radiation proxy .04425. The winding p_L=1 case gives 378 TeV, −.12719, .02524. Fine quadrature changes both shifted outputs by less than 10⁻⁵. Both assume the pressureless reservoir, equilibrium odd states, unchanged opacity and no explicit N collision kernel. They cannot be combined into a precision prediction with the early simulation. In particular a neutral pair alters the photon prediction and the inverse radiation transfer even with unchanged gauge running.

## A constructive alternative and its cost

[Shell design](shell.md) · [Pulse comparison](pulse.md)

Set z=|Φ|²/f². Use m_L(Φ)=aΦ S(z), m_D(Φ)=Φ[ℓ+(m_D/f−ℓ)z S(z)] with S₁=2z−z² or S₂=z²(3−2z). Both keep the inherited D condensate slope at zero and the mass, phase winding and first derivative of each mass at f. Both suppress the origin linear L term. They are positive along the nonzero reference pulse z≤√2. Higher fields would need a UV continuation. The lowest degree with S(0)=0, S(1)=1, S′(1)=0 uniquely gives S₁. A pure cubic L has three times the radial coupling. It preserves winding but fails the one-radial calibration.

Symmetry does not enforce a missing lower power. Use a finite Gaussian stress per real component σ²=Λ²/(16π²), t=2σ²/f². The heat operator exp(σ²Δ/2) sends the linear coefficient of Φ z^j to (j+1)! t^j. For |Φ|² z^j the |Φ|² coefficient is (j+1)(j+1)! t^j. These follow by repeated two-dimensional Laplacians. Hence matching the local mass square and squaring a separately averaged mass generally differ. At Λ=37.123 PeV, S₁ generates .01039 fractional D slope change, and the L–D₂ wide test gives .03694 or .16622 H² respectively for the separately averaged or local prescription. S₂ gives 4.76×10⁻⁷ slope change and below 10⁻⁹ H² for either L stress. The colored term persists. At Λ=f even S₂ fails by orders of magnitude. These are alternative operator stresses. Using the local matching all the way to the heavy scale stretches its validity. No sum with the hard MS-bar term, or actual bound on a Wilsonian completion, follows. A finite normal ordering can set the generated lower terms to zero at one scale.

**Decision.** Retain the bare odd doublet as the economical control if the common anomaly is dropped. It allows a second Yukawa, whose absence would be an additional restriction. For common anomalies retain S₂ and 10 PeV D₂ as an exploratory rival. The profile shape and its renormalization require extra assumptions. Neither replaces the minimal one-sector baseline. The [parent ledger](../LAW-0262/README.md) has at least eight continuous baseline slots including the two vacuum terms. In the extension add D₂, m_L and y after tying Q to D₁ and N to G. Releasing N adds one, an independent real y′ adds one more. The gauge fit, thermal target and chosen recoil gap consume three tests. An independent portal condition, higher operators and initial distributions are further costs. The cold force, photon target conditional on anomaly, charged track and double-radial response remain distinct tests. No protection of the light direction has been derived.
