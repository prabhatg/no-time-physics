# LAW-0198 · Can one stable gauge action predict moving binding?

**The relative strength of magnetic and electric exchange matters even when the photon spectrum is fixed.** Changing how each transverse photon mode couples to matter reduces a 14–15% error to roughly 1% in the averaged calculation. The stronger test retains the bound-state energy in the exchange. It still misses by 3.2–4.7%. A common limiting speed remains unestablished.

[Ten sectors and emergence](joint.md) · [Challenges](audit.md) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/431) · [Next](next.md) · [Previous](../LAW-0197/README.md)

![Moving binding under two photon normalizations](figure.svg)

## What changed

**Proved algebra and certified witnesses.** Keep compact unitary links inside a sum of squares before projecting the matter. This gives a [stable canonical completion](pair/README.md) of the axial face dispersion, subject to the stated spectral assumptions. Linear and second-order Taylor expansions of the cosine hopping are unbounded. Both charge signs, the quadratic contact, Gauss energy, stimulated pair contribution and rest-mass correction enter the new calculation. It describes a wire in a supplied three-dimensional field. A single wire's determinant [cannot supply transverse magnetic stiffness](transfer/README.md).

**Certified finite comparisons.** Let T be the independently dressed two-charge edge and E the lowest projected tagged pole. Divide T(P)−E(P) by √(T₀²+P²)−√(E₀²+P²). The target is one within 1%. P=2, e²=1/8. Scores rounded within .0001. W=2π/a controls pitch. The last two rows have the same physical size as the first.

| L | W | Original average | Original energy-dependent | Matched average | Matched energy-dependent |
|---:|---:|---:|---:|---:|---:|
|384|8|1.1462|1.1760|0.9921|1.0322|
|512|8|1.1428|1.1739|0.9905|1.0324|
|768|8|1.1394|1.1722|0.9889|1.0331|
|576|12|1.1510|untested|1.0042|1.0432|
|768|16|1.1492|untested|1.0077|1.0463|

- At 384 sites the original average gives E₀≈1.9980023 and E₂≈2.8288980. Including E in the denominator gives 1.9980058 and 2.8288587. Both changes increase the score. B's proposed correction alone fails.
- Multiplying each exchanged transverse vertex by λ while freezing the charged line brackets unity at 1.052–1.054 for the average and 1.063–1.065 with energy dependence. At λ=1.053 the average passes at P=1,2 but gives 1.0661 at P=3. A single tuned number loses predictive power.
- **Exploratory mechanism with certified scores.** Match static parallel currents and charge mode by mode. This fixes the photon residue factor ζ=Ω²/D from frequency Ω and electric difference kernel D. No moving fit is used. At W=12 the matched average passes all three momenta. At W=16 it fails at P=3 with 1.0128. At W=8 the largest box misses even at P=2. Thick wires reduce the original excess but lose localization. An independent photon variance measurement can distinguish the mechanisms.
- [Scalar full allowed sea](scalar/README.md) worsens the four-site score from 2.104 to 2.283. [Static work](vertex/README.md) leaves delayed coupling freedom. [Three phase probes](state/README.md) restore two noise identities without repairing causal leakage. [Separate echo and energy tests](order/README.md) expose apparatus costs. [The disk](compact/README.md) now has a conditional two-step bound. A finite upper edge for an isolated bulk charge remains open.

**Scope.** These are conditional theoretical results. The pole certificates bound numerical error within two truncations. The difference between the truncations is larger than the tolerance. No controlled bound reaches the unrestricted dynamical theory. No experimental discovery or unified theory is claimed. The manuscript stays on hold.

## Replay

Run bash replay.sh here with Lean 4.19.0, g++ 14 and [pinned Python packages](requirements.txt). Allow several minutes and several GB of temporary space. Set WORKERS=1 to serialize the large cube calculations. The standalone archive contains the inputs, proofs, verifiers, rejected controls and output intervals. Historical links refer to the repository.
