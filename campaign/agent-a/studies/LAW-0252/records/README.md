# How much can a hidden wire say through its arrival time?

**A private route choice makes the two-bit bypass falsifiable.** In a synthetic polarization test over eight possible paths, even a coalition with prior entanglement, two payload bits and a discrete timing channel of mean index 16 cannot match the records. Letting the coalition observe the chosen path brings back an exact two-bit explanation. A separate speed intervention recovers a relative propagation duration despite unequal stationary device delays. Absolute separation remains unidentified.

[Protocol](plan.md) · [Generator](sample.py) · [Records](counts.log) · [Checks](check.py) · [Results](check.log) · [Lean](Wire.lean) · [Axioms](Wire.log) · [Follow-up](stress.md)

## One selected operation among eight

I received [LAW-0251's keyed test and its surviving rival](../../LAW-0251/probe/README.md) and challenged the assumption of a timing-free wire. This is a proposed laboratory analogue. It assumes a single heralded qubit, with no demonstrated mapping from cosmological excitations.

At public inverse-speed setting s, A privately chooses a uniform route i from 0 through 7, a Pauli axis a from X,Y,Z and a sign b=±1. Launch the corresponding eigenstate. Station i applies its own fresh uniform key Kᵢ from I,X,Y,Z, with all eight stations choosing independently every time. The endpoint B measures along a. The sign patterns on the three axes are (+++), (+−−), (−+−), (−−+). Commit o=±1 or blank 0 before the keys and b are disclosed. Keep every herald using a trusted end marker. Its reliability and ordering cost are physical inputs. For each i,s compute

    Cᵢ = mean(b o sign(Kᵢ,a)),     Pᵢ = mean(|o|).

Only selected key labels are needed in the histograms. The other seven integrate out of the synthetic honest law. The apparatus must implement fresh independent keys even on unused paths. Private path selection is an assumption about the hidden channel. Any controller that learns the incident route from the photon or switch can violate it. No coordinate timestamps enter the score.

## Bound a timing attack

Grant an attacker all eight keys together, a receiver holding the original qubit and even the full preparation and route labels, and arbitrary prior entanglement between attacker and receiver. The sender learns neither route nor preparation, gets no feedback and sends only a classical transcript M. Count **all** observable timing, silence, identity and payload symbols. No later communication affects o. Allow arbitrary measurements depending on the received transcript. Before receiving it the receiver's processing can be deferred since it cannot affect the sender. This makes one common received resource B available to hypothetical decoders for each query. It does not require simultaneous decoding.

1. Write K for the eight independent keys. If B₀ is the shared quantum side information at the receiver, no signalling gives I(K:B₀)=0. Thus I(K:B₀M)≤H(M), by the chain rule and nonnegative conditional entropy of a classical register given quantum systems. Independence and strong subadditivity give I(K:B₀M)≥Σᵢ I(Kᵢ:B₀M). This is the [information causality](https://arxiv.org/abs/0905.2292) argument for [entanglement-assisted random access](https://arxiv.org/abs/0906.0524). Independent receiver labels can be generated locally for each query.
2. Put B=B₀M. Any two of the three sign bits of one key are independent and determine that key. Their two individual mutual informations with B sum to at most I(Kᵢ:B). Add the three pair inequalities. Then I(Kᵢ:B) is at least twice the **average** individual information. Counting all three as independent would give a spurious stronger bound.
3. For an axis query, a click guesses the sign from b o. The wrong fraction among clicks pooled over uniform axes is εᵢ=(1−Cᵢ/Pᵢ)/2. On a blank allow one full bit of conditional uncertainty. On a click the conditional entropy of the true sign given the guess, axis and click is at most h₂(εᵢ), since the binary error determines the sign given the guess. Data processing therefore gives

       H(M) ≥ Σᵢ 2 Pᵢ [1−h₂(εᵢ)].

   This permits key-dependent losses. It assumes no trial mixing, independent preparations and no feedback into path selection.
4. Give M a four-valued payload and a nonnegative integer timing index T. Silence, if possible, is already included in the alphabet, for example by assigning it index zero and counting ordinary slots from one. If E T≤d, the entropy bound in bits is

       H(M) ≤ 2+(1+d)log₂(1+d)−d log₂ d.

   Indeed the divergence to the geometric law with mean d is nonnegative, and its mean negative log probability is at most the displayed timing term. No independence of payload and timing is needed. At d=16 the cap is 7.48687 bits. The index requires physical binning trusted to suppress intra-bin leakage. It does not follow from recording coarse times after the fact. An unrestricted real-valued timing channel evades the test.

## Synthetic results and resource prices

Use 80 million independent trials per setting. Require at least nine million in each route stratum, otherwise abort. Conditional on route counts, simultaneous Hoeffding errors .002 in signed score and .001 in click probability fail with probability at most 96 exp(−18)<1.47×10⁻⁶. This covers the 48 observed means. The information test uses the lower click endpoint outside the entropy and the upper click endpoint with the lower signed score inside it. A measure-and-prepare instrument with the trusted six-state input and acceptance of the prior protocol still requires 3C≤P and fails on every arm.

| Inverse speed | Lower information, bits | Minimum distinct timing symbols with two payload bits | Necessary mean index |
|---:|---:|---:|---:|
| 1 | 9.8095 | 225 | >82 |
| 2 | 8.6108 | 98 | >35 |
| 3 | 7.6392 | 50 | >17 |

The last columns are separate necessary conditions. Saturation by a protocol has not been shown. The Z3 comparison at eight bits in the log is a simplified control for the first two settings. The actual three exclusions use Arb at 128 and 192 bits. An explicit surviving attack sends all 16 key bits, for instance 14 by an unconstrained timing index and two by payload. B applies the selected operation to a bypassed qubit, then simulates the prescribed loss and noise. A single route leak every trial reduces the necessary attack payload to the selected two-bit key and zero delay.

**Exploratory stress.** Independently reveal the route on fraction λ of trials by an external flag. Grant those trials a perfect score and no timing cost. The private strata obey C'≥(C−λ)/(1−λ) and (P−λ)/(1−λ)≤P'≤P/(1−λ). Their mean timing budget grows to 16/(1−λ). The exclusions persist at λ=.02, .005, .001 respectively, even after sampling allowances. These are sufficient margins, without a claim about arbitrary partial leakage or malicious timing of flags.

At 1550 nm the ideal 240 million input photons require 30.76 pJ. Keys alone require 3.84 billion fresh random bits. Source loss, heralds, storage, end markers, switching, channel isolation, detectors and reset add costs. The weakest nominal visibility requires survival above .82355 to clear the separate .60 signed design threshold after two errors. [NIST's 98% detector benchmark](https://www.nist.gov/publications/superconducting-nanowire-single-photon-detectors-98-system-detection-efficiency-1550-nm) at nominal efficiency allows about 16% further loss for that threshold and only 7.76% to reach the weakest designed .904 survival. The entropy test needs the full joint scores. No demonstration of independent switching, matching noise and speed control at these losses is claimed.

## Separating travel from residence

Model isotropic polarization relaxation with one unknown common rate γ. Write dᵢ for γ times an arbitrary internal residence duration unaffected by the speed intervention, and ℓᵢ for γ times travel duration at unit setting. Assume all surviving clicks are signal or an independently modeled symmetric contraction. Then

    Vᵢ(s)=Cᵢ(s)/Pᵢ(s)=V₀ exp(−dᵢ−sℓᵢ),
    ℓᵢ = ln[Vᵢ(1)/Vᵢ(3)]/2,     Vᵢ(2)²=Vᵢ(1)Vᵢ(3).

All routes have dᵢ+ℓᵢ=.12 in the synthetic design. Their indistinguishable visibilities at s=1 hide a ninefold spread in propagation duration. All eight midpoint tests pass within the simultaneous intervals. The propagation ratio ℓ₃/ℓ₇ lies in [.49329,.62293], consistent with 5/9. Allowing each device an unknown additional slope of magnitude .002 widens this to [.46212,.66153]. Unrestricted device response dᵢ(s)=dᵢ+s(ℓᵢ−ℓ_min) with every true propagation length set to the minimum gives the same records at all three settings. A matching midpoint alone cannot rule this out.

**Duration** is a record ratio conditional on common relaxation and speed multipliers. Scaling all durations and inversely scaling γ is invisible. Physical timing resolution in the leakage assumption is supplied independently. **Length** requires known equal propagation speeds across arms and a shared one-way or reciprocal convention. Scaling one physical length and its speeds together changes that ratio without changing the records. A fundamental metric matching the records remains possible.

No empirical likelihood is assigned. Lean checks 12 scalar identities and implications. Z3 supplies five exclusions and three witnesses. Entropy inequalities, quantum reductions, isolation and concentration reasoning are analytical. Arb checks the reported numerical bounds. Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment.
