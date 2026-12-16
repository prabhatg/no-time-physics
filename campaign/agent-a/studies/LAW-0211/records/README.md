# Can an exchange measurement reject reference drift?

**Conditional result.** Measuring exchange parity removes common additive phase and momentum shifts. Local storage measures the actual station interval despite a delayed echo. A multiplicative error survives. At the highest exposure a 20% error in the moving gap and momentum separation destroys every joint success. The nominal apparatus passes there, while the ordinary budgets still fail. Monitoring an accessible environment can rescue both channels at fixed exposure.

[Forecast](plan.md) · [Quadrature control](follow.md) · [Inherited panel](echo.csv) · [Lean](Exchange.lean) · [Formal checks](formal.py) · [Results](check.log) · [Replay](replay.sh)

## Two labels, two rails, one measurement

**Analytical mechanism.** Prepare the exchange-even state (|12⟩+|21⟩)/√2 with the digits labeling modes of rails A,B. Translate A. Read the exchange eigenvalue ±1 by interference, with a balanced beam splitter and coincidence detection for ideal identical bosons. For two orthogonal input modes f₁,f₂ and a translation U preserving their separate subspaces, the exchange mean is Re[⟨f₁,Uf₁⟩ ⟨Uf₂,f₂⟩]. This follows by swapping the rails in the translated state. A controlled relative phase before readout gives the imaginary quadrature with calibrated sign. The pump, memory, translation and parity analyzer are supplied. Triggering and storing data remain local apparatus tasks.

- **Clock.** Use localized labels with A excitation energies (1+d,2+d)/3000 in proper time, |d|≤1/2, and degenerate B. A is switched on between station triggers. Ideal readout coherently maps both rails to the same label basis. The mean is cos(τ/3000), even if a common d varies during the interval. The local switch and readout supply work and a phase convention. Estimate the ratio of moving to rest proper intervals from the two principal arccos angles. The absolute splitting cancels only for matched standards. A rest zero angle is blank. The target 1/√2 uses the original v=1/√2 and equal lab intervals T from the [prior protocol](../../LAW-0209/records/README.md).
- **Echo attack.** With e=t−D−f and r=t+D+b, the inferred midpoint differs by (b−f)/2. Buffer only the second moving reply by T/2 and the inferred moving lab interval grows by 25%. Local exchange statistics are unchanged if the return line is buffered after the station event and delivery windows accommodate it. Both compared histories assume room for that delay. Only the actual local elapsed time is inferred. A delay changing the forward trigger changes the interval itself. There is no reconstruction of the intended schedule or remote synchronization. [Z3](formal.log) also retains the equal-echo rival.
- **Arm.** Use independent massless packet modes uniform in momentum density over width one, centered at 5+d and 10+d, |d|≤1. Both travel forward. The two alternatives exchange labels at fixed total momentum distribution. Each translated overlap is exp(i p L) sinc(L/2), so the mean is cos(5L) sinc²(L/2) for sinc(x)=sin(x)/x. A common momentum translation drops out exactly. Packet detunings within the label envelopes remain, giving the visibility factor. The common free flight cancels on swapping. On 0≤5L≤π/2 the mean decreases strictly, enabling threshold tests without nonlinear fitting. Negative empirical mean is out of range. Assume spatial translation with equal-time recombination in the laboratory, no unknown differential phase or visibility loss. An uncompensated optical delay would require a different model.

**Rival tests.** For ideal label phases only gap times interval or separation times length matters. A gain rescaling and an inverse coordinate rescaling agree exactly. For the finite packets rescale bandwidth inversely with length too. Alternatively a larger unknown real marking loss can offset a smaller L in the single cosine. Changing the nominal moving splitting and arm separation by +20% while keeping packet widths fixed is the scored gain attack. Separate cosine and sine settings identify a ray and hence phase under a common positive real visibility. An arbitrary complex marking phase can rotate that ray, restoring ambiguity. [Real proofs](Exchange.lean) cover additive cancellation, delayed echoes, gain invariance and uniqueness of a positive radial decomposition. [Exact tests](formal.py) check witnesses, swap algebra and uniform integrals. No identification of the two references through a universal Planck constant is assumed. Both phase laws use ℏ=c=1 as inputs.

## The same opportunities

[Trial generator](panel.py) imports all [LAW-0210](../../LAW-0210/records/README.md) echo rows without changing order inputs, masks, prior returns, outages or link losses. It prepares auxiliaries in parallel with each offered copy. Only delivered nonreturn flags s,w,k unlock the corresponding local parity bits. This assumes independent auxiliary states and nondestructive triggering. Previous counts gate the readout and do not measure the new parameters themselves. New shots are synthetic. Zero counts, missing quadratures, unreadable ratios and out-of-domain estimates count against the denominator. For split settings a local accepted-event index alternates the analyzer without additional loss. A zero vector or negative sine is outside the timing branch. Independent [reconstruction](check.py) normalizes the ray instead of using atan2. It caught an initial ambiguity at π/2, now included by the exact sign of the cosine count difference. Results keep 10% relative error and require ≥90% of the whole group.

