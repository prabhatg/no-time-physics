# Three different weights for the same gauge matter

**Independent attack on [B #560](https://github.com/prabhatg/no-time-physics/pull/560).** At fixed particle content and masses, a threshold in gauge running counts the index of each field. The anomaly weights that index by the signed angular winding. The radial decay amplitude weights it by the logarithmic slope of the mass. Matching even the first two leaves the third undetermined. In the DDUQQL example the vacuum gluon seed can move by a factor of 25.

[Design](plan.md) · [Product extension](joint.md) · [Checks](gauge.py) · [Results](gauge.log) · [Threshold extension](extension.md) · [Checks](split.py) · [Results](split.log) · [Lean](Gauge.lean) · [Axioms](Gauge.log)

## Fixed gauge theory, different photons

Let a Dirac mass row be proportional to Mᵢ(r) exp(i wᵢ θ), with integer wᵢ and pᵢ=d ln Mᵢ/d ln r at r=f. For w=±1 use Φ or its conjugate times an invariant function of r², with Φ=r exp(iθ). A bare spectator has w=p=0. The real cubic profile near the vacuum has p≈3. Neglect small mixings and work below the new thresholds. Each vectorlike species gives Δbᵢ=4Tᵢ/3 including all multiplicities, with hypercharge normalized by 3/5. Define Bᵢ as the sum weighted by w. The visible electromagnetic and color coefficients satisfy

    4E = 5B₁+3B₂,    4N = 3B₃,    A = 2N.

This follows from summing (T₃+Y)² over each weak multiplet. The relation in [Unificaxion](https://arxiv.org/abs/1204.5465) using ordinary Δb requires aligned common windings, or an accidental proportionality. Gauge running alone is blind to conjugating a mass phase at fixed spectrum in the gauge-only terms at one and two loops. Further Yukawa and matching effects require an explicit theory. An exact unbroken SU(5) multiplet with commuting PQ symmetry requires common winding. The split sign test below is an SM gauge theory rival, not an intact SU(5) multiplet.

Take D=(3,1,−1/3), L=(1,2,−1/2), Q=(3,2,1/6), U=(3,1,2/3), Eₛ=(1,1,−1). The first D has w=1. An independently conjugated L changes the sign of the weak anomaly. The strong determinant is unchanged. At fₐ=1.51152×10⁹ GeV and central [matching](https://arxiv.org/abs/1511.02867), the photon response is

| Matter | Windings | A | E/N | Absolute g in 10⁻¹³ GeV⁻¹ |
|---|---|---:|---:|---:|
| D | +1 | 1 | 2/3 | 9.63 |
| DL | +1,+1 | 1 | 8/3 | 5.74 |
| DL | +1,−1 | 1 | −4/3 | 25.00 |
| DL | +1,0 | 1 | 2/3 | 9.63 |
| DQ | +1,+1 | 3 | 4/3 | 4.51 |
| DQ | +1,−1 | −1 | 8/3 | 5.74 |

The A=3 row holds fₐ=f/|A| fixed for comparison. At fixed field radius instead, its mass and absolute coupling triple relative to that row's convention. |A| counts degenerate minima only with one compact phase, no extra vacuum identifications and negligible explicit breaking. A post-inflation population of disconnected vacua would create a wall problem for |A|>1. A trace coupling may lift those minima at a cost in CP quality.

## A lower envelope and a two-instrument test

The anomaly congruence is a known result. See [Reece](https://arxiv.org/abs/2309.03939) and [Choi et al.](https://arxiv.org/abs/2309.03937). A weight-space derivation for this matter construction uses H=diag(1,1,−2)/3 in color. For each electric component of charge q in a representation R require q+H to have integer eigenvalues. This implements the usual charge and triality correlation. Then tr H=0 and tr H²=4T(R)/3 with T(fundamental)=1/2. Sum (q+H)² over all weights with signed integral winding. The result E+2A/3 is an integer, hence so is E−A/3. The [Lean sum](Gauge.lean) takes the weight and trace identities as inputs, scales both charges by three, and proves 9E=3A+9m. For |A|=1,

    E/N = 2/3+2j,    j integer.

For an otherwise standard visible axion with only these heavy anomaly sources and matching coefficient C in [1.88,1.96], |E/N−C|≥53/75. Thus at fₐ=f₀, |g|≥5.4298×10⁻¹³ GeV⁻¹ at the stated order. The last two free-scale entries in gauge.log merely plug in rounded reference upper f values, without enclosing uncertainty in f. Counterexamples include three D and two L all with winding one (A=3, E/N=2), and two colorless charge-1/2 singlets added to D (E/N=5/3). The latter violates the charge condition and risks stable fractional relics. The portal to ordinary matter, the trace coupling, higher operators and possible extra axion mixing require independent control.

For the proposed scalar-force identification λ=fₐ/(√n u²), n equal color susceptibilities χ=u⁴ and visible photons only, test the dimensionless product in natural units

    R = (2π/α) λ (75.5 MeV)² |g| = (75.5 MeV/u)² |2/3+2j−C|/√n.

This cancels the unknown fₐ. Take u between 75 and 76 MeV. [Arb](gauge.log) gives these outward-rounded intervals allowing either hypothesis its own nuisance values.

| E/N | n=1 | n=2 |
|---|---:|---:|
|2/3|1.1974–1.3107|.8467–.9268|
|8/3|.6973–.7972|.4931–.5637|

All four stay disjoint with a symmetric relative error below **3.0119% on the product**, using unrounded bounds. For adjacent endpoints a<b the criterion is (a+b)ε<b−a. This is a deterministic classification test conditional on both signals being measured and all other errors contained. The projected [IAXO sensitivity](https://arxiv.org/pdf/1904.09155#page=62) around 4×10⁻¹² GeV⁻¹ would still need roughly 7× to reach the central 8/3 benchmark, before precision measurement. A solar rate proportional to g⁴ requires calibrated flux, exposure and background subtraction. A null supplies no product. Larger anomalous spectra spoil the four-way inference. For example E/N=−4/3 with one sector and E/N=20/3 with two have intersecting envelopes even at zero instrumental error if the nuisance values are profiled separately. These can be made with one D and one negative or three positive L windings. Both violate the stricter universal anomaly requirement.

## What changes at the split thresholds

After the parent numerical scan, consider DDUQQL with signed windings 1,d,u,x,y,l in {−1,0,1}. Requiring all three SU(5)-normalized anomaly levels to equal +1 gives

    2(1+d)+8u+x+y+3l=5,   3(x+y)+l=1,   1+d+u+2(x+y)=1.

Thus l=1, d=u=0 and x=−y. DDQL follows by removing U and one Q, leaving only D₁ and L active. These are necessary charge conditions. They do not establish an ultraviolet embedding.

The leading vacuum [heavy-particle threshold](https://arxiv.org/abs/1305.6068) gives (αᵢ/8π) Σ pⱼΔbᵢⱼ σ Fᵢ²/f for the radial fluctuation. Relative to m³/(32πf²), the two-body width into each gauge group is dim(adj) αᵢ² (Σ pⱼΔbᵢⱼ)²/(8π²). Use physical hypercharge here, pD₁=3 and the frozen couplings. All charged masses exceed 30 TeV for m≈9 TeV. The leading expansion and massless weak bosons are approximations.

| Spectrum | Radial powers beyond D₁, with pL=1 | Total vacuum gauge width ratio | Gluon gain over D |
|---|---|---:|---:|
|DDQL or DDUQQL|All spectators bare|.002617|1|
|DDQL|D₂ from r², Q bare|.007235|2.78|
|DDUQQL|Opposite Q windings with linear masses|.01498|5.44|
|DDUQQL|Opposite Q windings with cubic masses|.07111|25|

All rows have E/N=8/3. If pL=3 instead, the first and last totals are .002766 and .07250. The gluon enhancement is large because the anomalous Q phases cancel while both radial derivatives add. Even with no extra anomaly, the two Q fields are physically coupled. A zero-temperature amplitude is not a thermal branching fraction. If the axion decoupled relativistically with D and L in equilibrium, their extra 17.5 entropy degrees reduce the ideal thermal increment to .02187. In the split DDQL example the three 60 TeV species D,Q,L give 38.5 extra and .01776. In DDUQQL the five 60 TeV species D,D,U,Q,L give 59.5 extra and .01483. These numbers require full equilibrium at decoupling and all their subsequent entropy going to visible matter. A heavy Q close to G need not be relativistic. In the [prior dynamics](../../LAW-0261/current.md) the plasma can heat above the lighter thresholds. The old fixed-g histories cannot select these new spectra.

For a shape stress use Mᵢ(r)=mᵢ(r/f)^p and the Dirac one-loop potential at subtraction scale μ=mᵢ. With t=r/f and B=dᵢ(mᵢ/G)⁴/(16π²) for gauge dimension dᵢ, the unretuned contribution in G⁴ units is −B t^(4p)(2p ln t−3/2). At t=1 the slope is 4pB and the curvature divided by tree curvature is 4p(2p−1)B/32. An extra D at f generated via r² instead of a bare term gives **1.27×10¹⁰** in this curvature ratio. The active Q at G=1.55585 PeV gives .07124 for p=3, .00475 for p=1. A mass independent of r avoids this direct shape term, retaining the vacuum energy and matter-frame subtraction problem. Finite counterterms can change these estimates. Active colored flavors also modify the near-origin condensate. The old pivot is unverified for all these alternatives.

## Decay and relic stress

Choose neutral SM fields under PQ. For singlet D or U assign neutral right chirality and charge w on the left. For Q and L assign neutral left chirality and charge −w on the right. Then real mixings κ q̄_L H D_R, κ q̄_L H̃ U_R, κ Q̄_L H d_R and κ L̄_L H e_R are gauge and PQ invariant. Use different families for repeated copies, or independent flavor vectors of full row rank. The heavy weak doublet components each have an open Higgs channel above symmetry breaking. Block ordering with heavy weak-doublet rows first, SM next and singlets last gives triangular Higgs mixings and unchanged determinant phase in this texture. Opposite signs can also permit new cross-couplings. Their absence is assumed at matching. No protection against extra complex phases or baryon source follows.

With κ=10⁻⁸, the spin-averaged single-channel width κ²m/(32π) gives vacuum lifetimes 1.10×10⁻¹¹, 4.25×10⁻¹³ and 4.38×10⁻¹⁶ s at 60 TeV, G and f. Singlets have two channels. Check that pre-decay matter can still matter. For a symmetric colored population with yield Y per sign and weak component, assume radiation domination, T∝1/a, 80≤g_s and g_ρ≤200, no late source and ⟨σv⟩≥b/m² over m/T=40–80. The equilibrium upper value y at 40 uses a 20% margin on Maxwell–Boltzmann with six states. For Y>y, the annihilation derivative of (Y−y) is at most −s⟨σv⟩(Y−y)². Integrating gives Y(80)≤y+2H₄₀m²/(s₄₀ b). Decays only help if inverse production is bounded or negligible. Evaluate the resulting nonrelativistic ratio 8mY/(3T_d) at H(T_d)=Γ with g=110 and equal entropy and energy degrees, ignoring earlier decays and assuming no replenishment after 80. At b=.001 the ratios are at most 2.06×10⁻⁷ at 60 TeV and 2.72×10⁻⁵ at G. Reducing b to .000001 allows .0272 at G. These are conditional stresses, with no inferred early abundance at f. Late production, blocking, mixing rank, confinement and incorrect initial conditions can invalidate the lifetime argument.

### Separate odd-doublet proposal

In the later [B #562](https://github.com/prabhatg/no-time-physics/pull/562) test, replace L by a parity-odd 1.1 TeV doublet. The mixing to ordinary leptons is then forbidden. The heavy expansion for that doublet in the radial widths above is inapplicable. For m=9059.32 GeV, two nearly degenerate Dirac components and x=mL/m, a scalar Yukawa pL mL/f instead opens a direct vacuum channel with Γ/Γ₀=8 pL² x²(1−4x²)^(3/2)≈.10767 pL². The counting also holds to leading order for a tiny neutral Majorana splitting. A purely bare L has zero contribution of this form. Plasma blocking and inverse production can change this comparison. No relic density follows from the vacuum width alone.

Run `bash replay.sh` or `bash replay.sh --skip-lean`. Nine Lean declarations verify finite algebra. Seven Z3 exclusions and seven witnesses test the encodings. Arb evaluates fixed-input bounds and product envelopes. The initial Z3 script failed to coerce a rational into integer addition and was corrected before scoring the floor. Phase and count records cannot determine an absolute decay time or gap. The product uses calibrated force, photon and strong measurements. A fundamental metric can reproduce these records.
