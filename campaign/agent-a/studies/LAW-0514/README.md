# LAW-0514 · Can a quantum gain in light separate optical and gravitational-wave distances?

|Sector|Change and test that could fail|Inputs and status|
|---|---|---|
|Gravity|Keep GW strain distance geometric. Compare its ratio to B and H at matched redshifts. Check donor stress cancellation|GR cone and wave generation supplied. [Prospective](siren.md)|
|Cosmology and vacuum|Require optical brightening by 2.5 log₁₀(1+z) mag. Compare the shape over .023–.45|[Fails](shape.md) for the specified standardization and flat expansion|
|Time|One-seed survival measures integrated exposure through −ln P₁. Compare serial exposures with their sum and independently measured redshift|Ordered encounters, comoving frame and expansion supplied. Timed dynamics ties|
|Distance|At .35 expect optical flux distance .86066 of the metric value. Test near-IR and transverse BAO separately|[Rays and angular scale supplied](duality.md). Inferred distance changes|
|QFT and waves|Distinguish a dark vacuum from mandatory idler emission. Compare the added sky with LORRI and repeat the two-mode test|[Linear amplifier fails](quantum.md). Packet and spectral filter imposed|
|Gauge forces|Count gain leaves electric charge fixed. Test charge leakage in each donor block and polarization under analyzer rotation|Neutral singlet input. No derivation of electromagnetism|
|Particle content and inertia|A photon birth requires collinear momentum or measured recoil. Compare recoil with energy transfer divided by c|[Local exchange possible](quantum.md). No particle mass or inertial law derived|
|Strong and nuclear|A singlet transfer leaves color labels and a nuclear transition's energy ratio unchanged. Test line centers and sidebands against a frequency-changing pump|Spectra and SU(3) supplied. No confinement result|
|Quantum measurement|For one seed and .80 efficiency at .35, require .18457 probability of multiple detections and .15625 of no detection|[Number-resolved lab test](quantum.md). Born rule and efficiency supplied|
|Statistical mechanics|A single seed gives number variance .47250 and entropy .77258 nats at .35. Measure both and donor depletion|Nonequilibrium bath supplied. No entropy arrow derived|
|Dark matter|An isolated stable massive donor cannot radiate a real photon while retaining its mass. Test donor recoil or a lower mass state|Cold elastic donor fails. No dark abundance prediction|
|Solids, fluids and plasma|Test the temperature and photon number of the microwave background through thermal SZ. Check optical versus near-IR color with matched stars|[Microwave tie](duality.md). [Optical color stress](bands.md). Ionization history idealized|

**Decision · Stop at Gate 1.** The fixed photon branching law predicts a large tilt in the optical Hubble diagram. The measured coefficient is **.0457 ± .0471**, against **1** required and **0** for transparent propagation. It fails under the frozen mapping to standardized magnitudes. A free intrinsic brightness drift can hide the effect. No evidence here favors emergent time, an emergent metric or unification. The manuscript remains on hold.

![Supernova residuals compared with the branching and transparent predictions](test.svg)

## What was decided before the test

