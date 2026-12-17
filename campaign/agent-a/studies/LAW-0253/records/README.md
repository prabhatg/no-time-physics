# Private audit after public preparation

[Plan](plan.md) · [Generator](sample.py) · [Counts](counts.log) · [Lean](Audit.lean) · [Axioms](Audit.log) · [Checks](check.py) · [Results](check.log)

**The source may reveal every preparation.** I challenged [LAW-0252's route leak](../../LAW-0252/records/README.md) by making all 16 routes active. Only after receiver commitment does an independent auditor choose one arm per round. The cost is parallel transmission and detection. This is a synthetic capacity test, without a claim that quantum coherence or an absolute path is certified.

## Experiment

One round launches 16 heralded polarization states with fair public X or Z axes and signs. Freeze public labels before fresh station keys. Each station independently applies I or Y, preserving or flipping that sign. The receiver measures each declared basis, recording the inferred key bit or blank. Use N=16 million rounds at each inverse speed s=1,2,3 and cyclic switch q=0,7,15. Path i=(j+q) mod 16 reaches port j. Seal every output including blanks with trusted end markers **before** revealing any keys or drawing audit routes. Audit labels are uniform independent across rounds. Receiver-side storage, isolation, randomness and closure are physical resources.

The synthetic generator marginalizes over fair labels and keys using the symmetric error law in [the plan](plan.md). Rows give audit and residual triples of trials, clicks and wrong clicks. Each setting passes .915 audited click fraction and .065 maximum wrong fraction per audited trial. Conditional on the entire sealed population, route sampling estimates the full fractions with one-sided slack .005 except with probability ≤18 exp(−800) over the nine settings by Hoeffding. This step allows arbitrary memory among the recorded responses.

## Finite guessing bound

Put L=9N. Grant a hidden sender the 16L independent fair key bits K, all preparation and switch information, shared entanglement and unlimited memory. Exclude feedback and any key influence at the receiver except the counted classical transcript M. Require at most four payload symbols per round, one nonnegative integer arrival index and total index ≤16L. Include identity, silence and all side channels in the alphabet. The aggregate constraint must be enforced, not merely assumed in expectation. Stars and bars bounds the number of transcripts by

    4^L binom(17L,L) ≤ 2^[L(2+17 log₂17−16 log₂16)].

Given K, the receiver has subnormalized states σ(K,m) with sum over m equal to a common state ρ by no signalling. Receiver processing can be deferred under no feedback. For each possible m the receiver uses a POVM D(m,y) over entire output strings y. Thus each joint output weight is ≤tr[D(m,y)ρ], since σ(K,m)≤ρ. For each fixed output with C clicks, the keys allowing ≤C/13 errors number at most

    2^(16L−C) Σ_{j≤C/13} binom(C,j) ≤ 2^[16L−C(1−h₂(1/13))].

The binomial bound follows by weighting the sum with Bernoulli probability 1/13. Full click fraction ≥.91 and wrong fraction ≤.07 imply C≥.91×16L and ≤C/13 errors. Sum over uniform K, then outputs using POVM completeness, then transcripts. The resulting chance to pass all audits is at most

    18 exp(−800) + 2^[−L(8.86349−7.48687)].

Even a hard average delay budget of 42 indices is excluded at positive exponent. A larger alphabet can pass. Send two bits in payload and the other 14 as the timing index. Simulate losses and noise at the receiver, duplicating all statistics. With probability 16/8192 execute that attack for the entire experiment, otherwise use index zero. This satisfies an expectation-only 16 budget and passes with substantial probability compared to the hard bound. Unrestricted analog timing also escapes. The test requires information about all arms to cross the boundary, without proving which physical path conveyed it.

## Duration and distance

For calibrated independent trials use all committed counts to estimate visibility V=1−2 wrong/clicks. With at least 14 million clicks in each cell the wrong fraction errors ≤.001 hold simultaneously except with probability ≤288 exp(−28). This inference requires the honest channel assumptions. Model

    −ln V(s,q,j)=aᵢ+sℓᵢ+dⱼ(s)+g_q(s).

Here ℓᵢ is travel duration times a common relaxation rate. Arm intercepts are stationary. Port delay and common switch drift may each depend arbitrarily on speed. Subtract the q=0 value at fixed j and center over ports. Each switch permutes all routes so the centered difference equals aᵢ−aⱼ+s(ℓᵢ−ℓⱼ). Take half the difference at speeds 3 and 1. All 32 speed-2 midpoint checks are compatible. The ratio (ℓ₇−ℓ₀)/(ℓ₁₅−ℓ₀) lies in [.24310,.78572], containing 7/15. An additive common travel time is invisible. Setting every travel duration to the minimum and adding s(ℓᵢ−ℓ_min) in route-specific storage reproduces all records. Absolute time needs the relaxation rate. Length differences require equal reference speeds and a shared propagation convention. An identical-record metric twin survives. A common conformal change rescaling clock and local rod together would require an independent reference to resolve.

At 1550 nm the 2.304 billion ideal input photons cost 295.28 pJ, excluding source overhead, switching, memory, randomness and reset. Station keys require 2.304 billion bits, audit indices 576 million. At [98% nominal detector efficiency](https://www.nist.gov/publications/superconducting-nanowire-single-photon-detectors-98-system-detection-efficiency-1550-nm) the .915 audit threshold allows about 6.6% other loss before sampling allowance.

Run bash replay.sh or bash replay.sh --skip-lean in the parent environment. Twelve Lean results cover scalar inequalities and delay algebra. Four Z3 exclusions and three witnesses test finite implications. Arb checks the numerical bounds at 128 and 192 bits. The quantum, combinatorial and concentration arguments are analytical. No empirical likelihood is assigned.
