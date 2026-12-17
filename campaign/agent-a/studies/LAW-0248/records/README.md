# Can a clock reduce the record cost?

**Conditional answer.** Yes in number of inputs for one binary test. A clock changes what is accessible. With an ideal 1550 nm optical memory, the construction uses **2.030 × 10⁵² signal photons** rounded up, compared with the prior necessary **9.55 × 10⁵⁵ expected baseline marks** in the passive Poisson model. Even arbitrary parallel entanglement in the specified loss channel still needs **over 2.866 × 10⁴⁹ photons**. No physical apparatus is demonstrated. These are distinct resources and neither number measures net dissipated energy.

[Protocol](plan.md) · [Lean identities](Active.lean) · [Axioms](Active.log) · [Arb and Z3](active.py) · [Results](results.log)

This internal adversarial review used the LAW-0247 arms report and the same illustrative full-halo perturbation. The active evaluator and loss analysis are separate. They test against flat space, without the earlier multi-line guarantee or any claim to derive a halo abundance. All probabilities below are synthetic.

## The extra observable

Supply the homogeneous Jordan line element a²(−c²dη²+dx²), comoving reflectors and a(η)=1+ε cos(Ωη+φ). The signal ε=7.65 × 10⁻²⁹ is the inherited full-halo benchmark. Put ΩL/c=1 at L=36.33 μm. The unknown phase is common to the two simultaneous probes. Conformal return times are 2nL/c, n=0,…,3 in either universe. **Every return order alone agrees.** A colocated memory with angular frequency ω=2πc/(1550 nm) stores an excitation after return n until return 3. Assume ideal prompt switches, phase-preserving writes, identical final modes, no recoil information and no unknown dispersion. A null ray carries the emitted phase in geometric optics. The stored component evolves through ω times the local proper interval. Up to a common phase and sign its path phase is

    F(n)=A+Bn+q ε [sin(2n+φ)−sin φ],   q=ω/Ω=147.269756…

This follows by integrating a from emission to return n. A and B may include static optical and reflection phases. The readout requires phase memory through 0.727 ps and supplied trigger pulses to mark returns, with their own delivery assumed perfect. This is an effective single-mode path model. Finite packet width, redshift-dependent mode mismatch, mirror motion, refractive response, pump costs and the coupling of an actual stored oscillator to a changing metric need independent calibration. The 1550 nm oscillator, ℏ, c and arm preparation are inputs. Comparing two identical local rates without a delayed path would cancel the universal rescaling.

For probe j=1,2, coherently superpose N labelled pairs each allocated (j−1,j+1) trips with the alternative allocation (j,j) for every pair. Relative phase per pair is

    Dⱼ=F(j−1)+F(j+1)−2F(j)=−4q ε sin²(1) sin(2j+φ).

The affine part vanishes. The two squared sine terms sum to 1−cos(6+2φ)cos(2)≥.583. Thus at least one |Dⱼ| exceeds 1.72279 × 10⁻²⁶ rad. Lean proves the affine cancellation and both trigonometric identities. Arb checks the cosine and phase bounds. Z3 excludes hiding both gates after the identity. At zero launch phase the first magnitude is 2.90148 × 10⁻²⁶ rad.

## Delivery and a decision

Each round has one leakage contact per photon, in the delayed or stored channel. Model the contact by a beamsplitter of intensity transmission τ=199/200 with a fresh vacuum port. A one-photon state transforms to a transmitted component of amplitude √τ plus reflected amplitude √(1−τ) with orthogonal output. Three contacts give survival p=τ³. Distinct environment modes for different paths make an erased label inaccessible. τ is an assumed hardware parameter. Loss is derived for these contacts, with no other source of error. Independent path labels and fresh environments matter.

At return 3, project retained probes onto the symmetric and antisymmetric superpositions of the two allocations. A missing photon gives a separate erasure flag. Loss flags are counted against the entire launch budget. Under flat space there are no antisymmetric outcomes. Under signal each probe has unconditional antisymmetric probability p^(2N) sin²(NDⱼ/2). Per paired launch at least one probe has probability at least w=p^(2N) sin²(Nd/2), where d uses √.2915 for the minimum guaranteed sine. All arguments lie well inside the monotone part of sin² in absolute value. Use M=ceil(log(100)/w) paired launches and announce signal if any antisymmetric result appears. The false negative probability is at most exp(−Mw)≤.01 by independent fresh probes. Even if φ varies between launches, this works whenever the two probes share it within each launch. Under the ideal readout the false positive probability is zero. No timestamps enter this bit.