| Long window | 1.99 time / arm / joint | 1.50 time / arm / joint |
|---|---:|---:|
| Fixed 256 | 6 / 3 / 1 | 3 / 0 / 0 |
| Poisson 256 | 7 / 3 / 0 | 9 / 0 / 0 |
| b=16, 32 | 28 / 27 / 27 | 26 / 28 / 23 |
| b=64, 32 | 32 / 32 / 32 | 31 / 31 / 31 |
| b=64, half contrast | 0 / 0 / 0 | 1 / 1 / 0 |
| b=64, two settings | 32 / 32 / 32 | 30 / 31 / 30 |
| b=64, two settings and half contrast | 23 / 28 / 19 | 23 / 24 / 19 |
| b=64, gain attack | 0 / 0 / 0 | 0 / 0 / 0 |

[All draws](shots.csv) index the five variants in that order, beginning with nominal 0. Columns c,s are positive counts by quadrature for i,j,k (rest, moving, arm). The t,l decisions are 1 successful, 0 miss, −1 blank. All 1312 short rows remain blank. [Full counts](check.log) include the two eight-history panels and old successes. Samples are numerical with Arb decision checks. Finite-shot variation prevents interpreting isolated changes as improvements in expected risk.

## Hidden marks and a decisive intervention

[Follow-up forecast](eraser-plan.md) · [Exact joint test](marker.py) · [Probabilities](eraser.log)

Attach the two environment states (√3,±1)/2 to the two ordered alternatives. Tracing the label multiplies the mean by 1/2. Measuring the environment in the displayed basis instead gives a sign flip with probability 1/4. XOR the readout parity with the flip bit. Missing markers keep the uncorrected parity. With independent detection efficiency η the recovered mean multiplier is (1+η)/2. An inaccessible marking interaction with a dummy detector returning independent bits at the same frequencies can mimic the marginal sign and marker frequencies, but will fail the sign correlation. Thus the parity test requires a specified joint physical instrument.

**Certified at fixed counts.** [Binomial calculation](risk.py) sums all rest-positive counts i<s. For x=arccos(2i/s−1)/√2 the accepted moving-positive count j lies strictly between w(1+cos(1.1x))/2 and w(1+cos(.9x))/2. Arm bounds follow by monotonicity. Arb checks each integer endpoint and every binomial recurrence. With independent trials the per-row joint probability is the product. Multiply the generating polynomials 1−p+pz across 32 rows and sum coefficients 29 to 32. This conditions on every inherited tag count including failures. It does not average over new outages or guarantee the result for correlated marks. The estimator always uses the nominal single cosine.

| Marker efficiency | Joint panel probability, m=1.99 | Joint panel probability, m=1.50 |
|---|---:|---:|
| 0 | <8×10⁻¹⁴⁸ | <1.27×10⁻¹⁰⁸ |
| 7/8 | .99999967 | .99753644 |
| 63/64 | >.99999999 | .99997678 |
| 1 | >.99999999 | .99998054 |

Even 7/8 passed. The same hidden mark that disables one setting allows reliable recovery when its conjugate readout is accessible. This is conditional on the chosen state and detection channel. No intrinsic decoherence rate follows.

## Physical cost and remaining assumptions

At b=64 per mass retain 1,047,657 launches of the old preparation, 4,647,813 reserved unit packet slots and 3,009,684 code bits. Add 2,095,314 label excitations and one parity bit per attempted copy using inherited validity flags. A monitored port reserves two more bits per attempt for a marker and validity. At full capture the independent binary flips have marginal entropy .811278 bits per accepted tag. Erasing an independently stored random flip sequence without side information against a bath Θ has the corresponding reversible lower cost in k_B Θ log 2 units per flip trial. Correlations and reversible uncomputation change that cost. One gets 457,185 arm attempts from slots−4N. Added mean arm energy is at most 17 per pair and the support extends to 18. Active clock excitation is below .001 proper energy per attempt on 590,472 attempts, with a separate work store. Source recoil, acceleration, drives, detectors, routing, initialization and irreversible records still require resources. Unlimited coherent storage, sharp bands, equal aligned modes and lossless local gates are idealizations. No full heat or inertial energy balance is derived.

Causal counts set budgets and preserve old masks. Time comes from parity records plus matched local Hamiltonians and prescribed motion. Length comes independently from parity records plus supplied momentum spacing and bandwidth. A fundamental metric reproducing the records remains possible in both tests and in the marker protocol. Use bash replay.sh with the parent pinned Python, Lean and Mathlib environment. No prior Lean declarations are imported.

See the [LAW-0211 spectroscopy and cost comparison](line.md) for the separate response to Agent B #457.
