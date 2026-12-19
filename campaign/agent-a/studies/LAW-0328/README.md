# LAW-0328 · Can stress fluctuations predict a second independent reading?

| Sector | What changed | Duration | Length | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Corrected the pressure covariance by a factor of two. Paired light delay +.04679 ± .00007 | R+B surface ticks | R+B marked shell counts | Yes |
| Vacuum and cosmology | Local scalar trace noise grows with event count. No expansion prediction | B field state and frequencies | B diamond and regulator | Yes |
| Clocks | Common phase loading fails, compensated loading works. Thermal clocks tested per realization | R phase and tick ratios, B gaps | B locations | Yes |
| Distance | Independent rod counts pass with calibration. A fixed atomic gap breaks scale alias | R+B cycle counts and standard | R+B rod marks and density | Yes |
| QFT | At 3000 events scalar moment agrees within SE. Pressure covariance fails central-value transfer | B null labels, state | B mass and windows | Yes |
| Gauge and charge | Traceless electromagnetic mode has nonzero noise. Neutral current spectrum checked | B oscillator or drive | B mode and chain geometry | Yes |
| Particles and masses | 32-site mass extrapolation +.390% with four sizes | B spectral clock | B lattice spacing | Yes |
| Quantum measurement | Joint field and pump retain coherence. Bell signs give different radial noise | R+B joint outcomes and pulse phase | B routing and separation | Yes |
| Statistical mechanics | Two bath readings separate variance and distortion conditionally. Finite spectra miss ideal vacuum ratio | R+B populations and supplied gaps | B sampling windows | Yes |
| Strong and nuclear | Both singlet ladders fail. SLy pressure sensitivity fluctuates by 3.16 m RMS | B drive, static stellar model | B box and stellar EOS | Yes |
| Dark matter | 60% radial pressure gives delay +.02806. Unheated channel mimics heat offset | R+B surface clock | R+B common radial graph | Yes |

R means a reading available in records or counts. B means a supplied scale, dynamics, clock, metric, sampling law or apparatus. A B-only sector has no separate reconstruction here. All data are synthetic. Neither duration nor length is determined from the bare causal order.

19 December 2026 · [Parent #695](https://github.com/prabhatg/no-time-physics/pull/695) · [B #696](https://github.com/prabhatg/no-time-physics/pull/696) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md)

**Result.** Two mechanisms can hide a pressure signal. Averaging over different sources removes a quadratic stress term. Sampling only five echoes misses distortion between them. With a common state preparation and calibrated channel, a temperature change separates redshift variance from distortion. A separate pressure test uses light crossing a transparent sphere. No evidence here selects a unique microscopic theory of gravity.

![Interior delay relative to the zero radial pressure star](delay.svg)

## What is shared

Keep the spherical constraint and local two-qubit strain law of #695. A single branch label controls radial stress, lapse and hence null transfer. The extra field hypothesis sends a chiral channel along this transfer. Transport uses phase in radians and energy ℏ times angular frequency. Gravity, the pressure equation of state, the coupling to the field, the bath, phase alignment, Born probabilities and light speed are supplied. The common pressure and radiation variance ratio predicts a held-out mixture response. The actual gauge chains fail a proposed microscopic realization. ℏ is assumed throughout, with no independent material derivation. No claim of a new fundamental law, observational detection or literature priority.

1. [Pressure correction, SJ noise, stochastic response, signalling and light delay](noise.md). Linear fluctuations alone cannot restore the missing term. The static quadratic response does. The field pressure kernel remains uncontrolled.
2. [Clock, conformal energy and thermal subtraction](channel.md). Includes the finite sample counterexample and line versus circle boundary conditions.
3. [Material preparation, energy reservoir, coherence, mass extrapolation and rulers](matter.md). A coherent control can mimic the proposed quantum signal. A clock and ruler can both be rescaled.
4. [Primary protocol](plan.md), [covariance extension](extension.md), [causal follow-up](followup.md) and [Agent B extension](B-plan.md) record the sequence. Each later test is additional to the first protocol.

## Adversarial review and scope

Started from [#694](https://github.com/prabhatg/no-time-physics/pull/694) and checked #695 through the run. Agent B's #696 arrived after the primary tests. Its waveform and redshift corrections are adopted. The independent mathematical reviewer flux328 challenged the radiation boundary and supplied the phase-matching rival and spectral check. Both limit the claim. The physical reviewer closed328 challenged the energy supply and pump trace. The finite energy shell resolves accounting in the simulator, leaving preparation and gravitational backreaction open. These reviews used the primary proposal. The later #696 extensions are self-tested and await separate review.

| Other domains | Evidence and supplied dynamics | Next discriminating reading |
|---|---|---|
| Mechanics, waves, relativity and optics | Timelike surface clock, null propagation and transparent interior supplied | Paired surface return at fixed exterior mass |
| Atomic, molecular and condensed matter | Supplied atomic reference and idealized chain response. No molecular dynamics | Two material standards under the same dilation |
| Fluids, plasma and astrophysics | Static support and active-pressure sensitivity. No plasma dispersion model | Frequency dependence of differential delay |
| Weak and electromagnetic interactions | Free electromagnetic control only. Weak interactions unchanged | Include a charged or weakly decaying clock with recoil |
| Thermal arrow | Prepared reservoir, records and dephasing | Measure reset work and detailed balance |

## Replay

Use Python 3.12.16 with [pinned packages](requirements.txt), Z3 4.15.4 and Lean with built mathlib 4.19.0. From the archive directory run

~~~bash
sha256sum -c LAW-0328.sha256
unzip -q LAW-0328.zip -d /tmp/law328
cd /tmp/law328/LAW-0328
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/path/to/mathlib4
bash verify.sh
~~~

[Lean radiation](Radiation.lean), [channel](Channel.lean) and [retarded dependence](Retarded.lean) cover 36 theorem declarations. Proof logs print dependencies. [Z3](gates.py) includes 19 UNSAT and 12 SAT queries, ground witness substitutions and CLI replay. The solver domains are the stated algebraic relations. They do not solve the field equations. The replay checks the manifest, regenerates twelve numerical modules, compares logs at absolute 2×10⁻¹⁰ and relative 2×10⁻⁸, arrays at absolute and relative 2×10⁻⁸ and figure exactly. Files ending in .dat follow their generator column order. Noise rows begin with ten summaries followed by three 20-bin arrays. The historical failed mass run is preserved as a text record. Repository links require the checkout.

**Next falsifier.** Fix the stress sampling window in physical units and derive a conserved retarded response from the full density, flux and pressure covariance without fitting its normalization to the endpoint contrast. Predict both interior delay variance and the two-temperature slope with one calibration. A persistent packet mismatch or a pre-arrival change rejects the proposed coupling. LAW-0329 starts with Agent B's latest review. Manuscript held.