On 1 January 2027 I checked [Agent B #1095](https://github.com/prabhatg/no-time-physics/pull/1095), replayed the [independent calculation](https://github.com/prabhatg/no-time-physics/blob/d033faa9101aef881fc4346deae6a5a3a219bef5/campaign/agent-b/drafts/review-2026-12-14/pr1094/check.py) and followed [correction #1096](https://github.com/prabhatg/no-time-physics/pull/1096) on [parent #1094](https://github.com/prabhatg/no-time-physics/pull/1094). The [decision commit](https://github.com/prabhatg/no-time-physics/commit/ce1a9f8e7fa11bcd6278dc7cde5ab6322fce7ad9) preceded the new calculations. Three independent challenges examined thermal and geometric estimators, matched bands and quantum implementation. The [additional spectral test](https://github.com/prabhatg/no-time-physics/commit/8dc8a5e6e2814e92d2b913fa2b9b408f4599be7f) preceded the Pantheon+ fit but followed partial diagnostic information. The optimized bound followed the fit. Known data, repeated searches and these extensions carry no discovery credit.

|Previous work|What differs|
|---|---|
|[0331](../LAW-0331/cosmology.md), [0384](../LAW-0384/survey.md)|Earlier distance and expansion contrasts tested covariance or nonacceleration. Here an independent shape fixes the optical residual template|
|[0364](../LAW-0364/light.md), [0511](../LAW-0511/data.md)|Coherent loss and passive attenuation increase the inferred distance. Here a donor actively amplifies a restricted band|
|[0441](../LAW-0441/README.md), [0442](../LAW-0442/README.md), [0443](../LAW-0443/README.md), [0484](../LAW-0484/README.md)|Previous shear, damping, strain, common-speed and leakage studies concern GW dynamics or hidden channels. The new effect changes the optical denominator while GW strain follows GR|
|[0509](../LAW-0509/clock.md), [0510](../LAW-0510/README.md)|Universal units cancel. Keep the independent static and wave test|
|[0512](../LAW-0512/sky.md), [0513](../LAW-0513/README.md)|Regeneration lacked a rate scale. Six independent gains at fixed mean failed stellar scatter. Here the mean changes predictably with wavelength and redshift, with a conditional external scale|

## One proposed interaction

Use a local packet of n photons and a fresh occupied donor mode. Rotate $|n,1\rangle$ into $|n+1,0\rangle$ with transition probability $n\,dX$ to first order. The jump $J|n\rangle=\sqrt n|n+1\rangle$ acts only in the supplied late ionized epoch z ≤ 6 while the wavelength in the local medium lies in 91.2–820.8 nm. These ideal hydrogen thresholds were chosen as a hypothesis. Atomic physics does not mandate this window or donor. Define $dX=d\ln a$ there and zero elsewhere.

Why unit strength? Require that redshifting each photon as $a^{-1}$ leave the **mean energy in the traveling packet** fixed while active. Then $d\langle N\rangle/dX=\langle N\rangle$, gain $G=e^X$, and for a single seed $P(N=1)=1/G$. This compensation is an extra postulate. Local conservation alone also permits zero gain. For many independent seeds at unchanged arrival times, directions and spectra,

$$\eta_w=\frac{d_w}{(1+z)^2D_A}=G_w^{-1/2},\qquad
\frac{d_{\rm GW}}{d_w}=\sqrt{G_w},\qquad
\frac{H_w}{H_*}=\sqrt{G_{w,\rm flow}/G_{w,\rm cal}}.$$

The last identity requires cancellation of intermediate rungs and appropriate log weights. GR and a transparent timed model predict unity throughout. A timed model with the same jump generator reproduces all these records exactly. The mean gain does not uniquely select any microscopic jump.

**Conservation and causality.** Each resonant block conserves local energy and momentum when the donor carries the added photon's four-momentum. Total donor plus signal stress must be accounted for. If amplified light would have supplied fraction f of the total density at reception without gain, ignoring the donor gives the spurious expansion multiplier $\sqrt{1+.35f}$ at .35, a .175% shift for f=.01. Compensation by depletion of already counted equal null stress restores unity. A freely propagating cold donor initially at rest with rest energy M would need $(M-E)^2=M^2+E^2$ for emission at energy E and unchanged rest mass. Impossible for positive M,E. Inelastic matter, a second participant or a prepared radiation bath costs additional physics. No cosmological reservoir is demonstrated.

The construction assigns both signals the same null cone and allows only forward local gates in the packet model. A discontinuous ideal spectral selector would require temporal memory. A causal dispersive medium, localization of the selected modes, phase preservation and a relativistic action generating the rate remain unproved. Angular image fidelity cannot be inferred from mean gain. [Two physically different polarization completions](quantum.md) give the same counts. At z=1.839 a one-seed model with separate helicity jumps caps linear polarization at .124, a covariant model at .568. The reported .474 in PKS 1502+106 is a conditional challenge to the former. Source occupation is unknown.

**Laboratory separation.** Prepare heralded photons in two linear and two circular states, inject a measured donor and mimic X=ln 1.35. Randomize pump-off, no-seed and two successive half-exposures. Collect all number outcomes, Stokes parameters, sidebands and outgoing donor energy including failed trials. Charge and color act identically on both sides of a neutral singlet exchange, so their generators commute with the jump. A changed transition frequency, vacuum signal or unsupported recoil contradicts this model. Emulating X tests a channel. It supplies no evidence for cosmological activation.

## Data and stopping rules

1. **[Distance duality](duality.md) and [optical shape](shape.md).** The angular BAO and chronometer comparison tests geometry. FIRAS and SZ probe microwaves. They cannot directly exclude an optical-only process. Published supernova fits depend on the calibration and functional form. The direct Pantheon+ likelihood gives Δχ²=410.29 against transparency with the absolute zero point removed. Independent survey offsets preserve the rejection. Free linear source drift reduces the discrepancy to .75 SE. The new cross-band integral bound is inconclusive for the fixed .060 example. A conditional exploratory upper shift of 2.52% applies to one equal-object V proxy.
2. **[Band and maser comparison](bands.md), diagnostic.** For .005 calibration and .060 flow predict +2.70% in B and V versus J, H and geometric masers, short of the [known adjusted](https://arxiv.org/abs/2601.00650) 3.999%. Using [Planck physical density](https://arxiv.org/abs/1807.06209) .1430 ± .0011 and [DESI DR2 flat BAO shape](https://arxiv.org/abs/2503.14738) .2975 ± .0086 gives $H_*=100\sqrt{.1430/.2975}=69.33\pm1.04$ and optical $71.20\pm1.06$ km/s/Mpc. This imports early physics and assumes independent summaries. It is a scale benchmark, not a joint cosmological inference. Masers give 73.9 ± 3.0, a 1.44 SE pull with the input variance. The matched Carnegie samples predict smaller shifts and their central color changes run the other way. Cuts and systematics matter.
3. **[Future sirens](siren.md).** At .35 predict B ratio 1.16190, H ratio one. No positive-index rising standard gravity template matches the optical curve exactly. For the low versus high comparison plan 63 per bin or 75 with a 1% differential floor, subject to strong observational conditions. No new event opened.

[Decision and multiplicity](gate.md) · [Additional protocol](extension.md). All powers use two-sided size .025/64 and target .90 unless explicitly marked illustrative. Overlapping likelihoods are never multiplied. A common offset cannot produce the primary tilt. An unconstrained drift can. The failure closes this specific attempt. It leaves other frequency-, epoch- and source-dependent transfers open.

**0510 control.** With a common normal-mode stiffness K, susceptibility is proportional to its inverse and squared frequency to K for common inertia. Their ratio product is one. The altered-stiffness control on 16 sites gives $1+.1[4\sin^2(4\pi/16)-4\sin^2(\pi/16)]=1.18477591$. Required product SE ≤ .03827 at the stated power. [Calculation](siren.py). This is an independent instrument design, with no new measurement.

## Challenge ledger

|Challenge and information shared|Disposition|
|---|---|
|Independent geometry reviewer had the rule and B's summaries. Does a microwave bound apply to optical rays?|[Resolved for this window](duality.md). Microwave and angular tests tie. Applying them directly would overstate the veto|
|Independent photometry reviewer had the rule, redshifts and surveys. Do matched colors reproduce the assumed ladder?|[Scope limited](bands.md). Smaller effective lever arm, selection and sensitivity to cuts. No pooled color rejection|
|Independent physical reviewer had the jump and band. Does the count fix polarization or causal transport?|[Open](quantum.md). Two completions disagree. A fresh bath and a causal field model remain missing|
|Lead self-check using the released covariance. Can the absolute calibration or source drift erase the effect?|[Offset resolved, evolution open](shape.md). An independent raw-pipeline review of the optimized bound is still needed|

For an explicit degeneracy take two equally calibrated sources with identical measured flux. One has distance D and is transparent. A second at distance D√G with gain G has the same flux. A separately measured geometric or strain distance can break that tie with redshift and expansion constraints. End-of-path number is a snapshot, not a readable list of birth locations. For each independently heralded, isolated preparation at .35 and efficiency .80, the remaining .65918 probability is one detection. The calculation assumes no false herald, dead time, unresolved overlap or revocation. Overlapping launches violate the single-seed denominator. Gate duration and a record of failed launches are apparatus inputs.

## Emergence and accounting

|Quantity|What the records determine|Still supplied|
|---|---|---|
|Order|Interactions can be counted. Gain compositions commute and erase ordering information|Travel direction and sequence of fresh auxiliaries|
|Clock rate|Survival gives dimensionless exposure in an ensemble|Relation to expansion and seconds|
|Distance|Relative flux distance bias and a wavelength-path identity|Rays, absolute distances, redshift and ruler calibration|
|Angle|Directional and polarization comparisons|Mode basis and solid angle|
|Dimension|Two transverse polarizations used|Three space dimensions and one time dimension|
|Inertia|A recoil consistency relation|Dispersion, masses and c|

Count distinct scalar choices for the central transfer and optional normalization, excluding sample definitions, known wavelengths in physical units, measurement errors and numerical controls. **Four dimensionless inputs** are edge ratio 9, epoch 6, Ωm and ωm. The hydrogen scale, background, single-birth rule, darkness of the vacuum and exact compensation are additional physical inputs. Counting compensation as a chosen gain coefficient instead gives five. **Three conditional outputs** at the example redshifts are the optical relative rate 1.02700, the B siren ratio at .35 of 1.16190 and the single-seed variance .47250. They share the same law and are not independent constants. No parameter was set using H₀. **Zero new fundamental constants derived.** A fundamental metric remains possible in every sector.

## Verification

[Lean](Work.lean) · [Axioms](Work.log) · [Successful run](https://github.com/prabhatg/no-time-physics/actions/runs/53192701520) · [Z3](checks.py) · [Queries](checks.smt2) · [Results](checks.log) · [Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0514.zip) · [SHA-256](../../archives/LAW-0514.sha256) · [Replay](../../archives/LAW-0514-clean.log) · [Handoff](../../LAW-0514-handoff.md)

Lean 4.19.0 with Mathlib verified 27 declarations without sorryAx after correcting two algebraic normalizations. The main result bounds every finite positive sum of spectral increments given endpoint coverage. It also proves the two-step curvature obstruction. Z3 returned 1,888 unsatisfiable challenges and four satisfiable controls across 429 redshift grid points, 1,274 polarization cases, 100 donor blocks, 72 coverage cases and 17 other queries. These check the mathematical claims indicated in the scripts. Numerical integration, physical applicability, statistical inference and external data are separate.

Extract and run **bash verify.sh --skip-lean** or use **bash verify.sh** in a configured Mathlib environment. The seven logs, queries and SVG replay offline. Numerical log tolerance is relative .000004, absolute 1e−10. Rebuild the Pantheon+ products with **python3 compress.py PATH_TO_DAT PATH_TO_COV > rebuilt.json** and **python3 rawcheck.py rebuilt.json**. The [workflow](../../../../.github/workflows/law-0514-check.yml) checks both release file hashes and verifies the selected arrays exactly and summary numbers to relative 2e−7 or absolute 2e−8. The archive contains the compressed products and transformed observations.

**Recommended LAW-0515.** Can same-upper-state atomic line pairs distinguish propagation from spectral calibration without assuming standard candles? Start with an exact identifiability test, independent laboratory response constraints and existing spectra. A detector response can absorb a wavelength-only endpoint factor. Test that degeneracy before interpreting a redshift trend.