| N | Probability of no loss per probe | Guaranteed w | Paired attempts M, rounded | Total photons 4NM, rounded |
|---|---:|---:|---:|---:|
| 1 | .97037 | 7.20018 × 10⁻⁵³ | 6.396 × 10⁵² | 2.558 × 10⁵³ |
| 33 | .37066 | 2.99504 × 10⁻⁵⁰ | 1.538 × 10⁵⁰ | 2.030 × 10⁵² |

Arb certifies the best conservative budget over N=1,…,100 at 33. One elementary pair already needs coherence. The entangled packet improves the cost by a factor 12.6. Even the latter represents 2.60 × 10³³ J summed incident photon energy, excluding the reference, resets and source. A fixed launch cap always produces a decision here, including a default flat outcome for total erasure. If a missing launch trigger cannot be flagged, this protocol has no such guarantee.

## Why loss prevents arbitrary gain

**Analytical channel bound.** Allow P labelled photons in any joint input with noiseless ancillas, each photon using the four-path phase channel once in parallel. Assume no additional observations, leaks into independent inaccessible ports, and erasure to a common flagged state. Each signal path adds a phase δ of magnitude ≤2qε, using the physical storage interval relative to echo 3. Purify the erasure channel by keeping a copy of the lost label in the environment. The overlap operator between flat and signal is diagonal. On loss choose an environment phase −pδ/(1−p) relative to flat, which does not change the accessible density matrix. A diagonal entry is then

    k=p exp(iδ)+(1−p) exp(−ipδ/(1−p)).

Its modulus is at most one. The linear terms cancel. Integrating the second derivative of exp(ix) twice bounds |exp(ix)−1−ix| by x²/2. Hence |1−k|≤b=p(2qε)²/[2(1−p)]. The tensor product has entries within Pb of 1 by telescoping. Its expectation on an arbitrary purified input remains in this disk by convexity. For overlap z the trace distance between the two pure outputs is √(1−|z|²), by diagonalizing their difference on their span. Discarding the environment and measuring cannot increase it. The squared distance is therefore ≤2Pb. The two decision probabilities must differ by at least .98, yielding

    P ≥ .98² (1−p)/[p(2qε)²].

Lean proves the loss coefficient identity, product bound and terminal quadratic inequality. The purification, optical model and contraction argument are analytical. Arb evaluates this floor and the factor 708.16 or less between floor and protocol. The bound does not cover arbitrary feedback, shared losses, access to environment ports or extra physical records.

## Sensitivity and failure modes

* The [optical phase experiment](https://arxiv.org/abs/2111.09756) reported Fisher information 15.8(6) rad⁻² per photon with about 11% total loss. The central inverse square root is about .252 rad per square root photon, **1.46 × 10²⁵** times d. A direct single-phase transfer at unit signal-to-noise would need about 2.13 × 10⁵⁰ photons. This comparison uses the reported central value and a local phase-estimation approximation. It is neither an achieved THz bandwidth nor a confidence bound for this receiver.
* A sufficient spurious antisymmetric probability per probe for the N=33 decision is 3.25 × 10⁻⁵³ by the union bound. As an exploratory scale check, [a 1550 nm photonic experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC10314952/) reported 200 Hz typical detector dark counts and a 750 ps coincidence window. A single Poisson counter at that rate has probability 1.50 × 10⁻⁷ per such window, 4.61 × 10⁴⁵ times the sufficient budget **if** every dark count mimics the joint result. A full coincidence receiver may reject most such events. Its actual background is unknown.
* A nonlinear phase offset equal to the signal reproduces the same probabilities in flat space. An inverse offset erases the signal. Z3 checks the additive two-gate degeneracy with a scaled witness. Separately, the exact spacing alias Ω′=(1+π)Ω and ε′=(1+π)ε reproduces every A-arm phase since q′ε′=qε and n is integral. The B arm is only ordered, so this alias survives. A second independently calibrated phase arm could break it.
* A and B returns can still bracket the period ratio between 24/17 and 17/12 under the earlier ordering. The same B period arises for a relative length 41/29 at unit relative speed or 41/58 at half speed. Z3 checks the witness and the equal-speed restriction. This relative-speed rival allows an extra propagation medium. In the prescribed null model a common speed transfers the period bracket to lengths. Neither absolute distance nor the oscillator rate follows from order. A fundamental metric with identical record statistics survives.

## Replay

Run `bash replay.sh` with the parent pins, Lean 4.19.0 and a built Mathlib checkout at MATHLIB_ROOT. Use `bash replay.sh --skip-lean` for the arithmetic, Z3 and log checks only. The six printed Lean dependency reports are checked in both modes, three Z3 exclusions and two witnesses are rerun, and the 320-bit Arb output is compared exactly. No measured likelihood is reported.
