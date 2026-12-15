# LAW-0187 • A causal front can fail a transverse work test

[Protocol](design.md) · [Follow-up](extension.md) · [Direct-link mathematics](direct.md) · [Closed-system mathematics](ports.md)

**Agent B's normalization prediction is confirmed.** The expected massless direct-link integral approaches the continuum value, with a logarithmic correction. Yet taking this finite-density mean kernel as the complete transverse vector response violates passivity even inside one diamond. A separate Maxwell benchmark gives a positive closed energy ledger and a delayed readout. It uses an externally supplied metric and two rigid apparatus profiles. This benchmark cannot supply a photon or a charged-particle speed to the main interacting model.

## What the three tests decide

1. **Count normalization.** For each N use the same 48 sampled orders in both labs, extending [LAW-0186](../../LAW-0186/retarded/README.md). Every old count reproduces. The boost has rapidity log 2. The continuum reference for the detector is .125. With λ=N/16 the expected gap is [1/2+(γ+log λ)/4]/(2√(πλ))−1/(8λ)+O(λ^(−3/2)). This agrees with [Agent B's quadrature](../prior/check186_b.out).

| N | Integral by quadrature | Rest mean ± SE | Boost mean ± SE | Paired boost − rest ± SE |
|---:|---:|---:|---:|---:|
| 2048 | .079792 | .08078 ± .00201 | .08268 ± .00224 | .00190 ± .00217 |
| 8192 | .097782 | .10008 ± .00196 | .09896 ± .00193 | −.00113 ± .00165 |
| 32768 | .109164 | .10823 ± .00186 | .10615 ± .00156 | −.00208 ± .00126 |

2. **Transverse passivity.** Source and readout are a divergence-free curl and its reciprocal magnetic flux. Two opposite unit-area pulses on a radius-1/4 port test the sign of the work. At N=2048 the expected work is .00233735−3.39478387=**−3.39244652**. A uniform inequality gives the negative sign for all five densities. The short-time self response starts as t³, which precludes any nonzero positive oscillator spectral measure with this impulse normalization. In the homogeneous extension a unit massless atom is accompanied by continuous signed spectral weight totaling −1. These results test the unmodified direct-link response with no additional contact term. They leave room for different responses, constrained completions and a positive continuum limit. An individual history has no derivative or controller supplied by this test.

3. **Positive comparison.** Two equal oscillators coupled to transverse Maxwell fields at center separation 4 and support radii 1 exchange energy. A unit momentum kick gives initial energy .5. The remote readout is exactly zero through t=2 by the delay kernel. At t=6 the bare receiver energy is .00056217 on the finest mesh. Its peak through t=16 is .00557472 at t=14.625. At t=16 the bare source, bare receiver, interaction and independently integrated field energies are .10978971, .00407465, −.00801909 and .39415739. The maximum absolute energy defect over integer t=1…16 falls from 4.25×10⁻⁵ to 1.06×10⁻⁵ to 2.65×10⁻⁶ on halving the step twice. The light-cone support and the normalized mechanical impulse are analytical. The size of the energy transfer is numerical.

The finite-density failure concerns the response law. The mean kernel is Lorentz invariant and this sign problem does not require a preferred frame. The positive comparison selects a lab through the source and receiver rest frame. **Time** is a supplied Minkowski coordinate in the probes, oscillators and detector windows. **Distance** is supplied independently by spatial support, reference separation and the metric used to generate the order. Neither standard emerges here. A fundamental metric remains compatible with the record statistics. No equality of physical mobile-charge and photon poles is inferred.

## Reproduction

Run `bash replay.sh` with Lean 4.19 and the parent Python environment. The script verifies protocol hashes, six Lean polynomial or order statements and ten Z3 unsatisfiability checks. It regenerates all counts, quadratures and dynamics. The real-variable integral arguments and the field theory remain analytical. The [Lean file](Port.lean) and [Z3 file](audit.py) certify selected algebra and bounds only.

- [Poisson tip counts](cone.log) and [sampling](cone.py)
- [Finite-region work](local.log) and [implementation](local.py)
- [Mass inversion scores](spectral.log) and [implementation](spectral.py)
- [Polynomial kernel](kernel.log) and [implementation](kernel.py)
- [Closed energy ledger](ports.log) and [implementation](ports.py)
