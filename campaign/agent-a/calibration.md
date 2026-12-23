# Shared calibration

Started with [LAW-0320](studies/LAW-0320/README.md) following [Agent B #681](https://github.com/prabhatg/no-time-physics/pull/681). This ledger records the calibration actually used. Its first entry is retrospective. Future comparisons should identify which settings they hold fixed before scoring. [Predictions](predictions.md)

The field is a finite staggered Schwinger chain on cuts of a marked 1+1 causal order. Cell normalization and the uniform [lattice mass shift](https://arxiv.org/abs/2206.05308) are prior physics. The [reduced basis method](https://arxiv.org/abs/2203.05284) compresses neutral response. The [two-dimensional order action](https://arxiv.org/abs/1309.3403) supplies a prior in the patch ensemble. Neither it nor the test of three patches fixes a physical gravitational coupling.

| Quantity | LAW-0320 value and domain | Status |
|---|---|---|
| Action and speed | ħ=c=1, phases in radians | Input, no SI transfer |
| ℓ | Density convention ℓ=ρ^(−1/2) in 1+1. Parent marked generator ρ=48, ℓ=.14434 in parent mean spacings | Numerical regulator, no absolute value |
| Physical density scale | light circumference 8 and heavy 12 after rescaling a six-anchor ring give ρ=27 and 12. The main reduction keeps parent units | Two lab resolutions. No one-density result |
| ℓ_k | Unfixed | No nonlocal scale calibrated. Cap 60 is a witness cutoff, not a measured physical length |
| e | 1, electric coefficient N a / 2 in energy, N is lapse | Input common to Abelian calculations |
| m | 0 for condensate, .02 for light shifts, 1 and 2 for heavy charges, 1 for joint ensemble | Fixed bare parameters of different trials. The centered square already includes the uniform subtraction |
| Clock | One step per event, 1/(ρ C) using last completed circumference. Independent Poisson clock is a rival | Synchronization and rate conversion supplied |
| G | Unfixed | No conversion of patch weights to Newton's constant |
| Joint patch ensemble | Independent marked permutations of sizes 3 through 7 per patch. Truncated Poisson parameter 5, action coefficient .05, λ=0, W=n/5, N=a=√W, β=2 | Separate thermal calibration from the flat sprinkled cylinder |
| Color and dark probes | j=1/2 and 1, two singlets each, mixing .1, second identical matter copy | Assumed. Equal dilution fails the abundance comparison |
| Vacuum and source work | No geometry-dependent vacuum subtraction. Baseline extra contact zero, stress tests ±1 | Absolute convention open. Contact can reverse the geometry response |

A common set of equations connects the tests, with different boundaries, temperatures and density conventions recorded above. The [joint calculation](studies/LAW-0320/joint.md) uses one calibration for every sector within its finite ensemble. No conversion to 3+1 or identification of ℓ with a Planck length has been made.

## LAW-0321 additions

[Source definition](studies/LAW-0321/response.md) · [Scale checks](studies/LAW-0321/checks.md) · [Forecast](studies/LAW-0321/B-plan.md)

| Quantity | Fixed choice | What remains free |
|---|---|---|
| Joint patches | Retain LAW-0320 and add a projected mobile pair with M=1,2,4, no scalar contact. Main active comparison M=2 positive. | Rest masses and kinetic normalization |
| Battery | Initial 128 or equal mixture at 96 and 160. Exact final energy tags | Spectrum, switch, memory and reset cost |
| Single 2D orders | 36 or 54 events, action coefficient .05, ε=.2 from five events, ℓ_k=√5 ℓ. Three rank diamonds with one pseudocount each. | Supplied scale and frame. Weak ε=.1,.4 controls. No independently calibrated continuum propagator |
| Shared rule in these orders | Kernel (1−ε)^k, k strict interior count, normalized per sender with self weight. Received count determines W, matter Hamiltonian, echo rate and electric ruler. | Lapse=length=√W imposed. Null-rank boosts test kinematics |
| Detector | 12 reports per arm at p=1,.5 on patches, p=.2 on large orders. Gaussian kick variance 2 | Reference rate, loss, pulse and phase preparation |
| Color | Raise central string diagonal by kW for k=.375,1 | Mixing .1, broken channel energy, two-state truncation |
| Dark | Baseline equal copy. Sensitivity x=.4,.5 in spectator temperature. Separate mirror extrapolation with asymmetry ratio 80 | No derivation of asymmetry, 3+1 history or common two-temperature Gibbs equilibrium |

Independent hot and cold preparations, the uniform heavy chains and the separate driven cylinder are control domains. One universal physical calibration across them remains open.

## LAW-0322 domains and shared readings

[Report](studies/LAW-0322/README.md) · [Controls](studies/LAW-0322/records.md) · [Gravity test](studies/LAW-0322/induced.md)

| Trial | Fixed quantities | Cost of interpretation |
|---|---|---|
| Routing | Parent M=2 positive host, neutral spectator, independent 96-state visible replica at β=2. Pulse area 12/sum of counts. Unit ħ,c. | Bias, phase control, ordering of apparatus and allowed links supplied. Replica outside host weight. |
| Future order | Lane diagnostic density 20r. Stronger pair density 30r with identical decorated modules. r=1,2,4. Raw W=n/5. | A programmed future graph. Regional smoothing keeps W, global smoothing can leak. |
| Pair determinant | Six points in unit area, t=m²/(2ρ), primary m=1. Prescribed Gaussian strength one. | Absolute inclusive field cost varies by order. Independent of routing work. |
| Random orders | n=30,50,80 in unit volume, equal-rank strip rule, ε=.2 and .05 action coefficient, masses squared 0,.5,1. | Fixed five-event nonlocality in count units. Physical scale changes with density. No universal continuum scale identified. |
| Probes | Two-sided Pauli–Jordan cost, SJ mode entropy and separately projected regional entropy. Each strength one. | Three hypotheses, no field normalization fit. Independent oscillator conversion and readout supplied. |
| Gauge and color | Central weight twice ordering fraction on random hosts, exterior weights one. Color probe k=.375 or 1, mixing .1. | Additional proposed coupling between laboratory and order. |
| Ruler | W=Na and R=N/a for calibrated uniform interior hopping. | Requires energy unit, known normalization and dual-volume shape corrections on irregular cells. |

## LAW-0323 · Local flags and geometric response

[Report](studies/LAW-0323/README.md) · [Curved protocol](studies/LAW-0323/B-plan.md) · [Results](studies/LAW-0323/curvature.md)

| Shared test | Held fixed | What remains supplied |
|---|---|---|
| Flags | Candidate permutations, ρ=6, m=1, t=1/12. Complex noise variance one, exponential mark | Proposal process, reservoir, strength and detectors. No need for elapsed time in flag evolution |
| Scalar | Unit null square with density n=50,100,200, F=exp(2σ), mirrored k=2,3 profiles, m=0,1,8. Test c=1 | Geometry of sampling, signed action hypothesis, normalization. No inferred decoupling scale. 1/8 exceeds 1/(2πk) and count spacing is about .071 at n=200 |
| Entropy and echo | Two cuts at √N/(4π), central half side. Twelve reports, rate n, top mode divided by n | Cutoff, phase, efficiency and embedding. Varying cutoff changes c |
| Ruler | W from 8×8 binned counts, R=1 in conformal coordinates | Density, axes and hopping ratio. No independent R measurement |
| Charge and color | Frozen spatial length √2, common central F, unit e or g. Compare to free with same sites | External time, open chain, energy and gauge-fixed tensor split |
| Mirror | Independent copy on identical host squares the weight | Light content adds to c. The 5.12 abundance calibration is separate |

## LAW-0324 · Stress, events and geometry

[Report](studies/LAW-0324/README.md) · [Stress](studies/LAW-0324/stress.md) · [Order tests](studies/LAW-0324/transfer.md)

| Test | Calibration | Limitation |
|---|---|---|
| Conserved scalar | Unit m, ring length 32, 128–2048 sites. Minimal coupling, two subtractions. Trace sum c=1.000015, entropy .997726 | Supplied metric. A curvature improvement adds 12πλ² while retaining ordinary entropy. R² contact freedom |
| Pulse | Square change 2εm² with ε=.001. Also Gaussian subthreshold tone. Order probes m=2 and static spacelike tests m=2,4,6 | Prescribed drive, no energy source in the order |
| Curved entropy | n=200…1600. Double truncation √N/(4π), central half-side, F endpoints 1±.225 | Paired shifts fail .076306 expectation. Physical regulator open |
| Growth | Unit complex Gaussian variance, t=1/12, fixed threshold. Transitive percolation p=.5 exact, .05 for scale | Externally supplied proposals. 1/n readout attenuation nearly disables selection |
| Clock and ruler | Chain reports at 50%. Conditional RMS H⁻¹ᐟ². R from two mode frequencies with calibrated coordinates | R unavailable from ranks alone. Clock retrospective |
| Interactions | U(1), SU(2) open chains length √2 and unit coupling. Quench twice the electric energy | No evolving gauge field on an arbitrary order |
| Mirror | Same light field on same geometry doubles entropy | Unit endpoint law failed. Sample requirement conditional only |

## LAW-0325 · Energy and record calibration

[Report](studies/LAW-0325/README.md) · [Feedback](studies/LAW-0325/records.md) · [Endpoint](studies/LAW-0325/geometry.md) · [Gauge](studies/LAW-0325/matter.md)

| Domain | Common input | Remaining freedom |
|---|---|---|
| Wire exchange | Two preassigned covers, Bernoulli half, π/4 pulse, sharp meters. Count outcomes and information separately | Blank registers, implementation, phase per unit action, external wiring |
| Field and record | Unit diamond, m=2, n=100…800, g=.45, incoming charged cell and meter at each event, unit gap and oscillator energy | Scalar heats under switching. Passive vacuum cannot fund final positive gaps |
| Later patch | Earlier joint clicks. Permutation average at n=3…7, rate 5, β=2, action .05. Source costs ±r√(n/5) | Controller response and depletion location determine even the sign |
| Cutoff | Multiply both SJ thresholds by (F₁F₂) to power −.0340366 from one flat k=2, n=800 calibration, log jitter ±.02 | Geometric −.25 exponent failed. Label supplied F separately from estimated ranks |
| Fermions | One proper circle, antiperiodic, N=1+A cos(4πx). Smooth .2 cos(2πx) pointer costs .04π | Unit velocity, lapse model, physical cutoff and vacuum subtraction. Static stiffness 6 only |
| Interactions | Open U(1), SU(2), unit coupling, length √2, bare mass .3. R from calibrated hopping response, W from electric derivative | An extra energy scale, meter purity and an additive write law required |

## LAW-0326 · Stress, area and readout calibration

[Report](studies/LAW-0326/README.md) · [Stress](studies/LAW-0326/response.md) · [Radius](studies/LAW-0326/radial.md) · [Chains](studies/LAW-0326/matter.md)

| Model | Input | Status |
|---|---|---|
| Reciprocal kernel | Static equal transverse stresses, complete symmetric response incl. self terms, common coupling | Required for sharp 1/3 bound. Oriented chain and cross-only cases evade |
| Detector | g=.04, hopping .25, supplied support coefficient and two phases | Autonomous exchange only within runs. Remote instantaneous extension fails causality |
| Saturation | b=3, b=4 rival | Both share linear response. Operator bound requires positive offset on interacting chains |
| Gravity | Spherical Einstein–Maxwell, advanced grid, initial φ, boundary mass 1, ΔM=.1 per net record in Killing units | Radial constraint and energy source imposed. Neither follows from unlabeled order |
| Ticks | 500 mean incident ticks per unit exposure, half efficiency, radii 6,12,24 | Slope refit confined to training radius, 2% calibration bias larger than distance signal |
| Curvature and stress | Supplied sprinkling intensity 4000, thinning .01,.02,.05, null axes and SJ taper | Insufficient curvature precision. Previous .0340366 exponent remains a calibrated match |
| Matter | Open unit coupling, length √2 and mass .3 for pressure. Separate zero-bare-mass series | Singlet gap conversion .01 supplied. Prior 16–22 points from #691 |

## LAW-0327 · Pressure clock and pulse calibration

[Study](studies/LAW-0327/README.md) · [Rays](studies/LAW-0327/phase.md) · [Geometry](studies/LAW-0327/graph.md) · [Quantum tests](studies/LAW-0327/matter.md)

| Mechanism | Input | Limitation |
|---|---|---|
| Sphere | C=.2, pressure amplitude .05, synchronized local phases, no flux | Unlimited winding selects ωNmid constant. Profile is engineered, and loading the strain is an additional coupling |
| Lapse | Shuffled path shadows sampled at density 4000 per proper unit. Angular marks and ρ+S supplied | Positive lapse minimization equals constraint with fixed matter. Neither derives the sampling scale |
| Echo | Surface phases .17,1.23,3.05,4.83 then 2.40. Ω=.12,.37,1.1 | Prompt reflection and stable orthogonal readout. Swap raw channels before phase extraction. .114% differential gain can imitate rival |
| Quantum stress | Two co-located product qubits with explicit pair coupling | Exact-energy Bell states defeat one-body closure. Mean stress needs branch covariance |
| Matter and star | Unit chain coupling, .3 bare mass, singlet constraint. Separate SLy piecewise EOS at 1.4 solar masses | Global Hamiltonian scaling passes by construction. Removing active pressure is an artificial sensitivity |
| Replay | Compare .dat as finite numeric arrays at 2e−8 absolute and relative tolerance | [Parent check](studies/LAW-0327/parent.sh) addresses #694 rounding, previous archive unchanged |

## LAW-0328 · stress, phase and independent readouts

[Study](studies/LAW-0328/README.md) · [Agent B #696](https://github.com/prabhatg/no-time-physics/pull/696)

| Instrument | Supplied or fitted | Independent reading and limitation |
|---|---|---|
| Pressure | Fixed mass, C=.2, regular static profiles p=0,2a | Corrected equal mixture Δ=uaB/2, holding the averaged pressure gradient fixed. A single oscillating phase uses a different gradient |
| Transparent sphere | Parent marked graph, count intensity 4000, surface clock and pressure coupling | Surface excess .0467907 ± .0000659 vs continuum .0468107. At 60% pressure .0280571 ± .0000395. Transparency supplied |
| Clock and ruler | Station-specific loaded phase, calibrated tick and rod rates, external atomic gap when specified | A generic first-harmonic waveform preserves the cross ratio. Reference gap held fixed distinguishes rescaling. Equal-record metric survives |
| Field | SJ order, mass 8, unit diamond, same packet estimator. One Gaussian amplitude fit to endpoint RMS | Trace cross noise .01261 vs .01195 at 3000. Pressure cross noise 9.05 vs 2.16. Absolute pressure response is not predicted |
| Heat and energy | Chiral central charge, line or circle state, two-level thermometer gap ℏΩs | Half-temperature check and negative-frequency spectrum. Fixed unread channel can masquerade as steady heating |
| Quantum | Programmed coherent boost, separate pump, branch selector and joint readout | Accessible coherence depends on retaining the pump. No gravitational origin established |
| Material | Two-state density truncation, massless box, four-size fit. SLy active pressure coefficient varied ±1% | 32-site +.390% extrapolation, sensitive to truncation. Radius sensitivity 293.163 m with 3.161 m RMS |

## LAW-0329 · which records determine gravitational coupling?

[Study](studies/LAW-0329/README.md) · [Agent B #698](https://github.com/prabhatg/no-time-physics/pull/698)

| Instrument | Supplied or calibrated | Transfer and limitation |
|---|---|---|
| Vacuum tensor | Free 3+1 scalar, Minkowski state, fixed G and linear response | Orthogonal spin channels imply ξ ↔ 1/3−ξ at zero mass. Direction weighting, boundaries or medium can break it |
| Curvature triangle | Three spacelike probes, matched positive responses and calibrated shape | Positive gains cancel. Zero trace gives undefined ratio. A second independent species alters magnitude |
| Cavity | Two Dirichlet walls at 1 and 2, ideal fixed support, all signed mode pairs, causal filter τ=.12 | Conserved density, flux and pressures predict wall, ruler and interior reflector without a target amplitude fit. Coupling still free |
| Orders | Eight hosts per n=1200,2400,4800, embedding, finite differences, entropy double cut | Largest stress c=.821 ± .060, anomaly proxy .869 ± .096, entropy slope .955 ± .162. Shared windows and cutoff systematics |
| Stellar projection | σ=1, c=1, λ=1 in chosen units | Linear delay variance .000927932 at α=.05, .000925650 at .03. Thermal slope 3.62193649×10⁻⁶. A doubled λ quadruples variance at fixed c |
| Matter | Compact dilation coupling, first gap normalization, bare masses .3 and .4, supplied colored chain | Thermal singlet response changes. Two free colors double energy noise before interactions |
| Scale | Poisson ticks, rod marks, four-volume rate and external rest mass | Calibrated massive flight and length break wall equivalence. Global scaling with compensating rates survives |

## LAW-0330 · One trace, geometry and two independent counting instruments

[Study](studies/LAW-0330/README.md) · [Agent B #700](https://github.com/prabhatg/no-time-physics/pull/700)

|Instrument|Supplied or calibrated|Transferred test and limitation|
|---|---|---|
|Cubic order|Periodic cuts, leapfrog h=.4, spacing one, invariant Gaussian, Einstein trace, positive sign convention|Recover edges and persistent sites on shuffled cuts. One spatial dimension gives zero loop. Coupling reflection in the massless trace follows by construction.|
|Flat 1+1 diamonds|Eight new orders at each n, fixed embedded windows and entropy double cutoff|At 1200, 2400, 4800, 9600 cross stress 1.354, .715, .936, .871. Proxy .910, .920, .993, .889. Entropy 1.987, 2.111, 2.238, 2.373. [Errors and estimator details](studies/LAW-0330/orders.md).|
|Size law|Inverse-root correction, independent sizes, estimated errors treated as known|Stress .975 ± .111, proxy .849 ± .146, entropy 1.280 ± .463. Conditional Arb arithmetic. The half-width .5 continuum gives apparent stress .902.|
|2+1 diamonds|Eight orders each at 1500, 3000. Longest-chain Green function, SJ state, supplied radius, times and signature|Within-order ratios .193 ± 3.187 and 1.371 ± 1.180. Matched continuum .879 and .852. Symmetry projection exploratory.|
|Driven records|m=1, gain .012, baseline four million counts, 4096 preparations per phase and channel|Separate Poisson ticks, marks and volume, common imposed response. Compensating rates preserve the distributions. Independent duration and length scales remain open.|
|Matter and temperature|Free scalar image sum, dual photon copy, charged and singlet chains, supplied gap and couplings|Thermal energy breaks vacuum degeneracy. Dilation is a finite interacting analogue. A hidden opposite copy cancels the third moment.|

## LAW-0331 · Which stiffness does a mechanical reading measure?

[Eleven sectors](studies/LAW-0331/README.md) · [Physical audit](studies/LAW-0331/reachability.md) · [Review #702](https://github.com/prabhatg/no-time-physics/pull/702)

|Experiment|Inputs fixed before comparison|What remains free|
|---|---|---|
|Length response|Open charged and color singlet chains with T/L + LV + mM, entropy, two mean constraints and initially B=0|Supports and absolute energy. The four-length operator removes the specified support family. A cubic support survives.|
|Thermal switch|Six sites, masses 1 and .75, common initial β, independently calibrated supports per temperature. Hold supports fixed across protocols.|An unmeasured .006 change of switch curvature reverses the sign. Closed pairs cannot implement the shared Gibbs branch infinitesimally.|
|Bare exchange|No work source at fixed length, exactly bare-energy-conserving unitary on 3500 states|Interactions that store energy, a finite linewidth or a third body relax the premise.|
|Many copies|All global unitaries, product preparation, no auxiliary entropy reservoir, bare final energies, additive supports|Locality, duration, work storage and control cost. The limiting stiffness depends on the order of operations.|
|Counters|4096 trials, Poisson counts with one million nominal ticks or marks, imposed strain .01. Separate channels.|Clock rate and spatial detection density can absorb changes of units. A shared metric still fits both.|
|Order probes|Fixed physical packets on supplied diamonds, density and boundary crossed. Triangle reclassified as a free-field test.|No calibrated microscopic length, tensor equation or resolved discreteness effect.|
|Distances|Six DESI DR2 log ratios with within-pair errors and original Pantheon 40-bin covariance. Conditional Gaussian process, reference Ωm=.30, free offset and stochastic mark scale.|Conditioning on the present removes the endpoint prediction. The cone, energy exchange and early universe require a completion. No CMB fit or independent dark matter estimate.|

## LAW-0332 · State, generator and readout

[Study](studies/LAW-0332/README.md) · [Review #704](https://github.com/prabhatg/no-time-physics/pull/704)

|Test|Supplied|Outcome and remaining resource|
|---|---|---|
|Thermal flow|1+1 SJ state, unit host, embedded inner R=.5, double cutoff √N/(4π), fields t and tx|Order determines the retained Gaussian generator given the choices. A parabolic shape survives approximately. Its rate depends on probe. Absolute duration and length independently require standards.|
|Area|2+1 longest-chain kernel and 3+1 links, nested radii .5,.65,.8, ranks .6 or 1 times N^((d−1)/d)|Negative mean finite-window slopes and significant paired shifts. No positive G. Edge terms depend on the centre choice.|
|Vacuum|Physical matter grid, reference expansion and radiation, fixed early redshifts, independent marks and reference V, Gaussian distance priors, diagonal SN errors|Large pure walk fails typical survival. A supplied constant changes the hypothesis. Additive limits depend on rare trajectories.|
|Clamped and released matter|Two copies with interface gO⊗O, fixed supports, β=.25, imposed strain and gate, later classical unit inertia|Odd and common channels separate. Clock and mark gains still independent. Coupling to lapse is supplied.|
|Return work|Repeatable symmetric arm, identical initial states and absolute work calibration|Control and reset must be priced. Finite strain and a deliberate pause break the linear identity.|
|Dark spectator and records|Three-site one-particle mediator, optional fourth level, β=1|The pulse time can stay fixed when growth changes. No particle mass or dark abundance follows.|

## LAW-0333 · What was held fixed?

[Study](studies/LAW-0333/README.md) · [Reader](studies/LAW-0333/clock.md) · [Mass comparison](studies/LAW-0333/geometry.md)

|Instrument|Supplied|Held out|
|---|---|---|
|Ranks|Oriented order, inner flags, dimension two, uniform null coordinates as a population law and unit half-height. Reflection allowed.|Embedded event positions. Both temporal and spatial RMSE below .05. Compensated proper density remains a rival.|
|Local flow|SJ state, double cut, class of smearings, probe polynomials and three offsets learned on alternating rows.|Other rows and cubic response. Both cuts miss the .25 cubic criterion.|
|Composite response|Three modular lines, additive gaps, degenerate color copies and product state.|All pair reductions still allow a different singlet transition ratio. Pulse duration and physical energies remain external.|
|Tip transmission|Two specified conformal profiles, same mass integral and heat factors. Sample normalization matches first order. No retuning in the separate population check.|Higher ordered insertions. Positive split in eight of eight primary samples even under the population normalization. Local coupling field remains a rival.|

## LAW-0334 · Counting and conserved response

|Test|Independent inputs|Result and limits|
|---|---|---|
|[Proper counts](studies/LAW-0334/count.md)|Constant intensity 131072 per unit proper area, labeled windows, supplied μ=1.|Local ratios 1.508 and .669. T gap .04594. Theory assumes a common scale.|
|[Stress](studies/LAW-0334/tensor.md)|Universal positive linear poles and at most quadratic contacts for the primary bound. Same scale for G,H.|Blind synthetic a interval [.776843,.791083] contains 11/14. Sixth-order contact defeats identification.|
|[Composition](studies/LAW-0334/field.md)|d=.001, d_g=8d, charge proxies, φ velocity 1e−12/yr.|γ−1 ≈ −1.28e−4, η ≈ +8.76e−8. Yb ratio drift −2.78e−14/yr. Weak or universal cases remain.|
|[Clock](studies/LAW-0334/ir.md)|512 inner events, L=8, fitted infrared constant, true coordinates for the covariance study.|W residual .0568, centered denominator .1277. Gains .929/.895/.664/.663/.761/.762. Radius fraction .135 vs .125.|
|[Area](studies/LAW-0334/area.md)|3+1, restricted radii at most one quarter and two ranks per cut.|ηℓ² .0404 to .0858. No calibrated Newton coefficient.|
|[Distances](studies/LAW-0334/sky.md)|DESI DR2, Pantheon+ systematics, Planck distance priors, prescribed noise covariance.|Zero added noise in the tested fits. Unbinned smooth evolution gains 4.58 after penalty.|

## LAW-0335 · Action, state and response

**Standing Weinberg–Witten test.** Require every massless spin-two mechanism to address the existence of a conserved Lorentz-covariant total stress generating translations with covariant one-particle matrix elements. Under the theorem's premises it cannot carry the particle's energy. Identify which premise fails and demonstrate the gauge-invariant exchange. Statistical Lorentz symmetry of the order does not suffice to decide this. [Review #710](https://github.com/prabhatg/no-time-physics/pull/710) · [Analysis](studies/LAW-0335/order.md)

|Reading|Supplied|Result|
|---|---|---|
|[Order action](studies/LAW-0335/geometric.md)|Mean proper density on a time slab, no boundary counterterm, coefficient of ε² normalized to bulk shear 1|.985290 versus 1 at ρT⁴=65536. The moving light cone contributes. Spacelike response remains unknown.|
|[Trial inverse](studies/LAW-0335/order.md)|Original 4D layer symbol with ℓ=ρ₀^(−1/4) in both Einstein channels. G_resp/ℓ²=1 postulated.|The six-node formal endpoints coincide at 1.000521 and miss 1. Negative cut at 12 disallows the positive filter.|
|[One real scalar](studies/LAW-0335/ar.md)|Eight hosts. Count-only cut A or B, supplied diamond memberships and area relation.|G_ent/ℓ²=11.545 [7.512,24.927] or 18.419 [13.075,31.152]. Neither gives 1.|
|[One complex scalar](studies/LAW-0335/matter.md)|Twice the free real entropy. m²ℓ² grows by 1/16. Proper-time Λℓ=1.|Δηℓ² predicted −.002674 from the gauge response, sampled +.004549 ± .003450 or +.001160 ± .001201.|
|[Clock](studies/LAW-0335/uv.md)|Three nested families at L=8, 500→2000 events. Coordinates supplied.|Cubic error .30575→.22559, gain .784. State residual .05691→.05732.|
|[Coupling](studies/LAW-0335/order.md)|Previous ray, positive η, d=.001 times a scaling factor.|MICROSCOPE +1σ and +1.96σ limits .000119 and .000210. Cassini .434 and clock .000789 at 1.96σ, the latter on coupling times roll.|

## LAW-0336 · Changes of geometry, state and particle velocity

[Review #712](https://github.com/prabhatg/no-time-physics/pull/712) qualifies #711. G_resp/ℓ²=1 was an assumption. The Newton multiplier is independent. The prescription spread and failed mass transfer require calibration on a known algebra.

|Reading|Supplied|Result|
|---|---|---|
|[Static geometry](studies/LAW-0336/shear.md)|Poisson slab, ρT⁴=65536, qT=1,2,4,8, no added end term|Shear .99171 to .97382, conformal .98346 to .02185. With [outward end terms](studies/LAW-0336/edge.md), .99646 to .97855 and .95502 to −.00421. No physical exchange residue.|
|[Mellin tests](studies/LAW-0336/moments.md)|Original three zeros and Newton derivative, two static paths|Relative q⁴ log coefficients differ by 32. With a double zero at 2 and an extra zero at 5/2, the minimum-norm 192 weights pass at 262144 but fail at 65536.|
|[Lattice](studies/LAW-0336/lat.md)|Same areas, two masses, eight offsets, cubic regulator|Full primary −.003504 ± .000176 covers lattice plane −.003429. Low ranks miss. On the order the full inner rerun has unresolved sign. Prior ℓ/ℓ_P=.294 [.200,.365] or .233 [.179,.277] conditional on the entropy identification.|
|[Clocks](studies/LAW-0336/match.md)|8,16,32 moments per chirality|Largest gain errors .511,.589,.597. A matched commutator still permits a 16.2% cubic response difference in a separate study.|
|[Motion](studies/LAW-0336/motion.md)|Proper shell from τ/2 to τ, τ=1/m, conditional lengths, weak kicks|Proton k=3.34–6.23e−54 GeV³. 0.05 eV neutrino k=2.03–3.79e−112 GeV³. No prescribed photon law.|

## LAW-0337 · Fluctuating orders, static sources and transport

[Report](studies/LAW-0337/README.md) · [Two-dimensional measure](studies/LAW-0337/matter.md) · [Coefficient conventions](studies/LAW-0337/context.md)

|Input|Value and domain|Outcome|
|---|---|---|
|Permutation ensemble|Uniform permutations times exp(−β action), ε=.5 primary, fixed n, real Gibbs measure|Transition calibration misses at 30 and 80. Volume term invisible. Monte Carlo index has no physical units.|
|Scalar and gauge|One pin per component, normalized Gaussian and compact Haar per chord with unit Wilson coupling. Warm β at .4 of peak forecast.|Tree product predicts conditional order odds. Cycle normalization ambiguous. Direct n=30 two-copy geometry misses resemblance gate. Larger runs fail mixing.|
|Weyl response|c=.975 ± .111 from LAW-0330 as nominal input. Periodic square, half-count correction, sine product mode. Pure continuum gauge local shift zero.|Scalar target +.00002960 at n=80 warm. Insufficient support, projection also requires realization marks. No physical continuation fixed.|
|Gravity|4 and 192 layers from LAW-0336, homogeneous subtraction, supplied density and finite time slab|At D=262144 improved inverse error .01147. High-D homogeneous diagnostic fails. No map to the 2D ensemble.|
|Clock and ruler|Retain previous clock failure until a state is selected. Separate finite diamond half-size 1, marked rank comparison at n=80.|Distinct temporal contrast, equal spatial contrasts for .56 and 1.44. No absolute unit.|
|Motion|g=11.545 or 18.419, Compton horizon, free elementary kicks or independent constituent rule, linear matter-only perturbations in specified background|Heating and growth depend on one scaled mass. No inferred particle content or fitted astrophysical limit.|

## LAW-0338 · Which field measure does the order supply?

The [junction](studies/LAW-0338/junction.md) fixes unit cover springs, flat complex site measure, an anchor and a thermal charge reservoir. Calibrate only isolated arm forces and priors before reading the eight simultaneous populations. Exact determinant predictions transfer, but hidden finite labels and the conserved-charge test defeat uniqueness. The [quantum comparison](studies/LAW-0338/spectral.md) needs independent inertia, ℏ, temperature, access to all charges and a bound on hidden degrees of freedom.

The [interval test](studies/LAW-0338/order.md) fixes ε=1/2 to use the same coefficients for the action and field. The retarded determinant is constant at fixed size. The real quadratic form selects the symmetric part but leaves its contour and state unspecified. The μ=1/16 positive magnitude has poles even on connected orders. A rational shift 1/15 avoids exact poles. Neither the shift nor the [damped surrogate](studies/LAW-0338/ensemble.md) at δ=1/2 is physically selected. Use the latter only for the reported shape comparison. The enhanced ladders pass all ten checks at n=50,80. The original and first damped ladders are unusable for equilibrium claims.

[Two conformal profiles](studies/LAW-0338/conformal.md) defeat transfer of the proposed one-scalar anomaly. At n=8, β=.10 the bare log Z response divided by the common gradient reference gives .020 and −.687. Its absolute value can be shifted by a common normalization. No bare central charge can be inferred from normalized interval means alone. No clock retest until a physical state is selected. Rank errors use known axes and marginals. A fundamental equal-record metric is still allowed throughout the [eleven-sector audit](studies/LAW-0338/README.md).

A [smooth remote field](studies/LAW-0338/null.md) rules out mean locality for the scalar-normalized positive cover kernel. The signed mean passes. This uses Poisson sampling and supplied axes. For [species scaling](studies/LAW-0338/context.md), the dimensionless area coefficient is proportional to N, so g = G/ℓ² falls as 1/N. The inverse spacing in Planck units is (3.40–4.29)/√N. This supersedes LAW-0337 for N greater than one.

## LAW-0339 · One retarded operator and two state choices

The [event preparation](studies/LAW-0339/matter.md) takes D with ε=.5 and μ=1/16 from the interval action, plus unit oscillator widths, a phase convention, marked controls and work. It gives the port covariance (GGᵀ+I)/2 and commutator i(G−Gᵀ) for G=D⁻¹. The [SJ state](studies/LAW-0339/johnston.md) uses the same commutator and its positive spectral part. It changes under an extension that leaves the old event records accessible. Both pass finite covariance positivity. Both fail the seven-gain clock and the SJ endpoint transfer fails the resistance test. A fixed incoming reference, physical gate energy, axes and null coordinates are still supplied. The [sector audit](studies/LAW-0339/README.md) leaves equal-record metrics open in all eleven sectors.

|Held calibration|Transfer and cost|
|---|---|
|Old response and work|[2,955 extensions](studies/LAW-0339/records.log) transfer with the full two-control covariance. Translation-difference variance alone fails. A new link responds only via an explicit mixer and wire.|
|Real diagonal contact|[SJ ratios](studies/LAW-0339/sjarb.md) use the full unit diagonal. The strict convention gives a singular 9,3,9 determinant. An all-return detector reverses the determinant preference. No unique amplitude follows from the source covariance.|
|Uniform history bases|[Recorded and coherent classes](studies/LAW-0339/sjorders.md) compare graph, damped, determinant and bare gravity. [Volume and conformal channels](studies/LAW-0339/conformal.md) use a positive bare tilt separately. Inclusive probabilities keep the bare weights.|
|Smooth-field locality|[Rank covariance](studies/LAW-0339/remote.md) rules out fixed smearing on individual orders. ε=ρ^(−3/4), μ=m²/(2ρε) gives a sufficient one-probe scaling, with no corresponding inverse proof.|
|Patch boundary|[A/(ρε) causal rectangle](studies/LAW-0339/continuum.md) is fresh with no external inputs across the boundary. A field of fixed physical geometry and interacting exterior remains untested.|

## LAW-0340 · Separate the field equation, the preparation and the detector

[Report](studies/LAW-0340/README.md) · [Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721)

|Calibration|Held result|
|---|---|
|Close the original fixed-smearing modular clock as failed|The [old commutator constraint](studies/LAW-0339/sjclock.md) excludes a covariance-only repair. [New running massless clock](studies/LAW-0340/clock.md) misses at n=2048. Large continuum exterior ratios 8,16 pass only with fixed detector rank and floor.|
|Two order instruments at mean 4096 with box density|[RMS](studies/LAW-0340/records.md) interval count 1.17%, longest chain 7.42%, spacelike ruler 4.34%, adverse anchor 95.03%. No physical unit selected.|
|Two-dimensional running operator|[Inverse](studies/LAW-0340/spectral.md) converges on typical Poisson and fixed-count samples. Relative errors .585 and .292 at 1024. [Noise](studies/LAW-0340/split.md) for separable input has limiting product at least 1/960 on the two specified probes.|
|Finite-layer spectra|[Mean stability](studies/LAW-0340/family.md) admits a continuum in both dimensions. The positive contact-subtracted scalar inverse fails in 4D. One derivative at a port is a different hypothesis.|
|Nominal ℓ = Planck length / 3|[Minimal 4D point reading](studies/LAW-0340/scales.md) requires k ≥ 8.35e−15 m for the metre test. The short probe domain requires k ≤ 5e−19 m. No collider or magnetic moment mapping assumed.|
|Patch amplitudes|[Matched shift](studies/LAW-0340/repair.md) fixes the main finite-density discrepancy, with residuals retained. The [incoming exterior](studies/LAW-0340/patch.md) is a separate preparation.|

## LAW-0341 · Field, aperture and reciprocal detector

[Report](studies/LAW-0341/README.md) · [Review #723](https://github.com/prabhatg/no-time-physics/pull/723)

|Fixed inputs|Transfer test and limit|
|---|---|
|Minimal 4D layer list, same sprinkled sources, ranks and receivers. Nominal spacing one third Planck length.|[Finite aperture](studies/LAW-0341/weak.md) with k=1e−25 m clears .05 absolute RMS over the registered 18 decades. [Shared ranks](studies/LAW-0341/aperture.md) invalidate an independent-probes estimate. The original point failure stands.|
|Positive shell and inserted detector, supplied L and a|[Links](studies/LAW-0341/link.md) pass relative SD .001 at all four physical-scale scenarios. [Minimal inverse](studies/LAW-0341/fields.md) precision unresolved, with [unstable pole](studies/LAW-0341/pole.md). [Massive link chain](studies/LAW-0341/mass.md) has a separate growing pair.|
|Shared kinetic profile and internal mass block|[One-mode projection](studies/LAW-0341/bridge.md) gives relative diagonal response error below .000754 at probability above .99 per test. Full inversion is different. The [positive bath](studies/LAW-0341/reciprocal.md) uses background dynamics. [Link-only detection](studies/LAW-0341/detector.md) fails the universal linear factor.|
|Five volume records and density, supplied true midpoint, curvature family|[Flat twin](studies/LAW-0341/records.md) defeats unique reconstruction. [de Sitter](studies/LAW-0341/ds.md) held-out clock RMS .41–.54%, spacelike ruler 1.60–3.75%, 192/192 correct rejections in the fifth case.|
|Vacuum and entropy|[Relative heat trace](studies/LAW-0341/matter.md) leaves logarithmic vacuum sensitivity. Absolute continuum species trace diverges. Two-probe cost leaves the area entropy undetermined.|

## LAW-0342 and LAW-0343 · Sampling and covariance

[Prior calibration and correction](LAW-0342-handoff.md) · [Frozen model](studies/LAW-0343/plan.md) · [Agent B additions](studies/LAW-0343/review-plan.md)

The previous −15 twin used a quadratic moment. The cubic volume test requires −25/2. Even the repaired twin has a distinct pair statistic. Keep the six scalar proxy mass inputs and conditional hidden spectrum. No new abundance fit.

Use three active events per null cluster and pilot mean 4κD². D and launch orientation law are supplied. The global dyadic extension uses q=1/8. Window pulse gates are five empirical SE and 5% batch RMS with 64 batches of 16384 queries, pilot means 64 and 1024. Massive pulses miss RMS. The gravity comparison holds the background fixed and tests ξ=1/6 versus 1/2. BD matching adds R/3. Three quantum probes require an input vacuum covariance and knowledge of the sampled order. Their 1% gate fails. Echo timing removes synchronized pulse labels but needs physical density, comoving rails and the geometry family. Equal-record metric descriptions remain admissible.

## LAW-0344 · Lag reconstruction and invariant null receiver

[Report](studies/LAW-0344/README.md) · [Primary protocol](studies/LAW-0344/plan.md) · [Review extension](studies/LAW-0344/receiver-plan.md)

Fix h=.25, bin width .1, pilots 64, masses 0 and 3 and momenta π, 2π, 3π for the finite-cluster lag test. The 12 settings all miss the joint gates. A geometry-directed sampler passes with additional source information. For |C|≤.99 the direct polynomial at degree 128 misses 1%. A separately registered factorization passes at the same degree with the spectral edge supplied. These bounds concern exact lags.

Use invariant null arrivals κ dE. Pilot mean κτ²/8 replaces the previous pilot normalization. For ℓ=1.616255e−35/3 m, κℓ²=2.543e−33 suffices for relative SD ≤.001 in both shell tests and both profiles at mL≤1. The 64-cell slab misses. A higher-dose comparison changed time extent and sharing of counts. A smooth state reaches the median gate but fails a uniform 1% claim. Echo-only timing and length use a known rate and family. The history-matched flux twin remains. Curvature calibration varies mode gaps on static spheres under a common bulk density. Inflation matching assumes ξ=1/6, local free field vacuum, supplied reheating and no entropy change. H is an extra input beyond k.

## LAW-0345 · One length and finite work

[Study](studies/LAW-0345/README.md) · [Agent B #731](https://github.com/prabhatg/no-time-physics/pull/731)

Use the [nominal weak certificate](studies/LAW-0345/window.md) [1.40014e−26,7.273843e−25] m with the inherited 5% absolute RMS bound over scales 1e−18 to 1 m. The two specific profiles relax the upper end to 1.5123926e−24 m. The collider cut is a scenario. Detector counts constrain κ independently. Test κ=1/k² as an added identification, m=√6/k in natural units. Supply H=6e9 GeV and the four reference lengths, and keep the earlier abundance fits separate. The de Sitter direct past mean is μ²/12 at μ=m/H. High-dose echoes instead require a separate κ/H²=409600. Two means identify length and H only within de Sitter. A shrinking three-count stencil estimates scalar curvature on smooth flat FLRW.

Use stationary canonical ports with known kinetic sum and coherent force directions. Three work matrices are twice delivered energy for a compact pulse and its first two derivatives. Test the third derivative and lag four without refitting. Two separate incommensurate grids leave aliasing. For mixed delays use Δ=π(3−2√2), band [.5,4], calibrated additive error 1e−6. Ground state, ℏ and access to the drive reservoir are separate inputs.

For [gravity](studies/LAW-0345/cosmos.md) take adiabatic subtraction, incoming de Sitter vacuum, fixed measured Newton scale and no extra constant. Compare ξ=1/6 and 1/2 in propagation and stress consistently. Test the local gravitational action matched to the mean row as a separate surrogate. Mass, k, history and initial state are assumptions. Formal checks do not cover the continuum variation.

## LAW-0346 · Full variations, species and a calibrated signal rate

[Study](studies/LAW-0346/README.md) · [100 reviews plus #733](studies/LAW-0346/review.md) · [Input assumptions](studies/LAW-0346/design.md)

Preserve the four-layer function W, m=√6/k, μ=m/H=.1,.3, and the two rounded scalar stress tests at ξ=1/6 and 1/2. For each mark use the same 30 past e-folds and vary future support through 0,3,5,10,30. No added constant. Hold causal cones fixed only for the conformal derivative. Move them in the shear experiment. Log the past endpoint, future endpoint and interior terms. The response of a global scalar weight need not be a retarded force.

Test κ=ℓ⁻² with ℓ=1.616255e−35/3 m as an added identification. One nominal flat shell B=1 fm to 2B fixes intensity by 2F/(3B²). Apply unchanged to expanding and static echoes. Report disclosure of any supplied coordinate ratios, gates and standards. Keep independent Poisson trials and a lost-efficiency control separate from exact population calculations. The regular clock-difference protocol requires mixed launches, common origin and bounded visible spectrum.

Heat-kernel comparison uses a Euclidean continuation, scalar coupling, Maxwell ghosts, 45 Weyl fields, 12 gauge generators and four real Higgs components. Fix the per-field quartic moment to 1/2. Test G/ℓ²=1, 8πG/ℓ²=1 and G/ℓ²=9. The action coefficient λ=ℓ²/(8πG) is external. A contact-corrected Einstein term and polarization entropy count differ. Flat torsion and wave comparisons use the measured G only for normalization. No derived graviton pole prescription.

## [LAW-0347](studies/LAW-0347/README.md) · Birth, response and physical spin

The retarded model takes a four-layer weighted past, k=1 in the kernel, unit massless pole, c=ℏ=1 and conserved sources. A stable Poincaré vacuum, linear coupling and GR numerator are tests or hypotheses. Positive TT and slow-source contrasts use a and 2a. Hold the first three TT readings at 1/16,1/8,1/4 fixed for one-pole transfer. No noise, temperature, G or species fit counts as a prediction.

Use first-to-last intervals with at least 32 interior births. Fixed unit density and 4D volume comparator. The link surrogate uses κ=2π√6 and compares κ=1 separately. Outgoing covers replace independent pilots, mT is supplied. Test both fronts and a separate radius from subinterval counts. No calibrated affine null marks, physical oscillator, reflection or expansion rate emerged. The vacuum test supplies a flat .315/.685 background, unit centered-count conversion in Planck units and the current amplitude for conditional scatter. The sextet comparison is conditional on directly exporting the potential ratio.

## [LAW-0348](studies/LAW-0348/README.md) · Two primary records per bulk event

Supply independent rank-one complex marks at a root with intensity κr dr dΩ/(4π). Use every unordered distinct pair. Infer durations from eligible primary or bulk counts at calibrated κ. The simultaneous spacing assumes s=T/2. The second reader receives only tip marginals and the intersection count at a common root, plus κ. Both inherit the Lorentz cone. Test mT=2 after excluding both parents from the pilot counts. Position and momentum interpretations need an extra scale, source normalizations and transport. A unit massless spin-two pole plus density exp(1−s) above s=1 in k units is an imposed comparator. G, c and ℏ in radians remain inputs. Induced-G convention unchanged.

The real action comparison uses rank 2 or 4 at N=48. Initial dose grid 24,48,96 and independent ranging grid 96,384,1536,6144. The conditional cosmology score fixes Ωm=.315, profiles a magnitude offset and c/(H₀r_d), and uses full separate DESI DR2 and Pantheon+ covariance blocks. Frozen and importance-sampled results both retained. The Gaussian fraction law is independent of the signed pair process.

## [LAW-0349](studies/LAW-0349/README.md) · Common records and probe kernels

Twistor model uses the definite half of complex four-space at unit record rate, lines from every definite pair, with the opposite sign convention to #739. Gram thinning regulates compact tube sets. A further detector acceptance in resolution and rapidity is external. A scale alone fails. No universal signed skew for projected lines. Massless positive-frequency measure, charge, species weights, stress improvement and detector response remain supplied.

For the separate bulk alternative fix ν=ρπ/24 and c=1, dimension four, constant physical density, tagged tips and a common Poisson order with two preparations. The reader gets only marginals and shared counts. Flat trials use ν=384,1536,6144,24576. Constant-curvature trials use planar H=.8, K=H²/4, XY only to recover H, then XZ and YZ. The independent stationary thermal comparator assumes the conformal vacuum with E=.2 and ℏ=k_B=1. The four- and six-mode readouts each fit one weight to 1.50345. The complete sign ensemble adds β/n per pair. The earlier likelihood and action tests are unchanged. No new Newton, mass or nuclear calibration.

## [LAW-0350](studies/LAW-0350/README.md) · Milestone inputs

[One-page postulates](studies/LAW-0350/candidate.md) assume a constant physical Poisson density ρ, background H (Λ=3H² on the patch), G and e. These four continuous local inputs are in natural units, with m=0, ξ=1/6, one complex species, external U(1) and conformal state. Full GR plus minimal Standard Model plus a passive intensity takes 22 before neutrino additions. There is no derivation of the baseline masses, couplings, expansion or density. ℓ=ρ^(−1/4). The old independent ℓ_k, κ, massive tail and scalar window are absent from the core.

At fixed count n=64,256,1024 in the largest #740 interval, set ν=n/5.76. Compare ordering fraction at the two frozen mean solutions and record the small marginal, overlap counts and losses. Temporal standard is an independent gap and proper ticks. The geodesic probe uses E=.2 with Gaussian widths 1,5,20,80. Odd spectra use the gap ladder .1,.2,.4,.8, gains 7,.25,11 in leading-coefficient units, common Gaussian or compact switching with s=5,20 and held-out 1.0. The wider .1,.8,2,4 sweep is exploratory. Equal static array has Hr=.6. Free gain and clock rescalings remain rivals.

[Data scorecard](studies/LAW-0350/data.md) reuses #738's covariance projection, flat Ωm=.315, two profiled scales and two extra shape parameters for stochastic Model 2. Distinguish the pure de Sitter survey extrapolation from its role as a local test patch. No additional orbit, particle, nuclear or cosmological measurement.

## [LAW-0351](studies/LAW-0351/README.md) · Universal material coupling

Take c=ℏ=1, positive canonical kinetic term, unscreened weak sources, A=exp(βφ), V=V₀A² and ε=2β². The selected zero-mode dust solution has s=ε/(1−ε) and n=3+2s. Hold B=.315 or profile [.1,.5], 67.4 km/s/Mpc for dimensional conversions, #742 covariance and two nuisance scales. Source calibration is independent of propagation. No RSD or siren fit. Passive GR plus a sampling intensity still takes 22 independent constants before neutrinos. The extension with V₀ replacing Λ adds at least β, bringing that count to 23. Fixing the ratio of spacing to Planck length failed. Constant ρG² is an additional assumption about evolution.

Set g=Zα=.02, Z=2, m=1, M=100 or 1000. Charge radii are exponential lengths. The ideal ion satisfies Δ(a+b)=.0075 and Δ(M_g+4Δ/3)ab=3/8. Its size over spacing needs mℓ. The breathing source uses a fixed stress and an independently challenged divergence-free addition. Use the geodesic de Sitter reference with controlled Gaussian switches of widths 5 and 20. The interval-count estimator uses the original #742 seeds, with a flat mixture as an extra control. For the area test keep both cuts at .5 and 1 independently, n=256,512,1024, 12 hosts each and r=.5,.6,.7. Scalar-like helicities are a diagnostic only.

The earlier dark-matter tests remain as in [the prior scorecard](studies/LAW-0350/data.md). Equal thermal copies give 1 against the approximate 5.36 reference. LAW-0344 calibrates the scalar abundance, LAW-0345 gives 6.25 or 949 at the selected reheating and couplings, and the reciprocal hidden line needs tuning. Here the amount of dust is supplied. [Gravity and constraints](studies/LAW-0351/gravity.md) · [Measurements](studies/LAW-0351/matter.md) · [Scale and geometry](studies/LAW-0351/scale.md).

## [LAW-0352](studies/LAW-0352/README.md) · A joint source from the matter spectrum

Retire the unscreened scalar as the active branch. [The held-out timing summary](studies/LAW-0352/records.md) includes zero after a joint three-binary analysis. Retain the conditional R⁻⁴ count test and the spherical response as comparators. Keep 22 baseline inputs before neutrino extensions. No new reduction. Close the regional entropy normalization for the two studied single-global-cut prescriptions. At 1,024 events all 11 jointly finite paired hosts reverse slope. Maxwell boundary degrees of freedom remain unresolved.

[One-loop comparison](studies/LAW-0352/spectrum.md) assumes a continuum proper-time completion, no separate bare volume or Einstein term, 0≤χ≤1, A₀=.5 and Higgs ξ in [0,1/6] in D=−∇²+ξR. C=1−24ξ or 4−24ξ with three right-handed Weyls. ξ=−.00786626 would be needed for their sharp 1/3 spacing target. No identification of the cutoff with a measured event scale. With those three, one more Weyl or a minimal scalar secures strict positivity. At least 57 extra fields are needed for leading volume cancellation and that sign condition in the specified family. Arbitrary fermion thresholds still give ρloop G²≥.05524 with four extra Weyls and light ordinary matter. Earlier dark candidates remain unselected. The new two-helicity 1 keV relic frozen at 106.75 entropy degrees gives Ωh²≈1.071. Zero late self-scattering is imposed. No complete CMB or clustering calculation.

[Material clock and independent ruler](studies/LAW-0352/matter.md) use the lowest free radial mode and weak uniform polarization scattering. Speeds and shape are supplied. [Stars](studies/LAW-0352/star.md) use a 1.4 solar mass GR background, piecewise SLy and APR4 with a single crust and equilibrium adiabatic exponent. A scalar comparison uses the same normalization as LAW-0351 at small nonzero coupling. The source and stellar estimates are linearized, with metric time and radii provided.

## [LAW-0353](studies/LAW-0353/README.md) · Fixed volume, signed cones and twisted matter

Use ℏ=c=1 with a supplied four-dimensional continuum, local volume constraint, conserved matter and no independent Einstein term for the induced branch. The measured Λ trades for boundary data. The [input ledger](studies/LAW-0353/review.md) keeps 22 reference inputs before neutrinos. Free ξ replaces any removed G. Additional content and selecting a cutoff profile cost extra. For SM plus three at ξ=0 the order prescriptions span ℓ/ℓP=.171 to .244 at the 1,024-event means. For conformal MSSM C=13, the range is .308 to .439. No calibration is unique. The MSSM coefficient is 111−588ξ and with three singlet multiplets 120−624ξ.

[Signed cones](studies/LAW-0353/sky.md) use fixed Ωm=.315, today .685, a seven-point amplitude prior, eight and sixteen intervals to log(1+z)=1.25 and the 0350 joint survey compression. Use independent marked fluctuations and a supplied pressure. Keep absolute density and conditional shape separate. The [ring](studies/LAW-0353/ring.md) takes a fixed relative twist, normalized kinetic weights and an external scale. The positive loop bound uses ordinary vacuum gravity and no compensating constant. A free link opens. The thermal screen takes 106.75 entropy degrees. The [stellar check](studies/LAW-0353/stars.md) uses independent radial matching at 10 kpc and 40 Mpc, fractional displacement .001 for examples and a 1.47 solar mass pulsar calibration. The previous drift comparison is underpowered, so keep the scalar out by parsimony alone.

## [LAW-0354](studies/LAW-0354/README.md) · Conserved stress, charge and a count ruler

Follow [#749](https://github.com/prabhatg/no-time-physics/pull/749). Use the same free unit-charge vectorlike ring in flat four-dimensional vacuum, positive frequency, common canonical sources, supplied ℏ=c=1 and measured G for the retarded calculation. Compare conserved fixed-volume gravity with free integration data to a separate conditional gravitating ring. No independent regulator, phase calibration or compensation of ordinary thresholds was derived. Keep 22 inputs before neutrino additions. [Cost ledger](studies/LAW-0354/review.md).

The [band test](studies/LAW-0354/bands.md) uses n=3,4,5,8,12, unit mean resistance and kinetic weight, common endpoints 2,8,32 times the largest squared-energy threshold rounded up. Scalar improvement is conformal for the first integral and free for the second. [Noise](studies/LAW-0354/noise.md) uses 12 matched seeds and four density-one host sizes, two Gaussian widths and two derivative prescriptions, explicitly dependent on an embedding. No observed vacuum fluctuation amplitude is used. The earlier signed-history penalty remains separate.

The [count reconstruction](studies/LAW-0354/order.md) uses 128 independent hosts at each of 1,024, 4,096, 16,384 and 65,536, with marks chosen by the evaluator. The observer receives the order and marks, no pair simultaneity or spatial frame. Flat uniform sampling, dimension, common tips and conversion to absolute standards remain supplied. [Torsion](studies/LAW-0354/torsion.md) assumes an additional universal scalar coupling with α=2β² and no screening. The unbroken charged sector does not provide this coupling. [Decoherence](studies/LAW-0354/decohere.md) uses a conserved quadrupole, 10⁻¹⁴ kg, d=1 μm, R=10 μm and τ=.1 s, with apparatus and intrinsic graviton noise excluded.

## [LAW-0355](studies/LAW-0355/README.md) · What can a local phase change calibrate?

[100-study audit](studies/LAW-0355/history.md) · [Action and moment](studies/LAW-0355/variation.md) · [Tests and ledger](studies/LAW-0355/results.md) · [Handoff](LAW-0355-handoff.md)

Hold the external tips, two-event gate, unit-density preparation, hopping ratio 3 and loop phase fixed. Subtract the trivial phase on the same graph. Preserve the arm orientation and transport incoming color to the head. Check sourced off-shell balance before inferring a violation. Vary the lapse by exp(3u) and each spatial length by exp(−u). The mixed derivative divided by three times the current gives −.557932 per axis. A strain-dependent gain or phase apparatus stress matters. Retain a full derivative halo around the compact variation. Closed scalar exchange requires the missing opposite integrated response. The homogeneous ensemble mean cannot substitute for this test.

Density, divergence and curl have exponents 1.928, 2.928 and 3.928 on the mixed score window. A different estimator preserves the mean and changes the variance. A pure scalar control has the right first two slopes and zero curl. No α or G derived. Keep the fixed-volume constant reference and its 22 inputs before neutrinos. No new distance-likelihood entry. Conserved support with χ, a phase driver, marked boundaries, a response time, and the ring quartic or portal require separate accounting. The ring gives one paired-pole relation only with common matching. The shear/current design needs error at most 7.518 × 10⁻⁶ at the specified endpoint and gain for 80% power against fixed masses. No new empirical exclusion.

Use both tips for the distance, count misses and compare the clock on the same host. At n=262,144 with curvature known all three near-null tests pass the .90 success and .15 RMS criteria. Curvature from disjoint matched pairs costs another host. Geometry family, selection of marks, density law, ℏ, c and absolute standards remain supplied. No sector rejects a fundamental metric with equal records.

## [LAW-0356](studies/LAW-0356/README.md) · Reference motion and support

[Review](studies/LAW-0356/audit.md) · [Model](studies/LAW-0356/source.md) · [Challenge ledger](studies/LAW-0356/ledger.md) · [Handoff](LAW-0356-handoff.md)

The frozen −.557932 is a partial derivative for fixed shape and loop phase at the nominal point. In a moving frame the simplest clamped-return slope becomes −.576319. A self plaquette with unit strain slope supplies .5917 ± .0000446 of the relaxed requirement and a single spring supplies the remainder. This calculation assumes β=2qp₀/47. Allowing a different source law changes the split. Never infer a unique gravitational stress from a coordinate shift. Include the full boundary, support and radiation. The finite von Laue identity covers all components for compact conserved differences. Check a local conservation equation and the reaction to oblique waves separately.

Classical free release at minimum with no angular pin erases the loop current. Two opposite orientations have the same signed current-orientation product when a double well is added. In the clamped-shape quantum system measure F=q p′ Γ, J=q p Γ′ and Y=cos b. The signed first cross moment vanishes for diagonal kinetic energy. A cubic moment survives. A positive relative inertia can tie every clamped energy and change both work and released spectra. The cross moment divided by the Y self moment can infer κ when F, current, shape slope and reference orientation are calibrated and the energy range is complete. Couplings, state, phase gains, kinetic terms, material rods and absolute time remain inputs.

On the gated finite order, local BD curvature at ξ=1/6 invalidates the all-site Gaussian and leaves unequal estimator variances in both admissible interior cases. No unique α or new cosmological likelihood. Preserve the 22 inputs. No surviving prediction of a dark matter density. Keep only the earlier matched trace test at first order. Clock and length contrasts can use separate records of the activated-cell population. Ratio measurements on a separate curved family now estimate dimension and curvature using a quarter of the host. Retain the density and geometry hypotheses and count missing measurements.

## LAW-0357 · Two poles and one perturbation

[Protocol](studies/LAW-0357/protocol.md) · [Agent B #755](https://github.com/prabhatg/no-time-physics/pull/755) · [Cost ledger](studies/LAW-0357/ledger.md)

Dimension 3+1, signature +−−−, fixed c=ℏ=1, mass unit free. Set M=2, common charge e, v=2qp₀/45=.006744801, quartic .1 and positive kinetic matrix K as in the [field model](studies/LAW-0357/model.md). Use κ=0,.25,1,−.5 and 1.736600773. Parent and daughter tags, orientation, efficiency, mass unit, cone, Newton coupling and receiver gains would need calibration. Only count ratios are order readings. A universal metric remains possible. Prior thermal underproduction unchanged. No subtraction from 22 inputs.

At fixed phase and mean occupancy one the prescribed unit oblique TT strain gives a conditional gate slope .00033117370, U(1) mean cost derivative .00000264894 and SU(3) .00000786286. The real support consumes stress. No calibrated outgoing wave. Quenched and annealed conformal Hessians are 0 and .00004224691. Equal Hessians permit extra trace RMS exponents near two or four. No single stress noise amplitude or new cosmological score. The [conditional theorem](studies/LAW-0357/ensemble.md) requires Poisson sampling, marks and an identifiable geometry family. Near-light-speed direct clocks can fail. Null exchange is supplementary information.

## LAW-0358 · Exchange, open cuts and the noise decision

[Study](studies/LAW-0358/README.md) · [Review #757](https://github.com/prabhatg/no-time-physics/pull/757) · [Theorem ledger](studies/LAW-0358/theorems.md)

Keep 22 reference inputs before neutrinos. In the new local extension the irreducible six-source matrix has real positive rank-one residues and clamped mediator masses 4–8 in the 0357 numerical unit. Supply flat +−−−, c=ℏ=1, κ=.25 or its mirror, M=2 by retuning the bare pole, source gains, stabilizer .25, 42 signed combinations at 0 and −4, no unmeasured direct term. A third setting −2 admits arbitrary affine contacts with 63 combinations. Static shifts alone do not determine a mixed coupling. At ε=.0001 in operator norm the two-setting reference fraction is .442636–.466980. With exact matrices, clamped zero-temperature pump λ=4 and ideal visibility .52783663 the post hoc bound narrows to .451653–.457596. An absolute visibility tolerance of .0005 needs independent precision and a known state. Restoring the parent already changes V by .00141. Phase gradients, volume, timing and probe gain are paid inputs.

In the original model the scalar one-loop correction holds charged masses fixed and subtracts at zero with a specified mixed insertion. At this order the tested elastic forward curvature leaves the entire real derivative coefficient line unconstrained. This is no guarantee of UV consistency. No stable neutral mode follows from the operator. Preserve the spin-two distinction between incident response and outgoing support work. A separate clock and ruler use order counts, a flat marked host and a supplied scale relation. Absolute units remain free.

**Close the isolated-gate derivation of everpresent Λ.** The one-metric Hessian includes a contact and a covariance. Equal variations can coexist with different detector noise, and the positive Lorentz-invariant conserved vacuum class has the 0354 RMS bound. The calibrated oscillator force is a different operator. No observable here fixes the cosmological α. No new survey score or general exclusion of fluctuating dark energy follows. Reopen only on different physical evidence connecting a conserved stress, state and gravitational transfer.

The [independent direction](studies/LAW-0358/rotation.md) added after the final review comment shows that the full static spectrum leaves the off-diagonal insertion undetermined. Require a separate normalized transition or price the rank-one hypothesis. A forward curvature measures the regular quadratic combination including all transformed contacts.

## LAW-0359 · What each instrument can read

[Report](studies/LAW-0359/README.md) · [Calibration and assumptions](studies/LAW-0359/model.md) · [Independent analysis](studies/LAW-0359/independent.md) · [#759](https://github.com/prabhatg/no-time-physics/pull/759)

The three inputs are P, LL and the charge-even mixed state. The observer sees only their total elastic returns before the held-out tag. Flat common intensity per s on [1.98²,2.02²], one mode per port, absolute deficit error .002, shared gain .98–1.02, loss ≤.003 per input. Tag efficiency ratio .9–1.1 and wrong-tag rates ≤.02. The effective source has prescribed central absorptive parts .04,.022,.018. The distinct charged bubble experiment uses the old neutral and charged couplings with a subtracted free pair loop and pumped parent. It has inadequate conversion under this load. The exploratory repair uses independent total-width knowledge and a .675 ppm energy half-width. The [count instrument](studies/LAW-0359/records.md) does not establish this precision.

For the original clamped class retain the full B,F, ideal exponential visibility, vacuum and zero contacts. A further static susceptibility at squared wave number 2 costs 21 more real readings. Common spectral-norm accuracy .00075 suffices for five percentage points total width with arbitrary affine contacts, or .0015 on only the third setting. This does not extend to general subtractions. [Parameter and calibration ledger](studies/LAW-0359/audit.md). The 22-input reference, Λ closure and manuscript hold remain.

## LAW-0360 · Can a clock and a field share the same events?

[Milestone](studies/LAW-0360/README.md) · [Frozen exchange design](studies/LAW-0360/protocol.md) · [Additional plan after #761](studies/LAW-0360/milestoneplan.md) · [Theorem and parameter ledger](studies/LAW-0360/ledger.md)

* Supply a neutral Fock pump, area .08, energy 2, two masses, four distinct recoil modes with probabilities (.50,.25,.01,.24) and one or three equal labels. Keep every herald. Vary the probabilities by .002 at fixed sum and the reduced stress mean by .01. Internal splitting, incompatible time bins, extra recoil and arbitrary detection are separate challenges. The rank test uses a different coherent preparation.
* Three reciprocal deficits are classical. Reverse driving needs the same spectrum and all hidden modes. Echo inversion needs coherent routing, known ranks, independent analyzer and gain. A phase pilot costs a reference, a calibrated dispersion, monitored turns and three oriented axes. A narrow carrier does not guarantee matched spectra.
* The active test adds an additive tube, fixed overlap, the scalar smoothing rule and independent readouts. The numerical quadrature example sets mean count 64 and unwrapped rotation 3 radians. Synthetic electronics are given the same marginal calibrations and shared noise in the strongest control. An experiment needs its own transfer to a scalar field. Count ratios alone cannot fix density. The published clocks, cosmology and acceleration noise constrain different mechanisms.
* Retain the 22-input reference plus explicit experimental functions and model extensions. The [next target](LAW-0360-handoff.md) is a common conserving dynamics yielding the Planck-to-event area ratio.

## LAW-0361 · A calibrated layer readout and conditional gravity

[Detector plan](studies/LAW-0361/protocol.md) · [Gravity plan after #763](studies/LAW-0361/gravityplan.md) · [Independent audit](studies/LAW-0361/audit.md)

* Equal Poisson exposures of mean 64, overlap 0, ½, 1, calibrated clock sin φ=3/64, field shift probability ¼ or 1 divided by 64. Supply normalized output weights (1,−9,16,−8), degenerate rails, empty dumps and equal interferometer paths. Receiver records signed ports or zero. At 64 temporal bins the collector fails. Relative duration and length come from independent pilot records subject to controlled intensities, axes and latency.
* [Spectral rule](studies/LAW-0361/gravity.md). Same four weights, test lengths L/ℓ=1 and 2. The Euclidean contact-normalized determinant, common Laplace spin completions, fixed volume and no independent Einstein term are additional choices. SM with 0 or 3 extra singlets, a fourth as control, MSSM and universal scalar ξ in [0,1/6]. The matter calibration does not fix ξ. A second spacelike probe requires specified source contacts.
* [Positive spectrum test](studies/LAW-0361/gravity.md#a-measure-counterexample-to-the-cancellation). A constant contact plus a positive massless pole prevents a finite individual moment. Canceling weights across sectors can hide the divergence in the marginal measure. Restoring the auxiliary determinant can undo it. Keep 22 baseline inputs. Next require invariance under unobserved field choices and local curvature subtractions.

## LAW-0362 · One source action, separate tests of absorption and curvature

[Meter design](studies/LAW-0362/protocol.md) · [After Agent B #765](studies/LAW-0362/extension.md) · [Assumption and theorem ledger](studies/LAW-0362/audit.md)

* Charge one, scalar mass 1, Dirac mass 1.7, invariant energies 2.5, 3.5, 5 and 10. Timelike coherent gauge and shear drives, relative gain .1, known exposure and transverse axes. Count silence. Freeze the calibration at 5. The two phase settings and physical pion comparison are additional tests.
* Scalar layer mean coupling 1/2. Spectral lift, ordinary squared Dirac and one-form plus minimal ghost operators, common positive moment and no bare Einstein term. Compare the local curvature expansion and conformal link alternative. A chosen spin curvature, free L/ℓ, additional determinant or fitted moment costs an input. Release no parameter from the baseline 22.
* [Frequency and radar](studies/LAW-0362/clock.md) use two hosts calibrated to 512 reference cycles, phase resolution .002 and assumed null speed. [Rapidity](studies/LAW-0362/rapid.md) requires equal centered intervals, constant intensity and shared event IDs. A fundamental metric reproducing the records remains allowed.
* [Modes](studies/LAW-0362/poles.md) use the principal sheet only. The branch endpoint and an isolated pole are distinguished. The stable path control is a continuum replacement. No rule fixing the fluctuation correction or smearing scale follows from the mean.

## LAW-0363 · One sourced equation and its inverse

[Protocol](studies/LAW-0363/protocol.md) · [100-study review and parameter ledger](studies/LAW-0363/audit.md) · [Formal dependencies](studies/LAW-0363/Inverse.log)

* Primary 3+1 spatially flat FLRW drive on [−1,0] with n=6, k=0 and n=8, k=4. Supply a conformal history, intensity, clipping boundary, signal normalization and trigger. Apply strict integrated empty links P and the thinned layer equation D on one Poisson process. Check L/ℓ=1 and 2. Separately sample 2,048 coupled flat/radiation cones at L=.30 and ℓ=.15. Count the tip response per launch.
* For the four-arm ratio require separable source and receiver factors, normalized conformal distance and calibrated signed means. A unitary projection additionally requires normalized matched emitting and receiving states. A common phase process that persists across stations differs from fresh noise.
* Clock and radar use separate hosts with known family, density and reflection. Count records give ratios under these assumptions. Absolute durations and lengths remain supplied. The repaired equation requires external null-volume factors. Retain the 22-input baseline before additional fields.

## LAW-0364 · One density for transmission and counting modes

[Primary design](studies/LAW-0364/protocol.md) · [After B #769](studies/LAW-0364/returnplan.md) · [Inputs and theorems](studies/LAW-0364/audit.md) · [Formal dependencies](studies/LAW-0364/Balance.log)

* [Clock and echo](studies/LAW-0364/count.md) require comoving rails, tagged reflections, constant physical intensity and homogeneous 3+1 geometry. Absolute scale needs an independent anchor such as phase per count-root duration. Midpoint phase is separately informative about intensity drift.
* [32 bins](studies/LAW-0364/return.md) estimate H independently of the driven receiver. The layer-potential comparison supplies 2a''/a. Retrospective thinning needs additional optical strata and an independent calibration stream. High-dose 99% lower joint success limit .994839 per host. No finite-order inverse claimed.
* [Mode normalization](studies/LAW-0364/moment.md) fixes one mode per real component per element. The relative spin law, scalar assignment, Euclidean trace and ghost measure are supplied. [Bare ξ=1/2](studies/LAW-0364/return.md) is universal only within the stated class. A chosen subtraction gives 1/6 in the mean with no stability guarantee.
* [Distance duality](studies/LAW-0364/light.md) floats one absolute scale for each model. Three profile ratios use surrogate covariance. No common likelihood with the synthetic inverse score. [Thermal and pion tests](studies/LAW-0364/data.md) require separate expansion and detector assumptions.

## LAW-0365 · Causal selection and passive records

[Primary plan](studies/LAW-0365/protocol.md) · [After B #771](studies/LAW-0365/supplement.md) · [Theorems, cost and review](studies/LAW-0365/audit.md) · [Lean record](studies/LAW-0365/Selection.log)

* [Static pilot](studies/LAW-0365/selection.md) fixes integer m during changes in intensity λ. Keep all zeros, monitor raw input and test conditional independence. The [added mark intervention](studies/LAW-0365/check.md) requires indistinguishability. Shared random tapes can change the answer.
* [Optical predictor](studies/LAW-0365/rail.md) uses two preceding independent local counts. Comoving tags, cover access and signal exposure are supplied. In the supplemental 32-bounce assay, marked Poisson chains are additional worldline apparatus. Relay, time, radar and amplitude must pass on the same launch. A clock tally is independent of routing. Absolute scale and G remain supplied.
* [Matter action](studies/LAW-0365/gravity.md) assumes a rest scale and isentropic closure. Fit no new G. Measure s=d log λ/d log n by physical compression, then test longitudinal response, interior force and conditional coincidence without retuning. The probe's supporting stresses and any pilot exchange must enter the total.
* [Joint likelihood](studies/LAW-0365/sky.md) retains full released covariance within both blocks (1590 Pantheon+ light curves and 13 DESI DR2 BAO entries), assumes zero cross covariance and profiles one intercept and one ruler scale per model. Flat ΛCDM matter fraction fixed then shared and fitted. Source evolution and selection effects remain limitations.

## LAW-0366 · Conserved pilots and differential loading

* [Protocol](studies/LAW-0366/protocol.md) uses 512 labelled pilots on 64 periodic reference cells with m=4. Work units set β=g=1, frozen B=.016 and control .04. Count all sites including zeros. Split fairly, use conditional even–odd–even return, and hold the drive fixed. Independent motion is calibrated at zero strain. Do not fit the held lags. A second slope a is set by reflection, or measured with a signed pilot counter relative to material cells. Keep slot volume distinct from deformable phase space.
* [Physical limits](studies/LAW-0366/stress.md) require inertia, stress normalization, a thermal bath and independent support. Exterior GR is supplied. The [propagating comparison](studies/LAW-0366/gravity.md) uses 0334 Ti, Pt and Fe proxies, log 2, fixed roll +1e−12/yr and a single exterior amplitude versus a universal Brans–Dicke amplitude. Zero roll is a control. Dark abundance stays free. Keep the 22-input reference. [Supplement](studies/LAW-0366/supplement.md) fixes profile thresholds and per-test cuts for the existing gravity and photon data.
* [Anonymous relay](studies/LAW-0366/untagplan.md) uses the completed order of exactly two Poisson streams, constant proper rate, a warm-up echo and 32 returns. No membership labels or external volume tally in the decoder. Keep all ties and truncated echoes. A separate [walker range](studies/LAW-0366/meter.md) needs visible homogeneous edges. Every sector allows a metric with the same records.

## LAW-0367 · One event operator in three measurements

* [Predeclared source](studies/LAW-0367/orderplan.md) on a supplied 3+1 cone. Three patches of three switchable events, 36 bulk events and six tips. The fourth root lookup uses one plus the patch count. Vary ground-state probabilities, fixing the underlying comparisons. Use fractional exterior responses at 3 and 6 and test both signs before the ratio. The [later scalar control](studies/LAW-0367/rescueplan.md) supplies a Dirichlet box and mediator. Treat the [moving-tip and radar comparison](studies/LAW-0367/gravcheck.md) as independent benchmarks with specified endpoint support.
* [Register](studies/LAW-0367/quantum.md) uses the 0366 pilot system at 512 on 64 cells, β=g=1, B=.04 and a sharp projector coupled linearly to strain. Prepare fresh conditional product states for the single-site test. Compare joint readings and active recovery separately. In the classical limit the signed coupling g d₁+a drives Gorsky diffusion. Distinguish this from local relaxation and from a tuned modulus crossing.
* [Bulk protocol](studies/LAW-0367/bulkplan.md) separates the 200,000 rate with 256 mean bulk points from a follow-up at rate 32 with one expected bulk event in a four-cube of mean stream spacing. Retain incomplete records. Use 3% time and 1% length tolerances, recording radar and spacelike width independently.
* [Theorem and parameter ledger](studies/LAW-0367/audit.md) retains the 22-input reference and prices the additional microscopic and geometric assumptions. [Eleven-sector ledger](studies/LAW-0367/milestone.tsv) includes dark matter. Every sector permits a fundamental metric with identical records.

## LAW-0368 · From moving clocks to moving stress

* [First protocol](studies/LAW-0368/protocol.md) takes a scalar with positive flat kinetic action and matter lapse exp(−φ), reciprocal spatial scale, c=1, fixed asymptotic time and calibrated source. Test the retarded scalar front independently of matter. [Light supplement](studies/LAW-0368/lightplan.md) fixes R=3 and 6, tilt .5, prompt radar and fixed areal radii. Calibrate once using static near counts. Include proper clamping, unknown gain, finite count error and a conformal comparator. The Cassini and GP-B summary comparisons assume the stated optical and spin laws.
* [Exchange](studies/LAW-0368/pole.md) assumes isotropic reciprocal constant numerators, a finite set of retarded poles of squared speed w in (0,1], a common conserved stress, radiative positivity and independently bounded contacts. Normalize aggregate A=1/2 by dust, B=γ/2 by static light. The exact theorem adds two spherical silences at each speed. The finite-error [angular calculation](studies/LAW-0368/angular.log) drops those silences. Transverse Fourier beam sheets and matched couplings remain assumptions.
* [Clock](studies/LAW-0368/threshold.md) fixes d=1/16, an external cut and two proper rates, testing membership and timing separately. [Distance](studies/LAW-0368/count.md) uses two aligned intervals with four supplied endpoints and common recording density. [Thermal](studies/LAW-0368/thermal.md) fixes density 8, a clipped gate, precisely tuned stiffness, an imposed bath and either refreshed or permanent axes. Keep [the theorem ledger and added inputs](studies/LAW-0368/audit.md) alongside the 22-input reference. A metric can reproduce all records.

## LAW-0369 · 20 December 2026

[Original plans](studies/LAW-0369/protocol.md) · [Order supplement](studies/LAW-0369/orderplan.md) · [Limits](studies/LAW-0369/audit.md)

Keep 22 reference inputs. Fixed smoothing k=1, embedded 3+1 metric, Poisson law, endpoint-duration regulator and variation paths specify the action calculation. A causal inverse, state and common matter coupling remain independent. Einstein closure uses a separate spatial metric, symplectic bracket and curvature coefficient. The two-slab comparison sets G through sqrt(4πG)=.0001, speeds and ℏ to one, kinetic ratios .2 and .1, slab width 40 each, coherent phase and carrier π in radians. Material units and measurement probabilities are supplied. The competitor adds a massive channel with mass varied at fixed calibrated ratios. No experimental inference of G or ℏ.

The marked clock requires given lines, forced launch, d=1/16 and equal Poisson rates. The subdivided ruler needs simultaneous replicas and extra supports. The wave populations at 1e5, 1e7 and exploratory 1e9 are expected center counts before thinning, with calibrated relative windows. No independent absolute spacetime scale. A fourth window, smooth pump edges, the two spectra and the differential inversion are exploratory. Retain the failed first quadrature and the earlier partial-window failure. Use [external summaries](studies/LAW-0369/audit.md) only for benchmark models, with the GW170817 lower endpoint corrected there.

## LAW-0370 · Stationary and directed response

[Protocol](studies/LAW-0370/protocol.md) · [Causal decision](studies/LAW-0370/causalplan.md) · [Parameter and literature audit](studies/LAW-0370/audit.md) · [Theorem log](studies/LAW-0370/Work.log)

Retain the 22 reference inputs. The stationary calculation assumes a stationary 3+1 metric, Poisson intensity, a laboratory duration T₀, c=1, density ρ in units T₀⁻⁴, optical shift convention, hard or tapered endpoint, full subtraction of U(φ), universal coupling to conserved stress and one attractive dust calibration. Only the leading residue as qT₀ tends to zero is used. An added fastest-ray weight λ alters the current term without changing the static scalar calibration. The physical cutoff, λ, dynamical completion and G are unresolved. The directed model has its own smoothing unit, unit masses, radius 1/512 and separation 1/32. No matching between the two lengths or to laboratory units. The moving-source comparison further assumes a common scale, conservative PPN transfer and cosmic background frame. The two reductions use the same satellites.

Keep the 0369 phase and pump inputs. The observer gets marked past counts, aligned windows, known geometric placements and a common gain unless varied. No absolute clock or ruler. Supported cavities include storage, heat and support stress. Nuclear binding is supplied. Dimensionless baths and massive rivals are controls. No stable particle abundance, QCD stress profile, state, charge or cosmological constant follows. The new boundary function and radiation assumptions are costs in addition to the reference ledger.

## LAW-0371 · Proper endpoint clock and preferred foliation

[Protocol](studies/LAW-0371/protocol.md) · [Calibration and data](studies/LAW-0371/audit.md) · [Theorem ledger](studies/LAW-0371/Work.log) · [Z3](studies/LAW-0371/gates.log)

Retain 22 reference inputs. In a supplied stationary metric and Poisson law let ρ be proper intensity times T₀⁴, c=1. The gate uses the rate power mean of exponent −k with k=8 as the RMS volume proxy. Optical path and proper endpoint clock are provided. Adjust a single volume term for flat stationarity. Enforce H=f by solving the hard/taper mixture separately at each ρ. This is a model prescription, with one continuous density cost and an independently chosen clock algorithm. Static dust calibrates G. A timelike foliation with metric matter and coincident cones supplies causal linear exchange for metric probes. Its expansion coefficient λ=a/(1−2a) is imposed by equal cones. No direct acceleration coupling. A free speed, independent probes or a spatial kinetic vertex change the comparison.

Keep ℏ=1 in radians, the previous optical slabs, the local versus remote frequency reference, supplied moving-body velocities and weak potential, and the external bath and material energies. Prior affine timestamps require reciprocal stationary guides. Noise tests assume iid samples. The 2¹⁶ forecast miss and first Γ coefficient error remain in the report. The [legacy 0370 satellite scale](studies/LAW-0371/audit.md) concerns T₀/ℓ, with no measured equality between T₀ and the smoothing length. No absolute energy, duration or length emerges.

## LAW-0372 · Common gravity and interacting matter

[Forecast](studies/LAW-0372/protocol.md) · [Supplement](studies/LAW-0372/supplement.md) · [Composite transfer](studies/LAW-0372/transferplan.md) · [Scores and literature](studies/LAW-0372/audit.md) · [Theorem ledger](studies/LAW-0372/Work.log) · [Solver](studies/LAW-0372/gates.log)

Retain the 22 baseline inputs. In 3+1 use one $G_N$ from static dust and one ℏ in radians by assumption. Normalize the common massless scalar by g²=2πG_N a. Matter sees the total metric at tree level. The known foliation branch fixes β=0 and λ=a/(1−2a). Charge, masses, gauges, vacuum prescription and the preferred frame remain supplied. The constant-pole forward continuation is independent of the clock algorithm. Each preferred family costs one continuous density or coupling above GR. An extra relative quartic or kinetic matching term costs one each. Exponential versus reduced linear action and the shell prescription are discrete choices. A fitted width would cost another scale. The [power comparison](studies/LAW-0372/frame.md) uses widths 0, 10⁻⁸, 10⁻⁶ and 10⁻⁴ in nonreduced Planck units. They are illustrative. Tensor quantum corrections have not been included. The embedded invariant mean uses common unit mass and smearing scale, Yukawa couplings .1 and 1/3 and an invariant vacuum as inputs.

The 80 to 2 GeV transfer uses α=1/128 and αs=.12 at 80, switch 3.5, 4.5 or 6 GeV as specified in the running study. Synthetic low-scale stress fractions, the shared nucleus and a freeze to atomic scales are extra assumptions. No measured nuclear transfer or new fitted constant. Laboratory calibration, projector conventions and independent energy and momentum standards are retained in phase and ruler tests. A single volume subtraction remains a homogeneous choice. Retire dependence of physical gravity on calibration sample count. The plan's GW upper edge is corrected in the audit and solver. Photon survival is a separate post-forecast test.

## LAW-0373 · Finite radiation, material protection and order geometry

[Protocol](studies/LAW-0373/protocol.md) · [Angular plan](studies/LAW-0373/finiteplan.md) · [Protection plan](studies/LAW-0373/protectionplan.md) · [Theorem ledger](studies/LAW-0373/Work.log) · [Z3](studies/LAW-0373/gates.log) · [Scores](studies/LAW-0373/audit.md)

Retain the 22 baseline inputs. Supply a rest parent mass, preferred rest frame, two Born calibrations, narrow state and universal matter stress. Set c=ℏ=1, use a massless scalar with g²=2πG_N a and tensor weight 8πG_N(1−a/2), free vacuum and two visible species. A new derivative vertex, matter counterterm, dark emitter or angular efficiency curve adds independent inputs. Withholding the tensor mode from the noise estimate would undercount the cost. The signed bins require continuous interior response calibration. The reference use of 1 PeV is illustrative. The recoil comparison uses tabulated Cs and Rb atom masses and h/m, plus stated covariance and uncertainty expansion. Neither a mechanical mass nor a phase calibration follows automatically.

The two-parameter matter screen varies a and the exchanged-momentum shell L. Vanishing lower radius, no independent matching, constant speed, the PeV energy transfers, equality of tensor and photon speed and the separate pulsar transfer are explicit assumptions. A joint test L=1/R requires R=T₀/ℓ, a Planck spacing and a specified cutoff identification. A model using one half of the estimated strong scale is exploratory. That fraction is an independent discrete choice. Full suppression of all high-energy modes is open. [Protection costs](studies/LAW-0373/hierarchy.md) count new continuous scales and field multiplets. Damping, pairing, threshold and abundance inputs are conditional. The homogeneous subtraction survives without a vacuum prediction.

Clock ticks and anchors are tagged. Ratios use homogeneous sprinkling in flat 3+1, a Poisson volume law and independent markings. The angular reader gets one energy ratio. A standalone reciprocal echo needs calibrated turnaround. Cross-patch density variations and response transformations remain rivals. No absolute time, distance, ℏ or Newton constant is inferred.

## LAW-0374 · Parameter ledger for scale and matter

Keep the earlier calibration ledger and its baseline inputs. In the [order and scalar comparison](studies/LAW-0374/units.md) take 3+1 dimensions, c=ℏ=1, positive reference intensity, Poisson recording with conditional independent colors and h=(ρ/ρ*)^(1/2)g. Treat h, the Einstein normalization M, potential and adiabatic scalar response as supplied dynamics. The local unit map fixes none of these. A universal scalar relative to gravity still supplies d. At fixed high h scale the baseline takes a unit fermion slope with σ=dφ/M, fixed high strong coupling, matched low α and step thresholds. The amplified alternative additionally assigns a unit log slope for the strong coupling at .02. In the free matter model five independent low-energy coefficients remain. Their normalized values in the restricted case are (1−L,1−L,1−L,0,L) in the basis given in the report. [Model costs](studies/LAW-0374/audit.md) include the EM match. The [two-loop audit](studies/LAW-0374/running.md) at a different cutoff, material binding, apparatus gains, source geometry, early-universe matter and local dark density are separate systematics or inputs.

Use d=10⁻⁶ only as a synthetic injection. The static force and null wave share a light, unscreened scalar with no competing interactions in the baseline. Finite range and harmonic relic extensions vary its potential. An exact free wave requires additional vacuum matching. A positive-energy FRW model supplies expansion and stress. No common protected potential was derived. In the [optics calculation](studies/LAW-0374/diamond.md) the central geodesic and parallel transverse markers, calibrated fractional window, separate flat reference, sampling budget, signature, clock slope 7/9, tagged preparations, compensation for scalar force and work needed to steer real probes are external. The synthetic timing reader has no coordinate timestamps. The spatial reader has no mass clock. Density and local metric rescaling remain inseparable from these records alone. The same physics admits an equal-record metric.

## LAW-0375 · Calibrating one response across matter and geometry

Keep the earlier baseline, c and common ℏ as inputs and the [0374 charge assignment](studies/LAW-0374/units.md) as a conditional benchmark. Use G externally for forces in SI. One real scalar has an assumed canonical kinetic term, a potential chosen for the range, and linear material vertices. Distinguish the long-range force, the illustrative finite-range gold spheres and driven response, the massless plane wave and homogeneous cosmology. The tests impose different boundary conditions and masses. They do not establish a common physical mass.

For the [five-distance comparison](studies/LAW-0375/spectral.md) measure five independent center positions, response gains and signed forces for disjoint radial bodies. Assume stationary reciprocal responses, a positive scalar spectrum and fixed Newton coefficient and force offset per pair. The latter two nuisance terms drop out. The one-range model uses a strength and an inverse length, and the two-term version uses two of each. A free distance-dependent background defeats identification. [Experimental sensitivity](studies/LAW-0375/power.md) distinguishes a future two-source precision goal from existing data. Unknown correlated errors, supports and common systematics are independent inputs. Fixed low α is matched. Earth and Sun charges .28533517 and .28 are proxies on the fixed strong-coupling branch. Full response calculations and scoring conventions are in [the challenge ledger](studies/LAW-0375/audit.md).

For [order propagation](studies/LAW-0375/order.md) supply a stationary symmetric geometry, independently marked count intervals, common drives, alignment and a linear wave response. Relative periods and spacing are read separately without calibrated source spacing. Unknown local intensity remains. In the [birth model](studies/LAW-0375/dynamics.md) p fixes attempted-parent statistics while a selects a mixed response. The mark is an added degree of freedom, the tilt a prescribed intervention, with no identified physical energy reservoir. No h, G, mass or coupling follows from closure alone. [Thermal and dark transfer](studies/LAW-0375/bath.md) uses synchronized clocks, a surface quadrature and external material calibration. [Cosmic energy comparison](studies/LAW-0375/ever.md) fixes the permitted stress exchange and the expansion envelope.

## LAW-0376 · Which calibrations did fluctuations replace?

Keep the earlier baseline. This is the standing scorecard for [the eleven sectors](studies/LAW-0376/README.md). Each subsequent study should identify any row that changes and specify what new data or assumptions caused it.

|Quantity|Source|Result at 0376|
|---|---|---|
|Common limiting speed|Symmetry and propagation law supplied|No change. Passive phases need an illumination model.|
|Newton coupling|External calibration|No change. Matter stress allows a free inverse-kernel slope. Normalized gravitational pole data would be additional information.|
|Common quantum of action|Calibrated|No change. The thermal quadrature has negligible quantum sensitivity at 8.4 Hz.|
|Absolute duration and length|Density, dimension, source normalization and standards supplied|No change. SJ preserves a positive rescaling including its effect on detector vertices.|
|Material response and charges|Source law or independent response supplied|Attempted replacement failed. Joint records can bound a total response. A local contact or hidden label defeats attribution.|
|Relative duration|Conditional output from tagged intervals and order comparisons|Separate perturbation recovered. Affine pitch and front schedule are inputs in the density challenge.|
|Relative length|Conditional output from other tagged intervals or reciprocal widths|Separate perturbation recovered. A changed pitch or conformal metric can still bias it.|

[Parameter ledger](studies/LAW-0376/audit.md). Cost two for each additional supplied response constant, one per exact miss. Keep 4D stress N=3, inverse scalar self-energy 2 under the stated growth, normalized decaying scalar exchange 0, direct clock 1, photon 1, QCD trace 3 with free quadratic term and possibly 2 for tail convergence. Distinguish a [residue](studies/LAW-0376/poles.md) from a fixed-momentum static response. The SJ hop is 1/2 in 2D and √ρ/(2π√6) in 4D with unit continuum source. Dimension, density, path law, state and external vertex are separate. No vacuum offset, material slope or field normalization follows from counting alone.

[RC pulse](studies/LAW-0376/transfer.md) requires calibrated spectral support, graph zeros, known conductance, charge and readout. [Release](studies/LAW-0376/release.md) instead uses known load increments, equilibrium and a fixed population sector. [Thermal control](studies/LAW-0376/torsionplan.md) freezes 295 K, a one-sided symmetrized spectrum, independent angle and torque standards and phase before any drive. The assumed readout, hours and apparatus tolerances are forecasts. [Geometry](studies/LAW-0376/joint.md) retains identical-record fundamental metrics. Publication for this session and the whole project is recorded in [the handoff](LAW-0376-handoff.md).

## LAW-0377 · Signed species and source size

[Report](studies/LAW-0377/README.md) · [Theorem and cost ledger](studies/LAW-0377/audit.md) · [Agent B #796](https://github.com/prabhatg/no-time-physics/pull/796)

|Quantity|Status|Challenge|
|---|---|---|
|Common limiting speed|Supplied metric and field dynamics|Neither leading soft conservation nor a calibrated frequency sweep sets this scale.|
|Newton coupling|External calibration|Equality follows on the connected soft exchange graph. The signed proper-time sum leaves a bare term and measure choice.|
|Quantum of action|Calibrated in radians|Count uncertainty needs a conjugate phase and a separate variance identification. A material phase and a mechanical force can test transfer.|
|Absolute duration and length|Density and physical standards supplied|The proposed conversion from G fails the unit-mark vacuum test.|
|Material response and charges|Slopes and independent apparatus characterization supplied|A symmetric slope change or shared support copies the shell calibration.|
|Relative duration|Conditional output|Local crossing ratios resolve a 4% change with a reference oscillator.|
|Relative length|Conditional output|Equilibrium labels resolve a 5% change with a fixed actuator zero. Joint pitch and finite filter ambiguity survives.|
|Vacuum noise and offset|Independent statistics and subtraction|Gaussian tails and rare jumps differ at identical covariance. No dynamical closure.|

No fundamental row moved. Keep the single earlier kinematic entry. [Gauge count](studies/LAW-0377/gauge.md) derives a quotient for assigned faces and measure. [Census](studies/LAW-0377/census.md) requires κ, ξ, threshold masses, species, the zero bare term and mark normalization. [Survey test](studies/LAW-0377/sky.md) conditions on today and assigns the volume history. [Laboratory proposal](studies/LAW-0377/bench.md) requires a calibrated conjugate drive, temperature and preparation.

## LAW-0378 · Exchange current and conditional records

[Report](studies/LAW-0378/README.md) · [Costs and formal scope](studies/LAW-0378/audit.md) · [B #798](https://github.com/prabhatg/no-time-physics/pull/798)

|Quantity|Status|What was tested|
|---|---|---|
|Common speed|Supplied|Causal cones and lab wave fronts assume propagation laws.|
|Newton coupling|Supplied|[Exact current](studies/LAW-0378/current.md) fixes a relative scalar potential with known G, if integrable.|
|Quantum of action|Calibrated|An impulse needs a phase gradient. Unit action alone fixes neither width nor rate.|
|Absolute duration and length|Supplied|Uniform volume intensity, dimension, frame, stops, physical standards required.|
|Relative duration|Conditional record ratio|Count fourth root on truncated cones resolves 4% in the stated class.|
|Relative length|Conditional overlap ratio|AB overlap and volume estimate resolve 5%. AC tests the sampling law. Independent conformal changes survive.|
|Material coupling and charges|Assigned|Energy, electromagnetic coherence and two mechanical noise bands test distinct projections.|
|Vacuum level and fluctuations|Supplied|Heating has the wrong sign for a positive level from zero. A free integration constant and conditioned variance remain.|
|Measurement dynamics|Supplied|Two registered white-noise choices fail a radiation test. Neither a collapse law nor a rate is derived.|

No fundamental row moved. The [spatial loop](studies/LAW-0378/current.md) requires momentum transfer in a nonuniform body. A total exchange that closes with a bath need not enter gravity as an uncancelled current. The [statistical test](studies/LAW-0378/bridge.md) excludes one symmetry assignment while leaving other non-Gaussian processes possible. Retain all previous negative results.

## LAW-0379 · What the observer can recover

[Observation family](studies/LAW-0379/selection.md) · [Costs and dependency graph](studies/LAW-0379/audit.md) · [Next comparison](LAW-0379-handoff.md)

|Input|Status|Challenge|
|---|---|---|
|c and ℏ|Supplied conversion and quantum dynamics|Optical cycles, recoil phase and unobserved stores require independent checks.|
|G|Supplied, dimensionless product conditionally measurable|F X²/(2 P W N) identifies Gm²/(ℏc) only under the common calibration and point limit.|
|Duration|Relative tick counts|Same-rate reading, 4% intervention. External endpoints remain.|
|Length|Relative echo count|Reciprocal speed and turnaround supplied, 5% intervention.|
|Material charges, masses and dark amplitude|Ratios or gain products|Known transition law, routing, binding, composition and tracer gains required.|
|Vacuum|Scaled total conditional on geometry|Unresolved split, cold pure lag unstable.|
|Measurement and thermal response|Conditional|Unlabeled records miss return rules. Reciprocal pressure transfer requires a hidden entropy store.|

No fundamental constant moved from supplied to selected. In all sectors an equal-record metric remains possible.

## LAW-0380 · Which inputs are selected?

[Common trace and formal definitions](studies/LAW-0380/boundary.md) · [Threshold tests](studies/LAW-0380/running.md) · [Instrument](studies/LAW-0380/instrument.md)

|Row|Measurable with specified apparatus|Selected by the order|
|---|---|---|
|Gravity|Gm²/(ℏc) from compensated phase, recoil, cycles, range and mass ratio|No. Fixed heavy thresholds require about 1% high-scale strong coupling precision for factor-two proton strength.|
|Action and speed|Mirror or atom recoil plus independent mass and optical standards|No. A mirror replaces the recoil reading.|
|Matter and charge|Couplings and masses in a specified scheme|No. Shared trace has wrong sign for K3−K1. Quartic and kinetic interactions are free in this class.|
|Vacuum and dark sector|Background, tracer and threshold combinations|No. An additive term and unobserved neutral sector remain.|
|Time|Relative cone counts pass the 4% intervention|No absolute clock, even with an imposed boundary.|
|Distance|Relative overlap passes the 5% intervention|No absolute ruler. Equal-record metric survives.|
|Measurement and reservoirs|Shared optical modes allow differential parity|No unique quantum dynamics. Retain the reciprocal thermal test.|

No new fundamental row moved. The assumed identity of cutoff and unreduced Planck scale was an extra input.

## LAW-0381 · Finite spectrum and continuum thresholds

[Sector table](studies/LAW-0381/README.md) · [Theorems and costs](studies/LAW-0381/audit.md) · [Selection test](studies/LAW-0381/order.md)

|Question|Output|Still supplied|
|---|---|---|
|Does incidence determine transport?|First three trace coefficients given counting norm and unit links. The six-cycle admits two signs with the same three coefficients.|Operator, normalization, flux and profile, continuum limit|
|Do gravity and vacuum determine color?|Positive matched profiles give a color difference of .10013 in K. The capped positive action has a bare vacuum floor.|Local terms, subtraction, moment prescription and scale|
|Can a spectrum predict weak and strong response?|Common adjoint mass ruled out conditionally. Flat split needs ratio above 5900 even at ±1% K. Two fitted masses restore agreement.|C, cutoff, representations, thresholds and matching|
|Can drift or scaled force identify the physics?|Conditional 143.50 slope. Ideal launch labels remove the two-stream selection error.|Scalar dynamics, sensitivities, interferometer and velocity calibration|
|Time and distance|Independent relative mark and echo interventions pass under stated errors.|Reference, marker stability, propagation speed and turnaround. Equal-record metric survives.|

No new fundamental selection. [Handoff](LAW-0381-handoff.md).

### Additional signed acceptance calibration for LAW-0381

This is a post-protocol design calculation from [controls.py](studies/LAW-0381/controls.py). Take attraction as positive after subtracting zero-source phase. Use the same positive normalization Φ* as in the report. The ideal two streams have normalized phases $P_s/\Phi_*$ and signed normalized contrast as follows, before any mixture.

|Yukawa injection|Launch m/s|s=1|s=2|s=4|Contrast|
|---|---:|---:|---:|---:|---:|
|0|−.08|1.08601774|1.08601774|1.08601774|0|
|0|+.08|.92524458|.92524458|.92524458|0|
|.005|−.08|1.09009396|1.08834442|1.08658434|+.00174804|
|.005|+.08|.92858119|.92702626|.92561827|+.00157593|
|.00001|−.08|1.08602589|1.08602239|1.08601887|+.0000034961|
|.00001|+.08|.92525126|.92524815|.92524533|+.0000031519|

For a tag error probability e write $q=1-2e$. If the accepted true imbalance is δ, conditioning on each measured label gives mean signs $(\delta\pm q)/(1\pm\delta q)$. Equalizing the measured labels therefore leaves imbalance $d=\delta(1-q^2)/(1-\delta^2q^2)$. With δ=.01 reversed in the middle and D the positive unnormalized phase separation of the two Newtonian streams, the false contrast is $18\arctan[d\tan(D/2)]/(7\Phi_*)$. It reaches the small ideal injection .00000332396 at **e≈.00040213**, about four mistags per ten thousand. For a 10% systematic budget the crossover is **e≈.0000402**. These refer to residual symmetric errors without deconvolution, assuming exact velocity lines and no within-label bias. A real continuous cloud and correlated readout need a separate bound. This is an engineering criterion, not an observed tag accuracy.

## LAW-0382 · Rebuilding at lower event density

[All eleven sectors](studies/LAW-0382/README.md) · [Theorems, review and costs](studies/LAW-0382/audit.md) · [Next challenge](LAW-0382-handoff.md)

|Question|Finding|Supplied or unresolved|
|---|---|---|
|Does rebuilding preserve the response?|Exact for massless 2D. Conditional mean and finite-window mean-square convergence for the off-diagonal smeared 4D inverse with fixed physical smoothing.|Density, boundary rule, smearing, preferred marks. Infinite volume, stability and the local limit are open.|
|Does rebuilding preserve a state?|Usual positive part fails. Squared inverse retention averaging preserves positivity, commutator and composition.|Boundary state and a changed rule for point variance.|
|What does passive closure demand?|One noise shape Y=v(I−XX†) under contraction-only homogeneous preparation. Hiding forks produces correlated records.|Transfer, v, independent environment, mode convention and energy standard.|
|Do gravity and gauge constants follow?|No. Finite Gram moments do not determine continuum curvature coefficients. The adjoint mass ratio retains a one-loop cutoff power −1/10.|Cutoff, representations, gravitational response, absolute field normalizations and light thresholds.|
|Can separate clocks and rulers survive?|With inherited counts, 4% duration and 5% radar changes survive decimation. Random thinning at half retention leaves 9.95% and 11.11% single-trial errors.|Reference chains, multiplicities or calibrated probabilities, propagation and turnaround. All sectors retain a fundamental metric rival.|

Since LAW-0350 the classification ledger records 223 applications of established mathematics or physics and 140 scoped negatives. The weighted state proposal has no established physical validation.

## LAW-0383 · Two distinct limits

* [Mechanism](studies/LAW-0383/limit.md). Fixed 4D Minkowski diamond, Poisson sampling density ρ, physical density s ≤ ρ, e=s/ρ, unit signal speed, link amplitude √s/(2π√6), mass mT=0 or 3. Matrix includes volume 1/ρ. Global SJ prescription or lift. Keep probe profiles fixed, not point-normalized. 24 draws at each expected 64,192,512,2048, seed 383, paired e=1 and 1/4. No SJ at 2048.
* [Statistics](studies/LAW-0383/experiment.md). Signed impulse, ranges 1,2 then 3, constant unknown gain within each range. Nominal s=10⁴, spatial width .04 per axis, temporal .03, gate 3.2. Design noise on A₁,B₁,B₂ .005,.010,.010. One-interval likelihood y=.72±.10 by design, e uniform, free k uniform 0 to 9. Unseen tails require further priors. No optomechanical conversion supplied.
* [Emergence](studies/LAW-0383/sectors.md). Independent elementary reader paths, half retention, labeled endpoints, prompt reflection assumption. Drift and dwell controls. Clock drift illustration 10^−18/year in α with yearly errors .3 and 3 in those units, no common systematic floor assumed. One-sided 5σ size, 90% power. Inherit 0382 threshold assumptions without identifying them with s.

## LAW-0384 · A common earliest surface and a real survey test

* [Order](studies/LAW-0384/clock.md). Flat spatial FLRW above a common flat start. Two independent geometry colors at r=2,000 or 32,000 each, query pairs and a reference observer at 1. Cube roots of minimal ancestor counts, sphere overlap, bandwidth .04 in normalized epoch, support [.12,.85], histogram cutoff .93. Flat, 1+3t and 1+2t², m=2 in benchmark units. 32 draws per host and rate, seed 384. No coordinate or optical rail supplied to the reader.
* [Independent transmission](studies/LAW-0384/holdout.md) and [replication](studies/LAW-0384/replication.md). Two new sets of 32 geometry orders and 8192 separate interval probes per preparation. Seeds 381104 and 381105. Preserve failed labels, aperture, externally normalized gain and prehistory assumptions. The online limit changes the bandwidth.
* [DESI](studies/LAW-0384/survey.md). Released DR2 13-vector and covariance, fixed comoving ruler and flatness. Project out DV. Main decision uses all 36 correlated signed contrasts, one-sided 5%, 1,000,000 coasting draws with seed 384811. ΛCDM power assumes Ω_m=.30 and c/(H0 rd)=30. Previous rounded values were known. Secondary tests are not independent.
* [Field selection](studies/LAW-0384/selection.md). Unit diagonal normalized flat operator, IR moments at 1/2,1,3/2 and derivative at 1. For the separate direct family fix the flat null coefficient. Conformal coupling in the scalar bulk. [Dimensionless inputs](studies/LAW-0384/audit.md).

## LAW-0385 · Zero start and one stable equation class

[Design committed before this reanalysis](https://github.com/prabhatg/no-time-physics/commit/15630b495b2c1dbb2393d0d608974b08b78442ad) · [Eleven sectors](studies/LAW-0385/README.md) · [Theorem ledger](studies/LAW-0385/theorems.md) · [Parameter ledger](studies/LAW-0385/parameters.md)

* **QFT.** Unit diagonal, flat 3+1 Poisson mean, positive infrared slope, real coefficients multiplying d, Dd and D²d. The two shape parameters have independent N(0,1) priors conditioned on positive slope. Charge two per free shape. The anchor (.02,.03) is a post-search witness. The [one stable loop](studies/LAW-0385/selection.md) has area .0030734 and prior mass .0006417. None has positive invariant particle spectral weight. Half-curvature local reference for the [two Fourier modes](studies/LAW-0385/transfer.md). The background is given in that control.
* **Order readers.** Singular a=(3t)^p with p=1,2 and expected A counts 2^12, 2^16, 2^20, 2^24. Independent B mean capped at 32768. Seed 385, 32 repetitions, cut .12 to .85, profile clipped at .93, bandwidth .04. Fixed coepoch probes at .5, spans .32,.40 plus .80 stress. Pulse s=32000 with 8192 independent x in [0,2]. Count invalid as failures. Conditional intervals, no imputation. High-dose corrections .99652 and .94932. [Rate proof and failure analysis](studies/LAW-0385/clocks.md).
* **Two epochs.** One constant proper-frequency transition with equal conformal exposures distinguishes the tested copy, conditional on invariance. Unknown absolute gain cancels. A drifting transition restores the degeneracy. No apparatus or measurement of the early universe is claimed.
* **Force.** [Lee primary table](studies/LAW-0385/experiment.md), positive potential strength 1/3 at 52.300 μm. The positive contour is .43086–.43880 by log–log and linear interpolation. Not excluded. The absolute column and literal .95 Gaussian convention give the same decision. No exact-range likelihood located.
* **Counts.** For the scopes in the parameter ledger, in table order, 3,2,0,0,0,2,1,1,0,1,1. Additional invariant-clock equality, host, detector, color, bandwidth, prior and state choices tracked separately. No fundamental coupling removed.

## LAW-0386 · Which inputs select the positive equation?

[Forecast](studies/LAW-0386/protocol.md) · [Results](studies/LAW-0386/README.md) · [Review corrections](studies/LAW-0386/challenges.md) · [Physical inputs](studies/LAW-0386/parameters.md)

* Keep the 0385 slope-one flat scalar anchor (.02,.03), length L, and physical sheet. Repair the equation spectrum by the negative part and renormalize the slope. κ = 1 follows from pointwise minimality, an extra rule. The added continuum extends through all negative bands. A post-protocol rival preserves the six difference moments and K(1). No fundamental coupling was eliminated.
* Use independent unit Gaussian shape priors conditional on positive slope. Stability is the binary likelihood, counted once. Conditional prior masses are .0006417 for five and approximately .000003748 for six. The finite particle test separately rejects both.
* Detector control uses the uncompleted eight-chain, retention 1/2, prescribed phases and switching, 256 masks and a leading-order coupling .005. The added Fisher test assumes equal additive count backgrounds. No physical state preparation or clock rate follows.
* Poisson colors split equally. Seed 386, p = 1 or 2, expected totals 2^12 through 2^24 by factors of 16, 32 trials each. Infer the exponent and common past from order. The frozen pulse uses the true redshift for normalization. A new reader uses counts and the fixed 8192-shot aperture only. Relative clocks and spans use no fitted time or length unit. Absolute units require an additional standard.
* The static comparison assumes a common unscreened scalar residue and independent Newton calibration. Lee Table 11.4 ranges reuse data. The exploratory run6276 calculation needs absolute gain and residual bounds, and for the completion a projection floor. The signed single-pole comparison is separate from both continuum models.
* Sector counts in report order remain 3,2,0,0,0,2,1,1,0,1,1. Structural assumptions and apparatus controls are itemized separately. The pulse normalization ratio is additional to the relative clock test.

## LAW-0387 · Resolution, scattering and record budgets

[Forecast before scoring](https://github.com/prabhatg/no-time-physics/commit/16e3eb61b5eedd43af31268de4535889c7113df4) · [Study](studies/LAW-0387/README.md) · [Parameter ledger](studies/LAW-0387/parameters.md) · [Theorems](studies/LAW-0387/theorems.md)

* Average slope-normalized propagators uG(uz) at u = (L/L₀)². Compare the original BD and stable (.02,.03) lists with point, endpoint, uniform and log-uniform weights, [1,1.1] narrow, [1,4] broad log. Exploratory log-tail and uniform-retention tests are separate. Independent propagator mixing differs from drawing one resolution per order. The reference scale stays supplied.
* Cubic at g = 1, S = 36, A = [1,1.01], B = [15,15.01] in squared-mass units. Resolve the universal AB cut and separately use the complete projected cubic with C = .01 φ_A + φ_B. Keep the original instability, inclusive massless divergence and finite selected-channel result distinct.
* [Planck VI](https://arxiv.org/abs/1807.06209) CMB plus BAO marginal, N_eff = 2.99 ± .17. Compare 3.046 + 4r⁴/7 at r = 1 and .5, one scalar-equivalent relativistic energy, two-sided 1.96 gate. No BBN product. Relative likelihood of a weight law requires an independent population model. The z = 2 test compares only the two frozen alternatives of 0386.
* Seed 387, 32 trials per host and budget, half of N for pair calibration. N = 2²⁴ or 2²⁸, J = 8192 or 32768. No true redshift supplied. Additional conditional-binomial replication uses 100,000 preparations per record exposure and host for matter and the non-power stress test. Shot choices share records. Missing outcomes fail.
* Counts in table order 3,3,1,0,0,3,1,0,1,1,1. They are test-specific. Shared inputs overlap. No dimensionless coupling removed.

## LAW-0388 · Fixed base, moving cone and the repulsive contour

[Prediction freeze](https://github.com/prabhatg/no-time-physics/commit/833f5bda43518aa30ca248952eecc6f449100ef4) · [Theorem ledger](studies/LAW-0388/theorems.md) · [Parameter ledger](studies/LAW-0388/parameters.md) · [Review report](LAW-0388-handoff.md)

* Fix the four-dimensional Poisson pair law, endpoint quadrature, finite local expected absolute weight, common base b and all compact probes. The fixed-base mean has no null-cone measure. Compare with moving density r and pr at fixed p, both growing without bound. Marked lines change the pair law.
* Five keeps coefficients .02 and .03. The parallel diagnostic gives equal massless and five components. The exploratory boundary field has one internal ratio a=.5, a half-infinite free chain and shared L, normalized to residue one. It matches the +1/3 pole at short and long distance coefficients.
* Lee Table 11.4, negative signed contour for α=−1, one range at a time. Discrete uniform prior on 20,22,25,28,32 μm. The absolute torque envelope uses 95 runs, a gain bound and residual budget. Separately compare ratios of 120th harmonics 6373/6276 over 25,50,100,200,400 μm assuming coaxial annuli. No independent likelihood product.
* Matter seed 388, counts and pulse only, split in half for order calibration. N=2²⁸ and 2³⁰ with 32,768 and 131,072 shots. Age .5 vs .6 and .8 comoving separation in the generative distance test. The exposure and host class matter.
* Rows 3,3,1,0,0,3,1,0,1,1,1 for the named comparisons. Replacing the band ratio with a cone strength changes no count. A spring-only variant substitutes one ratio and an internal space. No elimination of a fundamental measured constant.

## LAW-0389 · Can a conserved source select the band?

[Frozen protocol](https://github.com/prabhatg/no-time-physics/commit/895487bcc8a5a63ef00f4db73e97b2658869a65f) · [Theorem ledger](studies/LAW-0389/theorems.md) · [Inputs and extra assumptions](studies/LAW-0389/parameters.md) · [Review report](LAW-0389-handoff.md)

* The same linear transport and leaf port serve both ends. A balanced b-way record tree with free boundaries gives a=b^(−1/2). b=4 was chosen to reproduce the earlier 1/3 coefficient. The tree, terminal index, arity and coherence remain supplied. Recoil example E L=12, G L=10 and scalar transition strength g. Universal drive across the tree is the no-band control.
* Gravity compares spring, two calibrated poles, +1/3 pole, free cone and five. Use Lee §11.4 attractive contour and Kapner-era absolute limits separately. Calibrate to Newton once at run6276, predict 6373, test L=25,50,100,200,400 μm with equal prior weights. Extra ideal SI and geometry tests, with no product across uses of the same balance. The weak positive torque sandwich requires nonnegative aligned harmonics.
* Use all 36 DESI DR2 linear contrasts with the full covariance, rank 11. Ωm=.315, ruler scale uniform 22–38 and dust at a=.25. Pure stochastic cone multiplier uniform 0–2 times the reference amplitude B=.7209517084. Seed 389001, 131072 paths, 32 steps per interval, crashes contribute zero. Full-vector, prior-half, resolution and random-start checks. A matched stochastic metric is a distinct control from constant Λ.
* N=2²⁶, 2²⁸, 2³⁰, 2³², 100,000 preparations per cell, matter vs evolving 12/16 mixture, d=.8 at T=.5 and .6. Primary estimates use one exponent. A second-order predecessor statistic in disjoint triples and supplied basis powers are exploratory.
* Input counts 3,5,1,0,0,1,1,5,1,1,1 in scorecard order. They overlap. Retiring two layer settings and adding a matter multiplet derives no free dimensionless constant.

## LAW-0390 · Finite energy and one-density test

[Public protocol](https://github.com/prabhatg/no-time-physics/commit/8f304db64f3e61f31f11e58537ba13960e2730fb) · [Theorems](studies/LAW-0390/theorems.md) · [Numbers](studies/LAW-0390/parameters.md) · [Review](LAW-0390-handoff.md)

* Prepare a rooted b=4 tree with two degenerate internal indices, terminal conversion and unit-residue normalization on each leg. A single packet has a compact positive-energy budget in a fixed lab frame. Compare same-leaf emission, independent coherent indices, phase reversal and unmatched return. Use n=64, S=.5 and g=.4 for the numerical gate. No unlimited drive.
* Compare three uniform half-width .001 bins in squared energy at .255,.260,.270 with σ=1 ppm, calibrated pair and additional light residue uniform [0,1/3]. Finite n, extra-pole interpolation and force response are stress tests. Mean squared mass one sets the lower co-phased torque proxy. Keep Newton anchor and profiled contours separate.
* Set G/ℓ²=1 and geometric α=1 independently. Use late start .25, Ω=.315, 36 DESI DR2 contrasts, rank 11, K uniform [22,38], 32 steps, seed 390001, 1,048,576 histories. Charge nonpositive H² zero and also condition on survival. Grid 8/128, random start and uniform amplitude checks use seeds 390002–5. Use kℓ/m² for massive swerves. Report hard-limit prior volumes separately.
* Duration replicates the matter and drift rates with 100,000 shots per budget, seeds [390,host,exponent]. Spatial trials use 100,000 accepted events, Poisson companions of mean 2^32 through 2^88 and no supplied powers. Charge all rejected probes. The original fixed fork and the larger experiment use different information.
* Counts in scorecard order 3,5,1,0,0,1,1,4,1,1,1. Current union of 15 supplied settings after overlap, including two integers. The one-density test uses three supplied ratios. No independently fixed dimensionless physical constant in rounds one through seven.

## LAW-0391 · Massive diffusion and scalar compensation

[Protocol frozen before scoring](https://github.com/prabhatg/no-time-physics/commit/fb10307a4b272350b785544623ff383a610a6012) · [Theorems](studies/LAW-0391/theorems.md) · [Ledger](studies/LAW-0391/parameters.md) · [Agent B](LAW-0391-handoff.md)

* [0378](studies/LAW-0378/current.md) already establishes the unimodular sign, path independence, curl obstruction and free integration constant. Use the residual violation after ordinary emitter, recoil, receiver and field exchanges. Massive fixed-shell proper generator kΔ, k≥0, number conservation, no other drift data. Require dJ=0 and vanishing periods for pure scalar compensation.
* Flat late expansion, h=.674, rest fraction .315 including .049 baryons and one effective .05 eV relic with 93.14 eV normalization. Take k ceilings 10⁻⁴⁴ and 10⁻⁶¹ GeV³ as independent order estimates. Activate from z=2.33 with zero excess. Carry pressure work, match H today. Integrate unit-uniform fractions, common rays and pressureless cooling bath separately. No negative diffusion.
* Use DESI DR2 36 contrasts with full covariance at rank 11 and separately all 13. Common scale uniform 22–38, known-direction power at 30, size .05, target .80. Preserve 0390 stochastic scores with and without conditioning. Leo T gas recast exploratory, no combination with the frozen likelihood.
* Four-contact pair with opposite momenta and inclusive return. Calibrate contact-two variance in units of one rest mass squared. Challenge the later covariance with a station that recovers kinetic energy. Finite-pole experiment uses equal widths and gaps .05/(4N+1) in [.26,.31] with the previous pair vertex. Add the null bin [.155,.25] if lighter poles are possible.
* Row commitments 3,9,1,0,0,2,1,7,1,1,1. Union 23 including eight extensions of the old 15. The old core loses no number. The ratios defining k remain supplied.

## LAW-0392 · Which calibrations survive the local stress test?

[Report](studies/LAW-0392/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/0f6712062218c5121997b3ac6bf27f2f6c453bd1) · [Theorems](studies/LAW-0392/theorems.md) · [Parameter scope](studies/LAW-0392/parameters.md)

* Grant the four-way order, terminal port, L, common springs and unit massless residue. Hold even bare source fixed in the stronger rival. The massless norm fixes a weighted sum of inertias. It does not fix the terminal inertia or W. No independently selected number.
* Prepare a finite neutral carrier population with measured energy, contact step and pressure ρ/9. Calibrate the first homogeneous withdrawal. Compare the same later contacts, launch amplitude and measured phase in all alternatives. For the four-contact lag match both one-time marginals with independent backup stations in both arms.
* **Correction to LAW-0391.** Kim Eq. 18 and Wadekar and Wang 2211.07668 quote Leo T cooling in erg, not the inherited GeV convention. Both physical cooling powers increase by a factor 624.1509 over that reading. Use the published isothermal model and halo, reconstructed profile normalized to warm gas mass, and one spatially decomposed linewidth. The raw-unit control survives only for audit. No independent temperature bins. Report the 350 pc gas mixture and the separate bolometric REXCESS screens without multiplying them.
* Ledger rows 3,11,1,0,0,2,1,8,1,2,1 with three repeats. Union 27 including the preceding 23, withdrawal, carrier second moment, terminal inertia and effective transfer. Same-law metric allowed for every row. Absolute times and masses still need standards.

## LAW-0393 · Closing the ten-study selection programme

[Standalone close](studies/LAW-0393/closing.md) · [Public freeze](https://github.com/prabhatg/no-time-physics/commit/1d11d69ba8a361112b3f353f4d7aa089d2d4d418) · [Theorems](studies/LAW-0393/theorems.md) · [Ledger](studies/LAW-0393/parameters.md)

* Keep record normalization, edge springs, tree and terminal source fixed. Singleton cost is weaker than disjoint-support additivity. Unit counts on all subsets force uniform real inertia. A finite branching number is read from a prepared merger tree. Counting spacetime alone did not select this tree or its state.
* Compare equal-mass preparations at equal count, energy, momentum, pressure and action. Distinguish spherical averaging from a fixed-axis reading. Hold the launch and receiver frame, gain, phase and fuel fixed. For the lag test also match total budget and both marginal records.
* Leo T uses the corrected cgs cooling anchors from 0392. Add the global 9.1 ± .3 km/s H I line of LGS 3, neutral mass and beam-convolved peak. The approximate Gaussian deprojection, metallicity −1.5, electron fraction .01, stationary warm model and width priors are assumptions. Marginalize ordinary heating separately but integrate a common rate only once. No spectral calibration comes from these gas data.
* Comparable row commitments remain 3,11,1,0,0,2,1,8,1,2,1. There are three repeats, leaving 27 supplied, zero independently selected physical numbers. Under the disjoint-count postulate remove terminal inertia to obtain 26 plus that axiom. Charging two additional LGS gas settings gives 29 or 28. The same law remains available on a fundamental metric.

## LAW-0394 · Boundary entanglement and two external data tests

[Report](studies/LAW-0394/README.md) · [Pre-scoring commit](https://github.com/prabhatg/no-time-physics/commit/311bff7fdf3a008f4f2f4ccb8d87e58af8984afb) · [Theorems](studies/LAW-0394/theorems.md) · [Ledger](studies/LAW-0394/parameters.md)

* Specify six ports, a ternary isometry and a flat central pair. One leaf sets the conditional entropy scale. Preserve full output and cut calibration in the bipartite replacement, distinguish failed preparations from conditional readings and test a second region without refitting. The cell conversion requires an independent area. On the LAW-0173 reduced spacing target b log D = 2π. No extra hidden bulk species are required.
* Compare flat dust plus constant Λ against Li c=1 and c uniform [.4,1.6]. All use K uniform [22,38] with Ωm=.315 and equal uniform [.20,.40] sensitivity. Whiten the 36 DESI contrasts on rank 11. Score all 13 observations separately. Retain failed histories for the old unit stochastic control.
* Holometer fits use all 2,413 released 2016 bins, their variances and neighbor coefficient .0287 with one common 10% gain. Keep the 25 MHz publication, later shear and rotation limits and the separated scalar model distinct.
* New-line demonstration inventory D, b, Ωm, K, c and one independent detector amplitude. Six supplied, zero independently selected physical numbers. Structural choices and external calibration in the ledger. Preserve the retired 27-setting inventory separately.

## LAW-0395 · First law, common stress and calibrated distance likelihood

[Report](studies/LAW-0395/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/554276c7ef6cd0aac9a87b11ccf2a598a5e26e70) · [Theorems](studies/LAW-0395/theorems.md) · [Numbers](studies/LAW-0395/parameters.md)

* Prepare the 0394 code on a tilted central pair (3,2,1)/6 and its flat control. Fix the 12 success filter at .9 acceptance. Infer t there, predict 13 and include failures. Compare 0→1 with 0→2 at equal first-gap calibration. The first law is tested only on fixed supports. A cross pair stays I/9.
* Compare seven-resource circuits including padded auxiliary sites, all twelve Bell outcomes and classical correction. The additional connected challenge uses nine resources and 16 readouts per patch. Probe at fixed phase, record addresses, gate slots, losses and classical flags. Equal counts do not guarantee equal physical costs.
* DESI DR2 all 13, Planck correlated distance prior with model-dependent Ωm and unbinned Pantheon+ STAT+SYS. Integrate Ωm [.20,.40], h [.55,.85], free c [.4,1.6] with uniform densities. Reuse physical densities and redshifts from 0334. Eliminate one SN intercept. Compare separate 60-bin, original Pantheon and no-SN variants. No duplicate CMB matter prior.
* D, b, two bridge probabilities, a physical gap ratio, Ωm, h and c give eight supplied settings under the earlier convention. Including five early inputs gives thirteen. No independently derived physical constant. Same-law time and space interpretations still tie.

## LAW-0396 · A boost clock with independent stress and tomography

[Report](studies/LAW-0396/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/ade3cafd9c86e116588c9054831bf910ce4f792a) · [Theorems](studies/LAW-0396/theorems.md) · [Ledger](studies/LAW-0396/parameters.md)

* Use a marked nearest-neighbor ring at half filling. Fix J* with h=1 and the free-slope control with the L=4 first positive cost. Predict L=8 and h=3. Give both competitors equal access to the marked support with ga/J*=1/4, κa²/J*=μa²J*/ℏ²=1. Hold initial strain, velocity, sea and first gap fixed. Measure the next force, turning point, charge pulse and endpoint work.
* Test the wedge separately from a finite conformal interval. Compare all 28 sizes with positive cost and full Frobenius error, including zero-cost modes in the matrix. A clock needs ξ, v, switching and an observer. Area stays external.
* For Joshi et al. use released Fig. 2 local-fit critical bulk profiles through size 12, no anchors. Propagate the reported bars conditionally. Compare 2π, free [0,4π], uniform or independent coefficients [0,4L], requiring adequacy before relative preference. Use the measured Kokail quench only as a control for omitted operators.
* Five apparatus settings. Retaining both demonstrations gives 13 supplied or 18 with early inputs, zero independent constants derived. A full CMB spectrum and dynamical G remain outside the tests.

## LAW-0397 · Calibrating an interacting vacuum

[Report](studies/LAW-0397/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/aecce2a0d1fe537802b576b129ddcac96f5d4289) · [Theorem ledger](studies/LAW-0397/theorems.md) · [Parameters](studies/LAW-0397/parameters.md)

* Fix the Qi–Ranard basis to three scalar ranges and three four-spin pairings. Normalize covariance per site, J₁=1, null threshold 10⁻¹⁰. Check four periodic rings and known positive frustration, plus the dimer failure set. Compare full covariance with local commutators and a geometric Gibbs parent. All ground states and couplings on this grid are synthetic.
* Give the current rival q=0 and π on every preparation. Test q=π/2 with source normalization held fixed. Separately specify when full current information removes divergence freedom. Asymmetric transfer after one symmetric calibration tests the even hopping term without an absolute chemical potential.
* Use J times spin dot product. Keep θ/v in exchange and site units. Compare 51-site target doublet and released windows, using 39 and 63 for size sensitivity. Compare folded local geometry, free rate [0,8], ring P [13,102], independent [0,4L] coefficients and the DMRG target. Preserve the missing joint covariance and the raw three-setting gain test as distinct caveats.
* The existing portfolio remains 13 supplied or 18 inclusive. Counting the spin illustration and selected frustration gives 15 or 20, respectively, before charging a separate ion anisotropy. No independent physical constant derived.

## LAW-0398 · Which density enters the source?

[Report](studies/LAW-0398/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/684434e454488b28fb6429c89c5869d61c244af6) · [Theorem ledger](studies/LAW-0398/theorems.md) · [Parameters](studies/LAW-0398/parameters.md) · [Audit](studies/LAW-0398/audit.md)

* Use the conventional site split on J₂=.20 rings, N=16,18,20. Add the divergence of a three-site SU(2) scalar with four coefficients. Expand before tracing exterior strings. Charge θ to both sides. Calibrate at L=6 and transfer to 8 and, at N=20, 10. Test identity, operator equality and equal scalar losses separately.
* In 3+1 dimensions use q=rφ, unit spacing, angular multiplicities 2ℓ+1, n through 64 and M=8n. Compare the surface-completed ball at 2π with fixed or fitted bulk improvement. Challenge the wall and angular cutoff. An ordinary flat measurement cannot calibrate an independent metric source.
* In the dimer cone remove identity shifts, measure a triplet of P and use a timed spin response to set the scale. In the Heisenberg measurement design grant each model its precomputed slope ±1% and measure all-Z strings. Calibrate the detector on known strings separately.
* For the 600 global strings from 0397 split 100/100 within each axis. Compare singleton and adjacent XOR errors with normalized rate priors, plus a homogeneous D3–D7 count model. Preserve whole-string covariance for the two held-out contrasts. The .001 per-particle fluorescence bound requires transfer to the tested settings.
* Inherit 15 supplied settings or 20 inclusive, zero independent numbers derived. Adding a universal physical Higgs coupling fixed by hand at 1/6 would make 16 or 21. No such premise adopted.

## LAW-0399 · Stress, volume and calibrated sources

[Study](studies/LAW-0399/README.md) · [First protocol](https://github.com/prabhatg/no-time-physics/commit/12257fb8730478bc15cee79d3787eea8fe09133e) · [Orientation validation](https://github.com/prabhatg/no-time-physics/commit/9d385f29fb8ed8e968a40a63bb45a3dc9e135dcb) · [Theorem ledger](studies/LAW-0399/theorems.md) · [Parameters](studies/LAW-0399/parameters.md)

* Assume the same massless scalar algebra, the ball's proper three-volume, the nonminimal Wald term and a separate Einstein source. Vary an integrated scalar square at fixed reference. Challenge with a different volume and a compensating operator. Test independent species directions. Coefficient equality requires those exclusions.
* Hold geometric 2π fixed in the 0398 scalar projection. Test mR=0,.1,.3,1, n through 64 with remote s-wave control through 128. For Weyl and Maxwell compare low-channel rates to 2π with 2% tolerance. Test edge trace ambiguity separately from the fixed ghost determinant. Proper-time, sharp-limit and direct scalar contact weights stay separate.
* Use P-ACT as primary scalar summary, Planck and ACT alternatives, and the released BK18 tensor likelihood. N uniform on [50,60], independent plateau log amplitude uniform on [2,4], two signs equiprobable for the free Higgs coupling, log-uniform magnitude .01 to 10⁶. Compare spectator and mechanism priors separately.
* The 32-site optical lattice design has two squared gaps .09 and .25, reference grating .05 and held-out q=π/8,π/4. Calibration transfer fails with unknown spatial pinning. Fit D9 to 243 bases, sites 18–29, eleven bonds. Shuffle synthetic calibration labels. Post-hoc compare both 100-shot halves in real data, then freeze a ten-map test for three further files.
* Retain 15 supplied or 20 inclusive. One conditional equality within the strict massless example. No independent Higgs parameter derived or subtracted.

## LAW-0400 · Which standards can distinguish a frame?

[Closure](studies/LAW-0400/closing.md) · [Protocol before likelihood](https://github.com/prabhatg/no-time-physics/commit/66953bdea91e22509913ddf867d30c8e167188fa) · [Theory](studies/LAW-0400/theorems.md) · [Ledger](studies/LAW-0400/parameters.md) · [Agent B brief](LAW-0400-handoff.md)

* First variations about a common reference. Transform the metric, area, three-volume, stress improvement, Wald term, local clock periods and ruler units together. To break the frame tie supply independent species responses and a calibrated gradient. A constant scalar profile is a negative control.
* Use the MICROSCOPE Ti/Pt effective rms with statistical and systematic terms in quadrature, Eöt-Wash terrestrial Be/Ti, and corrected INPOP17a Earth/Moon solar differential fit. Table 6 quotes 3σ. Retain the wider one-σ interpretation as sensitivity. Use normal shift priors with widths 10⁻¹⁵, 10⁻¹³ primary and 10⁻¹². Only transfer 0098's Earth response shape in a separate control.
* [Two-standard design](studies/LAW-0400/lab.md). Two gapped condensate modes, 32 sites, ±.05 control, 200 signed pairs per mode and channel and 100 reference pairs per mode. Hold out static spatial decay. Preserve the pinning-gain rival. [Ion note](studies/LAW-0400/measurement.md) closes at one calibrated 12-ion window, no new sample.
* [Scorecard](studies/LAW-0400/scorecard.md). Preserve 810 entries and extend through 0400. Scope is the demonstration portfolio, 15 settings or 20 inclusive, zero unconditional numbers and one conditional massless source identification. No further time or distance postulate adopted.

## LAW-0401 · Gravity and the quark split

[Report](studies/LAW-0401/README.md) · [Forecast freeze](https://github.com/prabhatg/no-time-physics/commit/2d13017cbbadd7d19e16be649b2e13e0c13f1bcd) · [Theory](studies/LAW-0401/theorems.md) · [Prior and matching chain](studies/LAW-0401/matching.md) · [Ledger](studies/LAW-0401/parameters.md) · [Agent B brief](LAW-0401-handoff.md)

* SM hypercharge, five running couplings, nonzero quark pair, universal gravity above a sharp crossover. Tilt the two Yukawa dressings independently. Challenge the UV branch with an alternative sharing the exact point and its exponents. Keep the weak and color directions on the critical trajectory.
* Compute actual gravity parameters in the leading proper-time approximation for SM and one extra neutral scalar, m=3 and sharp, gravitational α=0,1. Check existence before scoring any relation. Do not replace failed cells by fits.
* Conditional model only. Calibrate f_g and f_y with hypercharge and five-flavor running bottom mass. Sample the strong and electroweak inputs, crossover, matching and truncation jointly. Use the frozen table in the report. Preserve ±.5 αs–bottom correlation sensitivities and the separate Δf prior. The published pole result was visible during 0400 planning. It is reserved for retrospective scoring in 0402.
* Five numerical slots for the line, six for independent split, excluding the auxiliary MZ/v input. Separate portfolio 15 or 20 inclusive, one previous conditional result and zero unconditional constants.

## LAW-0402 · close asymptotic safety

[Eleven sectors and reproduction](studies/LAW-0402/README.md) · [ATLAS instrument](studies/LAW-0402/reverse.md) · [Matched control](studies/LAW-0402/matching.md) · [Ledger](studies/LAW-0402/parameters.md).

The same hypercharge and running-bottom anchors define the common and split calibration. Replayed 8,192 joint draws per path. ATLAS Table 4 supplies one inferred pole mass (172.79 GeV, lower 1.70, upper 1.52). No double use of events, PDF, αs or luminosity. Keep separate the direct SMDR 1.3 grid at 200 GeV plus two-loop matter running and the one-loop UV trajectory. The matched median moves +4.01 GeV. The earlier positive joint branch misses gY and the bottom anchor throughout the crossover prior. Five primary line settings, six per flexible model. No portfolio change. Manuscript on hold.

## LAW-0403 · thermal period versus a force law

[Eleven sectors](studies/LAW-0403/README.md) · [Derivations](studies/LAW-0403/theorems.md) · [Rival](studies/LAW-0403/rival.md) · [Ledger](studies/LAW-0403/parameters.md). The clock supplies a period. The effective scale Dc/(ηd²) needs a separate rate ratio. A shared first-passage exposure and a supplied accumulator reproduce the formula. Exact deep behavior requires infinite mean unmarked exposure in this construction. A static action rival shifts acceleration by 4g†/81 while preserving the transition value and slope and both limits. No galaxy inputs fitted. Close the proposed line at its first gate. Portfolio 15 supplied, 20 inclusive, one earlier conditional result, zero unconditional.

## LAW-0404 · A calibrated power gate for evolution

[Eleven sectors](studies/LAW-0404/README.md) · [Power](studies/LAW-0404/power.md) · [B1 audit](studies/LAW-0404/rc100.md) · [Calibration ledger](studies/LAW-0404/parameters.md). At one effective radius per RC100 galaxy, the median estimate of baryonic acceleration in units of the locked scale is 2.938 using stellar mass and gas scaling, or 2.126 conditioning on the fitted dark fraction and speed. The six Genzel galaxies overlap. Widths of .20 dex per mass include .10 dex shared within component. Total median log-speed SD .245 after joint propagation. Two pressure inversions fail at printed centres. No raw radial likelihood or measured calibration covariance inferred. Portfolio 15 supplied, 20 inclusive, one conditional, zero unconditional.

## LAW-0405 · Calibration of action

[Sector tests](studies/LAW-0405/README.md) · [Rank and boost premises](studies/LAW-0405/theorems.md) · [Measurements](studies/LAW-0405/measurement.md) · [Ledger](studies/LAW-0405/parameters.md). Two simultaneous transfers admit affine port weights. A third kills the slope. A common boost ties the two diagonal scales only under supplied kinematics. Include partner recoil and a separately calibrated mechanical path. At AME2026 printed centres the log Cs/Rb contrast is +2.33241 ± .43421 ppb assuming independent mass and recoil blocks. Mass-only SD .09352 ppb. No new physical parameter fit. Portfolio 15 supplied, 20 inclusive, one prior conditional and zero unconditional.

## LAW-0406 · Is neutron neutrality forced?

[Sector report](studies/LAW-0406/README.md) · [General exchange theorem and charge kernel](studies/LAW-0406/theorems.md) · [Global symmetry](studies/LAW-0406/global.md) · [Physical standards](studies/LAW-0406/physical.md) · [Ledger](studies/LAW-0406/parameters.md). The full 240-term quartet leaves the Dirac hypercharge freedom. For integer Higgs weight 3d, a nonzero magnitude |q_n/q_e| is at least 1/(d+1), attained for d=6t+5. The subgroup and anomaly checks admit unbounded d. Setting the W and electron charges equal on the usual branch or fixing the original hypercharges would supply the answer. The additional four-singlet interaction is optional. Portfolio unchanged at 15 supplied, 20 inclusive, one previous conditional and zero unconditional.

## LAW-0407 · A budget for selecting charge

[Eleven-sector report](studies/LAW-0407/README.md) · [Orbit and stabilizer proofs](studies/LAW-0407/theorems.md) · [Supplied choices](studies/LAW-0407/parameters.md) · [Prior work](studies/LAW-0407/literature.md). The strict one-loop gauge sign in 4D Spin(10) with three chiral 16s demands real scalar Dynkin index below 152. All shifted 0406 embeddings need at least 232. The center-preserving conventional stabilizer needs exactly 3704 before a separate light Higgs. Thus the joint proposal is empty. A new bosonic reflection and 45 + 126 + 10 give a tree-level neutral example at 79 with the same light order-four action. Majorana Yukawa forbidden, realistic flavor open. The additional reflection and running rule are supplied. The cluster of comparisons leaves 15 supplied, 20 inclusive, one prior conditional, zero unconditional. Spacetime standards are external.

## LAW-0408 · Two-stage Spin(10) and a common scalar stiffness

[Eleven sectors](studies/LAW-0408/README.md) · [Potential and exact matching](studies/LAW-0408/model.md) · [Literature and flavor](studies/LAW-0408/links.md) · [Updated emergence table](studies/LAW-0408/emergence.md). Three calibrated gauge inputs solve for two scale ratios and a common coupling. A local effective potential correlates all heavy physical scalar masses with their stage vector scale by one ratio. The projected scalar sums (352/5,72,74) imply slopes −2/23 and −2/35. Index 79 fits. The ordinary hierarchy has a tree tachyon, and this prescription does not certify a renormalizable vacuum. Ordinary matter parity permits the Majorana term, while the extra 0407 reflection forbids it. The surviving 3221 scale needs an 83 MeV reference Dirac mass, in conflict with a generic top-like seesaw. No emergence-only comparison. Portfolio 15 supplied, 20 inclusive, one earlier conditional and zero unconditional.

**LAW-0408 emergence audit by sector.** For all eleven rows below a fundamental metric can reproduce the same records, and a relational account can supply either standard only if it recovers the specified calibration. Neither was derived from order counts. The [updated LAW-0406 comparison table](studies/LAW-0408/emergence.md) retains historical results without rewriting the older archive.

|Sector|Can duration be reconstructed without changing the test?|Can distance be reconstructed without changing the test?|
|---|---|---|
|Gravity|Yes, preserving the energy standard|Yes, preserving the Planck calibration|
|Vacuum and cosmology|Yes, no thermal evolution fitted|Yes, preserving the local vacuum condition|
|Dark matter|Yes, the parity test is algebraic|Yes, no spatial density inferred|
|Clocks|Yes, preserving independent live-year calibration|Yes, preserving the reference apparatus|
|Distance|Yes, preserving the phase reference|Yes, preserving the inverse-mass ruler|
|QFT|Yes, preserving causal propagation|Yes, preserving local kinetic terms|
|Gauge and charge|Yes, preserving spectroscopy|Yes, preserving energy ratios|
|Particles and masses|Yes, preserving oscillation phase|Yes, preserving the reactor baseline|
|Quantum measurement|Yes, preserving exposure and dead time|Yes, preserving containment geometry|
|Statistical mechanics|Yes, preserving preparation and sampling|Yes, preserving the physical threshold prior|
|Strong and nuclear|Yes, preserving decay times and vetoes|Yes, preserving nuclear and lattice scale setting|

## LAW-0409 · Can the neutral Dirac vertex come from complementary pairs?

[Sector table](studies/LAW-0409/README.md) · [Matching and charged fit](studies/LAW-0409/model.md) · [Formal and analytic bounds](studies/LAW-0409/score.md) · [Previous work](studies/LAW-0409/prior.md) · [Decision](studies/LAW-0409/register.md)

The 13 charged inputs saturate their calibration. A single additional nominal single-top check gives χ²/1=.08456. The single real bidoublet cannot do this with only its linear interaction. The orbit EFT can, but the normalized triplet Wilson coefficients raise a cutoff problem. A controlled continuation to unification remains unproved. The Meloni reference differs in spectrum and matching. Changing κ alone from .5 to 2 gives MI from 1.371 to 1.415 × 10⁸ GeV.

**Emergence audit following LAW-0406.** Both standards could emerge if they reproduce the independently calibrated quantities below. A fundamental model with identical records ties each test.

|Sector|Time to recover|Distance to recover|
|---|---|---|
|Gravity|Inertial reference|Planck length|
|Vacuum and cosmology|Thermal and expansion history|Sound horizon|
|Dark matter|Stability over cosmic ages|No newly predicted halo scale|
|Clocks|Energy and frequency reference|Fixed baseline ratios|
|Distance|Event synchronization|Surveyed detector geometry|
|QFT|Unitary local evolution|Domain of the orbit action|
|Gauge and charge|Energy comparison|Inverse matching scales|
|Particles and masses|Oscillation phase|Independent L/E calibration|
|Quantum measurement|Live time and efficiency windows|Source and detector separation|
|Statistical mechanics|Washout rate against expansion|Thermal density standard|
|Strong and nuclear|Exposure and lifetime|Lattice spacing and nuclear calibration|

## LAW-0410 · Can charged matching and perturbative scattering share a Higgs direction?

[Eleven sectors and standards](studies/LAW-0410/README.md) · [Matching and statistics](studies/LAW-0410/study.md) · [Earlier work](studies/LAW-0410/prior.md) · [Physical audit](studies/LAW-0410/physical410.md) · [Independent charged check](studies/LAW-0410/verify410.md)

The polynomial 3221 portal with a complex 10 removes the specific high-energy growth in one Goldstone channel. Its angle is not fixed by that cancellation. The scalar index rises to 80. At κ=1 two-loop gauge running gives MI=5.140×10⁸ GeV and MU=2.680×10¹⁶ GeV. Both portal choices with only a symmetric direct and a skew conjugate coupling fail the charged gate. A rank-one complex symmetric addition interpolates all 13 inputs with 15 coordinates. The two local freedoms are physical in a hypothetical right-current measurement. Full running and the potential in the parent theory remain open.

**Emergence audit.** An emergent clock or ruler can reproduce the following inputs. A fundamental metric can carry identical observations. The new dimensionless quark inequality needs neither an absolute temporal nor a spatial unit.

|Sector|Clock or time input|Ruler or space input|
|---|---|---|
|Gravity|Inertial mass standard|Planck relation supplied|
|Vacuum and cosmology|Thermal history|Horizon model|
|Dark matter|Particle stability history|No new halo prediction|
|Clocks|Spectroscopic comparisons|None in family bound|
|Distance|Reference frequency|Inverse vector scale|
|QFT|Scattering evolution|Interaction range|
|Gauge and charge|Energy calibration|Matching scale|
|Particles and masses|Yukawa calibration|No distance needed in CKM rule|
|Quantum measurement|Exposure|Detector geometry|
|Statistical mechanics|Cooling history|Thermal density|
|Strong and nuclear|Livetime|Lattice and nuclear conversion|

## LAW-0411 · Shared charged and Majorana direction

[Study](studies/LAW-0411/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/4a82b7bfc8c2c7a9dc1bb05ce5f3fe54d2e1b7ce) · [Theorem ledger](studies/LAW-0411/study.md) · [Selection ledger](studies/LAW-0411/register.md)

The 13 charged inputs, linear interpolation in log scale, portal matching, canonical normalization and family assignment are supplied. Two charged points interpolate with 15 coordinates. Neither the equally weighted pair nor the coefficient stress box forms a posterior. The independent angular certificate covers every fit in the box. A light spinor doublet moves MI from 5.14×10⁸ to 1.74×10⁸ GeV at central gauge inputs. No viable arm earns an inferred mass, proton rate or new constant. Time and space can independently be emergent if their standards below are recovered.

|Sector|Test and outcome|Time supplied|Distance supplied|
|---|---|---|---|
|Gravity|Moved. Two spinor insertions at the Planck cutoff give at most .62 GeV. The required second mass exceeds 124 TeV.|Energy reference|Reduced Planck length|
|Vacuum and cosmology|Moved. Relax the mass screen to 1 eV. The operator still fails. No viable leptogenesis history follows.|Expansion history|Comoving volume|
|Dark matter|Control. Test for a produced keV state with radiative decay. No abundance or line is predicted.|Decay exposure|Halo column|
|Clocks|Control. Rescale every mass and frequency standard. The rank and splitting count stay fixed.|Spectroscopic second|None needed for rank|
|Distance|Control. Shift a common baseline calibration. Two zero masses still give only one oscillation scale.|Phase reference|Reactor baseline|
|QFT|Deep. A rank-one Majorana matrix need not leave exact Dirac pairs. A projection bound survives arbitrary left mass.|Canonical evolution|Local field basis|
|Gauge and charge|Moved. Adding a spinor changes both running and parity. A neutral Majorana term still fixes neutron charge.|Coupling reference|Threshold scales|
|Particles and masses|Deep. The full charged box forces a smallest Dirac mass above 34.82 keV. No frozen route passes.|Mass unit|Matching scale|
|Quantum measurement|Moved. Counting three small masses can miscount weak states. Test their active weight.|Detector gate|Source geometry|
|Statistical mechanics|Control. A fully thermalized extra light species fails the Planck proxy. A colder one need not.|Thermal history|Thermal volume|
|Strong and nuclear|Control. Recheck the proton threshold only after neutral viability. No new lifetime or double-beta target.|Nuclear exposure|Hadron scale|

## LAW-0412 · Radiative rank and the mass product

[Study](studies/LAW-0412/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/7f07d0509df67267a1a157a46612ca052741ff68) · [Physical derivation](studies/LAW-0412/physical412.md) · [Theorems](studies/LAW-0412/math412.md) · [Ledger](studies/LAW-0412/register.md)

Two lepton vertices and a right triplet suffice for a two-dimensional leading correction in the empty subspace. The 0410 charged interpolation, scale interval, portal, projected field content, unit normalization and tree matching remain inputs. The rotating extension admits arbitrary histories with summed squared vertex norms at most one and differential transport factor at most three. These bounds are additional hypotheses. Fifteen charged coordinates interpolate thirteen inputs. The tests neither fit a new neutral direction nor earn credit for a new constant.

|Sector|Falsifiable check and movement|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. Remove the exact Planck relation but keep x ≤ .022. The charged bound survives.|Energy standard|Portal scale|
|Vacuum and cosmology|Moved. Even doubling the .0642 eV mass screen fails under combined stress.|Expansion history|BAO ruler|
|Dark matter|Control. A small right-block singular value could suggest a sterile line. The full spectrum supplies no viable relic.|Decay exposure|Halo column|
|Clocks|Control. Rescaling every mass standard leaves the determinant test unchanged.|Frequency ratio|None for the invariant|
|Distance|Control. A common baseline shift cannot alter the mass product at matching.|Phase readout|Reactor baseline|
|QFT|Deep. Project the general triplet beta function. One loop preserves rank. Two loops can fill both directions.|Local evolution|Renormalization scales|
|Gauge and charge|Moved. Check the weak multiplicity and scalar phases explicitly. No change in neutron charge.|Gauge calibration|Right-breaking scale|
|Particles and masses|Deep. Joint determinant bound excludes the frozen radiative origin for every admitted charged fit.|Mass unit|Thresholds|
|Quantum measurement|Moved. Check whether the fixed-vertex mass floor could hide in a conventional beta endpoint.|Live time|Tritium column|
|Statistical mechanics|Control. Even favorable orientations and noncommuting histories fail. No thermal abundance inferred.|Reheating history|Thermal volume|
|Strong and nuclear|Control. Check that no new color multiplet runs. No fresh proton or double-beta prediction survives.|Nuclear exposure|Lattice scale|

## LAW-0413 · Can a measured distance set family couplings?

[Ranking](studies/LAW-0413/ranking.md) · [Freeze](studies/LAW-0413/freeze.md) · [Theorem and parameter ledger](studies/LAW-0413/register.md)

Use the conditional information ruler of 0394, the charged matching table from 0412 and nominal MI=5.13974×10⁸ GeV. The primary adds three normalizations and one phase, the stress adds three independent widths. The placement and purity prescriptions are supplied. There is no accepted new number. Test emergent time and distance first in subsequent work, then their unifying consequence.

|Sector|Movement and falsifiable test|Duration source|Distance source|
|---|---|---|---|
|Gravity|Control. A rescaling of all profile lengths and widths cancels. No induced G or new static force.|External clock|No radius in metres|
|Vacuum and cosmology|Moved. Matching the top alone would put an active partner above 10 keV at tree level. Standard light-neutrino treatment fails.|Expansion history|BAO calibration external|
|Dark matter|Control. The heavy-light candidate couples actively. No cold sterile population or stabilization predicted.|Thermal history supplied|Free streaming needs cosmology|
|Clocks|Control. The appearance null survives arbitrary phases and time ordering. No rate follows from the ruler.|External phase standard|Beam baseline supplied|
|Distance|Deep. All 64 reductions recover two distances. The common triangle fails even with movable vertices under single Gaussian overlaps.|No time in estimator|Internal CMI from triples|
|QFT|Moved. A universal kinetic Gram would cancel the hierarchy. Independent canonical fields still fail.|Ordinary local evolution|Internal overlap only|
|Gauge and charge|Moved. A universal current and common exchange force a unit CKM entry. Data forbid it.|Gauge calibration|Matching scale supplied|
|Particles and masses|Deep. Three separate width choices still require every middle/light ratio ≤8/3.|Mass unit supplied|Family separations from records|
|Quantum measurement|Moved. A muon beam cannot produce electron flavor. Both published samples reject this.|Detector live time|External near/far geometry|
|Statistical mechanics|Moved. A thermal placement includes only two shapes. The second has degenerate masses.|No relaxation time derived|Discrete occupation energy|
|Strong and nuclear|Control. Co-location gives no QQQL suppression. Inherited gauge-only floor clears Super-K.|Exposure supplied|Hadron calibration|

## LAW-0414 · Does a directed record select chirality?

[Law and prior work](studies/LAW-0414/study.md) · [Adversarial tests](studies/LAW-0414/math414.md) · [Ledger](studies/LAW-0414/register.md)

Scalar time order fails the reflection gate. A distinct reciprocal quark hypothesis uses ten charged values at 5.13974×10⁸ GeV, a positive causal transfer and a supplied family identification. The qutrit loop tries to remove one weak phase. Neither route earns emergence credit.

|Sector|Movement and test that could fail|Time source|Distance source|
|---|---|---|---|
|Gravity|Control. Reflect every spatial coordinate. Future cones survive while the volume sign flips. No new Newton or short-range force.|Time orientation only|Metric embedding paired with its reflection|
|Vacuum and cosmology|Control. A uniform mixture across domains need not erase parity within one domain. No relic or neutrino sum to score against DESI.|Expansion history external|Domain size absent|
|Dark matter|Control. A passive loss channel has no independently propagating sterile pole. No mirror abundance follows.|Decay history absent|No wall spacing|
|Clocks|Moved. A causal arrow cannot fix parity. No tilt-to-mass law means the matched clock likelihood ratio is one.|Ordering plus supplied phase reference|No clock geometry derived|
|Distance|Deep. Source and receiver distances can differ. The old common triangle cap tightens to 1.137. One free side defeats the mass-ratio theorem.|Contact order|Two internal Grams|
|QFT|Moved. The new vertex preserves a positive tree determinant. The previous mirror problem remains.|Local continuum evolution|Four-dimensional EFT supplied|
|Gauge and charge|Deep. The reciprocal right current contradicts symmetric common-scale matching. Ordinary family anomalies cancel.|Matching convention|Breaking scale supplied|
|Particles and masses|Deep. Ten calibrated inputs permit the phase lift. A qutrit attempt to remove one is disfavored.|No new mass clock|Retarded internal transfer|
|Quantum measurement|Moved. A per-event parity reset fails. Tilting the branch is detectable in 258 ideal SWAP pairs.|Calibrated apparatus|Triple records|
|Statistical mechanics|Moved. Run-wide orientation and independent event signs have different predictions. The same-domain copy ties.|Domain persistence external|No correlation length derived|
|Strong and nuclear|Deep. Neutron EDM constrains the positive filter under real admixture. A two-phase rival cancels the entire effect.|Ramsey time supplied|Hadronic conversion supplied|

## LAW-0415 · Reversal and radiative stability

[Report](studies/LAW-0415/README.md) · [Prior work and mechanism](studies/LAW-0415/memory.md) · [Ledger](studies/LAW-0415/register.md) · [Agent B brief](LAW-0415-handoff.md)

|Sector|What changed and what could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. A reversal of bare records leaves a gravitational Pontryagin term free. Test the assumed discrete symmetry on the Planck operators below.|A true microscopic reversal must be added|Metric, cutoff supplied|
|Vacuum and cosmology|Control. Restoring the broken discrete symmetry after inflation risks walls. Reject an exact stable-wall history if its energy dominates.|Cooling history external|Domain size absent|
|Dark matter|Control. No oscillating source or cold relic follows. A verified common oscillating EDM and halo signal requires another field.|Coherence time external|Halo distribution absent|
|Clocks|Moved. Static conjugate domains predict zero drift. Independent reversals of order and the local memory test whether the signs lock.|Order alone, duration calibrated|No baseline inferred|
|Distance|Control. 258 two-copy SWAP trials can detect the old tilt. Conjugating the phase at fixed purity defeats this ruler.|Pairing gate supplied|Internal entropic ruler only|
|QFT|Deep. All four real reciprocal pencils acquire an angle. A positive ratio delays leakage. Test the next coefficient and matching terms.|RG scale independent of elapsed time|Local two-doublet EFT supplied|
|Gauge and charge|Moved. The heavy down singlet is anomaly free. Test the row deficit and three distinct right-handed mixing patterns.|Decay exposure supplied|Heavy scale inherited|
|Particles and masses|Deep. One odd amplitude predicts zero weak invariant. Two paths reverse its sign at fixed determinant. Demand the ten charged observables.|Order of contacts supplied|Family adjacency supplied|
|Quantum measurement|Moved. Signed neutron EDM and beta/kaon unitarity tests have different nulls. Recheck power after marginalizing the slope.|Ramsey clock external|Hadronic matching external|
|Statistical mechanics|Moved. A local ordered memory can be odd under true T. A common memory phase is removable. Test disorder and independent domain signs.|No arrow-to-duration conversion|Adjacency external|
|Strong and nuclear|Deep. The apparent neutron preference depends on the admixture width. Additional sources could invalidate both conversions.|Laboratory exposure|Nuclear matrix elements external|

Ten quark calibrations. Two reciprocal phases constrained by two real traces, four central branches. No canonical parity on any. A positive square root delays the strong phase, while the Hermitian control survives the restricted flow. Nine charged parameters in the single-memory test fail on the absent weak phase. Portfolio 15 supplied, 20 inclusive, one conditional, zero unconditional. No evidence preference for emergent time or distance. Manuscript on hold.

## [LAW-0415 companion](studies/LAW-0415-bridge/README.md) · 22 December 2026

Use the previous quark table and matching point. Grant real Y, one isolated row for the spectral test and a zero upper-right block. The neutron stress uses independent component vevs 100 M and a reduced cutoff 2.435×10¹⁸ GeV. The isotropic prior is exploratory. No added mass datum was predicted.

## [LAW-0416](studies/LAW-0416/README.md) · 22 December 2026

Two record partitions, a primary exchange and a supplied coherent map to a hard-mass down singlet. Nine charged inputs with equal paths fail. Releasing the amplitude ratio consumes the tenth. The separate current comparison fixes 1 TeV Yukawas, uses equal weights over isolated rows and a log-uniform 2–20 TeV heavy mass. The high-scale test inherits M=513974356.2636227 GeV. The bounded common-vector series and the rotated scalar vertices entail different assumptions. No new unconditional parameter or scale was derived.

## [LAW-0417](studies/LAW-0417/README.md) · 22 December 2026

Use the same charged inputs, positive branch and one hard heavy mass. Hold out the two larger lepton singular values, leaving the smallest free. Free-scale controls spend one extra continuous input. A neutrino-only reflection requires charged-sector breaking. Solar parameters from JUNO, reactor and atmospheric calibration from NuFIT 7.0. A massless lightest state and light exchange are additional conditions. Eight source digests and derived grid scores archived. No common likelihood across overlapping summaries.

## LAW-0418 · Matched split observations

[Protocol](studies/LAW-0418/protocol.md) and [transfer audit](studies/LAW-0418/data.md). Compare retarded beats with surveyed relay latency, common atomic endpoints and measured pulse sensitivity. Supply tP, c, axes, synchronous marks, reference frequencies and preparation conventions. The one-sided round-trip displacement factor is 8 tP L²/15 before the squared age filter. Undo the LVK wave overlap before fitting synchronous cross strain. Free correlated power or unknown instrument history can remove identification. A matched metric copy survives all calibrated channels.

## LAW-0419 · Cost, equilibrium and support

[Study](studies/LAW-0419/README.md). A cut trit fixes 4 ln 3 ordinary Planck areas conditionally. A square, one draw per crossing, full gain and a shared schedule remain supplied. Distinguish preloaded marks, controlled displacements and measured heat. The one-stream 1 K reset comparison uses the Delić total 2π×20.6 kHz in the 305 kHz mode. The O4a pressure conversion assumes a white force on one free test mass. CUORE supplies refrigerator capacity. Neither estimates universal heating. Temporal gates, spatial support, reservoir and work meters are external.

## LAW-0420 · Matched force and clock response

[Protocol](studies/LAW-0420/protocol.md) and [applied trace](studies/LAW-0420/finite.md). Supply a reciprocal trace vertex, 3+1-dimensional invariant vacuum, physical phase and mass standards, point geometry and separate tensor calibration or two scales. A direct scalar prediction cancels G in SI but needs c, ℏ, the force source and sensor normalization. A shorter-radius upper bound controls ideal spectral tails. A finite-duration implementation needs an additional ultraviolet control, such as a compact-pulse variance limit. Pulse shaping does not remove unknown support or environment stress.

## LAW-0421 · Matter metric and isotope calibration

[Plan](studies/LAW-0421/protocol.md) · [Inputs](studies/LAW-0421/inputs421.py) · [Published summaries](studies/LAW-0421/data.md). One massless unscreened scalar, either a common metric, just Λ₃ or just α. Unit nuclear mass factors first. Earth Fe/Si 1:2, solar H/He 3:1, nominal alloys. Cassini and the earlier null results were known. No independent drift limit on strength without a field velocity. Tabulated isotope masses, solar elimination, lunar and isotope design checks are retrospective extensions.

## LAW-0422 · Common marker and metric implementation

[Plan](studies/LAW-0422/protocol.md) · [Gate](studies/LAW-0422/gate.md). One topology, one common traversal, Kirchhoff junctions, equal local couplers and readout. A single delay τ gives SI frequency units to both descriptions. The wiring-bit example uses two leads with full complex calibration. The five-site design adds trusted spatial bounds, timing, side-information constraints and write-once records. None is derived. No experimental comparison scored after the stop decision.

## LAW-0423 · Fresh inputs and a finite latch

[Plan](studies/LAW-0423/protocol.md) · [Benchmarks](studies/LAW-0423/evidence.md). Retain 17 perfect rounds in 24. Distinguish a path-independent per-history cap, an expected total population, and an interleaved random energy audit. Signal probabilities .01, .05, .10 with 6000 attempts, abort on any audit failure and no retries of aborted campaigns. Independent switch, protected timing, complementary qubit measurement and trusted records are explicit. Acoustic reset and Delft summaries are contextual comparisons only.

## LAW-0424 · Finite microwave band

[Plan](studies/LAW-0424/protocol.md) · [Extension](studies/LAW-0424/extension.md) · [Data](studies/LAW-0424/sources.md). Measured 100 and 200 mm through S matrices at 201 frequencies, .50 to 2.50 GHz by .01 GHz. Padded by .90 in amplitude. Model shunt .3 pF, normalized conductance .01 and 5 ps each arm. Gaussian .01 quadrature SD on the difference and .005 RMS bias are assumed acceptance targets. Hidden choices committed before seed disclosure. No measured junction or switch, no hardware validation.

## LAW-0425 · Growth comparison closed before calibration

[Gate](studies/LAW-0425/gate.md) · [Resources](studies/LAW-0425/relay.md). Two marked tips, three arms each, two common roots, two private roots, synchronous release, independent uniform selectors, available reverse channels, one slot per section, unit retention and zero collision latency. No physical scales inferred. The same static apparatus can use the same inputs. No new laboratory score.

## LAW-0426 · Coupling across a disconnected graph

[Decision](studies/LAW-0426/gate.md) · [Model](studies/LAW-0426/bounds.md). Independent fair bit, fixed initial P sector, no signalling from its isolated block, any Q dynamics and charged off-diagonal operator norm integrated in units of ℏ. Constant-H examples supply amplitudes, detunings and named readout. No measured sector or spacetime calibration. No empirical origin score.

## LAW-0427 · Certifying a named channel

[Study](studies/LAW-0427/README.md) · [Detector](studies/LAW-0427/lab.md). Illustrative false positives .01–.03, true positives .90–.96 and .005 residual allowance. Requires independent readout calibration and stable trials. The time scale, ports, sign controls and retained-block rule are supplied. No data score.

## LAW-0428 · Equilibrated allocation and monitored repair

[Plan](studies/LAW-0428/gate.md) · [Fermions](studies/LAW-0428/matter-plan.md). Supplied eligible cycle, one active outgoing link, hopping J, staggered energies ±m, switch measure, filling and thermal ensemble. Independent dynamic test requires flip bound g and registered parity hazard κ. No hardware data. No origin parameters fitted.

## LAW-0429 · Fermions with all pairs eligible

[Opening decision](studies/LAW-0429/gate.md) · [Law](studies/LAW-0429/selection.md). Labelled equilibrium, real signs, hopping J, zero chemical potential and τ/J = 1/8 chosen to test degree 16. No valence or adjacency imposed in the main comparison. Separate probe attraction u/J = 8. No data fit.

## LAW-0430 · Growth and control inputs

[Opening](studies/LAW-0430/gate.md) · [Assumptions](studies/LAW-0430/README.md). Affine ball and positive dose, optional nonzero covariant generator, one or two children with split probability p, independent marks. Poisson design ρℓ = 16 at u = 1, 2, 4. Tree scales added after B's draft. No data fit.

## LAW-0431 · Seed selection and anonymous fusion

[Opening](studies/LAW-0431/gate.md) · [Device](studies/LAW-0431/selection.md). Rank-two coherent sector, common complementary phase, mean repeat probability plus λ per port. Four ports win for 0 < 9λ < sin²(δ/2). An added collision penalty h selects isotropy at reflection in the specified range. No duration calibration or photon equivalence derived.

## LAW-0432 · The message and particle tests

[Opening](studies/LAW-0432/gate.md) · [Relay](studies/LAW-0432/relay.md). Inherit the symmetric 0431 four-port reflection. Add on-site pair phases 0, θ, −θ on the three matchings, one spinless fermion mode per port, prepared supply M and optional irreversible local records. The perfect relay uses θ = 2π/3. No new calibration of clocks, photons or joules.

## LAW-0433 · Positive translations and isolation

[Gate](studies/LAW-0433/gate.md) · [Inputs](studies/LAW-0433/algebra.md) · [Laboratory design](studies/LAW-0433/window.md). Additive Hermitian controls, invariant ground state, nonnegative generators and a uniform localization margin are supplied. The one-pair design assumes filtered mass ≥ .4, mean ≤ .1 and margin < 1 in control units. No absolute clock or ruler.

## LAW-0434 · Independent displacement records

[Opening](studies/LAW-0434/gate.md) · [Composition](studies/LAW-0434/composition.md). Each sector supplies homogeneous continuous labels and an infinitesimal discrimination norm. A fixed channel transfers the full family. Sublinear repeated bias spread over the whole domain is the new hypothesis. The spectral extension separately requires positive energy and localized probes. No action unit, clock or ruler fixed.

## LAW-0435 · Finite controller

[Protocol](studies/LAW-0435/gate.md) · [Reference cost](studies/LAW-0435/controller.md). Independent additive occupations, exact basis transfer, arbitrary conserving unitaries, a pure controller, padding and a joint phase reference are explicit inputs. Distances are measured by retained interference. The 19-mode cycle ordering is supplied by correlated references. No clock or gate range derived.

## LAW-0436 · Blinded mechanism comparisons

[Eight fixed boundaries](studies/LAW-0436/gate.md) · [Three protocols](studies/LAW-0436/protocols.md) · [Decision script](studies/LAW-0436/decision.py). Single-design size .01, power .99 conditional on independent trials and calibrated rates. Unknown data have not been collected. Equipped-lab costs and schedules are assumptions. Neither time nor distance gains information against matched origins.

## LAW-0437 · Ternary gravity records

[Opening commitment](studies/LAW-0437/gate.md) · [Copper protocol](studies/LAW-0437/lab.md) · [Rule](studies/LAW-0437/decision.py). Three positive faces per crossing and unit redshift bias are supplied. An unbiased positive measurement and instantaneous feedback impose a local noise floor. Sixteen independent copper blocks, worst-case Gaussian SD 40 pW/kg, means at most 15 versus at least 80, high above 45. No hardware data. Verify thermal recovery and residual bias independently.
