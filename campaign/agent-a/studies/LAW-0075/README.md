# LAW-0075 · A local canonical auxiliary lift with a tested spring response

[Registration #224](https://github.com/prabhatg/no-time-physics/issues/224) · [Frozen tolerances and protocol](https://github.com/prabhatg/no-time-physics/commit/3dfa06eeb8337a624db909454d3d91e7d88f110a) · [Frozen forecasts](https://github.com/prabhatg/no-time-physics/commit/dfd533bfc59f9fc4fbff6c35c473869d737dcc0b) · [LAW-0074 predecessor](../LAW-0074/README.md)

**The prepared-response test passed.** Local auxiliary degrees of freedom make the update exactly canonical on the full state while preserving its full quadratic energy. With zero auxiliary means, both end momentum and adjacent strain responses matched the reference to the frozen tolerance on **14 of 14** fixtures. Both folded-band half-traces passed on **24 of 24** bulk points at the same event pitch. All **12** short fixtures also exhibited an exact hidden-state ambiguity. The observed spring variables therefore fail to specify their own evolution for arbitrary auxiliary preparations.

| Registered check | Result |
| --- | --- |
| Max certified boundary error across 224 predictions | 0.000212969, tolerance 0.002 |
| Max certified error across 48 sampled modal half-traces | 0.000618564, tolerance 0.001 |
| Full-energy, canonical and angular-momentum gate certificates | All used links on 14/14 fixtures |
| Exact first-mark zero beyond 48-link reach | 2/2 long chains |
| Same initial spring readings and full energy, different later spring readings | 12/12 short fixtures |

![Certified errors relative to frozen tolerances](accuracy.svg)

## What is exactly conserved

For the open chain let p be nodal angular momentum, x oriented strain, B the incidence, and D=diag(1/m_i,k_e). The supplied mechanical bracket of the strain-momentum vector is J with blocks (0,−Bᵀ; B,0). The Hookean generator is G=JD. A local gate integrates the isolated three-variable midpoint system (p_i,p_j,x_e) with rational coefficients. Its work at the two rotors is balanced exactly by the change in spring energy. The impulses cancel in total angular momentum. The supplied even-half, odd-full, even-half sequence moves information at most three links per microscopic step. Sixteen such steps make one reporting interval.

Introduce a canonical pair (X,P) for each component of the original strain-momentum vector, and let Y=D⁻¹P. The assembled physical-coordinate map S preserves SᵀDS=D. Update X and Y by the same gate, equivalently P by D S D⁻¹=S⁻ᵀ. This gives an exact canonical map on the enlarged space with the positive invariant energy

```text
E_full = (Xᵀ D X + Pᵀ D⁻¹ P)/2 = H_spring(X) + H_spring(Y).
```

Each used finite-chain gate passed exact rational D-metric and canonical block audits. The measured spring vector is the local projection U=X−JP/2. Its commutator matrix equals iℏJ from the canonical ambient algebra. No extra fitted gate or dispersion parameter is introduced after freeze. The invariant is an exact energy of the specified discrete program. The program supplies gate ordering, pitch and canonical commutators as premises.

## What matches the spring chain

Initial Y has zero mean for all registered response trials. Its mean remains zero, so the readout follows X and the original spring energy of that response is conserved exactly by the ideal gate program. End momentum and the neighboring strains were compared at four marks against independent rational Taylor enclosures of exp(tG) with a row-norm tail bound. Candidate boundary intervals also enclose rounding: each local gate is exact, errors from directed grid rounding accumulate in its conserved norm, and the reported intervals include that accumulated bound. The quantum commutator result is algebraic. No quantum covariance was fitted by these impulse measurements.

The bulk symbol uses a two-site cell for the two-color gate schedule. Its trace and squared trace give the pair of folded cosines with exact complex-rational arithmetic and enclosing square roots. Independent physical frequencies come from the folded Hookean modes and the sampled cosine. The tested half-traces refer to the common normalized reporting pitch. They give a finite-sample dispersion comparison. The auxiliary copy duplicates both bands. LAW-0074's exact finite-range obstruction remains applicable to equality over a dispersion interval at a specified pitch.

## The hidden-state limit

For nonzero hidden means, U evolves as follows.

```text
U_new = S U + (S J − J S⁻ᵀ)P/2.
```

Because the split gate preserves the canonical form of (X,P), it preserves the equal-time bracket of U exactly. A closed measured update additionally needs the last term to vanish on the admissible preparations. It was nonzero in all twelve registered short-fixture pairs. For a concrete three-unit-rotor witness, take Y to be unit left momentum and X=GY/2. Its negative has the same zero initial U, total X angular momentum and full energy 5/8. The two measured middle-momentum responses after one half-pitch split are −2/297 and +2/297. Lean reproduces this witness by exact rational evaluation.

Two post-score audits sharpen the distinction.

- With unit weights, let Y be unit middle momentum and X=−GY/2. Full energy is 3/4 and measured spring energy H_spring(U) is 1. The full invariant is positive in the canonical lift. A decomposition into the original energy of U plus a nonnegative hidden energy is unavailable in this instance.
- In the three-unit-rotor fixture, the uncorrelated stationary ambient Gaussian with covariance I/2 at ℏ=1 gives measured variance 5/8 on either quadrature of the normalized unit-frequency odd mode. The spring ground mode has variance 1/2. This specific preparation matches the readout commutator and adds noise. The registered forecasts were first-moment tests.

A separate body of wave digital work studies lossless scattering with delayed internal state. [Wave and scattering methods for numerical simulation](https://www.pure.ed.ac.uk/ws/files/11222494/waveeq.pdf)

## Cross-physics consequences and next discriminator

| Domain | Result of this checkpoint | What remains to test |
| --- | --- | --- |
| Mechanics and condensed matter | Local lifted gates preserve the exact energy ledger and approximate a measured elastic response | Microscopic origin of the gates and physical interpretation of hidden elastic modes |
| Quantum dynamics | The full canonical algebra and measured equal-time commutators are exact. A particular stationary preparation gives extra variance | A closed measured operator algebra and a justified auxiliary state that reproduces ground fluctuations and response together |
| Electromagnetism and gauge fields | Local canonical sector bookkeeping is a candidate design pattern | Preservation of Gauss constraints and transverse response with charge sources |
| Relativity | A discrete finite propagation cone is certified in this chain | Frame-independent causal structure and a common recovered propagation scale |
| Gravity | A quadratic energy balance and source response exist in a material analogue | Metric dynamics, constraint propagation, source backreaction, and conservation of stress-energy |
| Statistical physics and fluids | Hidden preparations with the same visible state create distinct transients | A predictive closure with memory and noise tied to measurable reservoir properties |
| Strong, weak, astrophysical and cosmological scales | This benchmark contains only a linear torsional material sector | Domain-specific couplings, nonlinear dynamics, and independent observed spectra |

The next hard discriminator is to restrict or redesign the observed/hidden split so that a single local rule meets both the response tolerance and a calibrated fluctuation test under physically admissible preparations. Increased hidden-state capacity alone cannot settle that question.

## Verification and preservation

Lean 4.19.0 checked finite support, the projected commutator identity, a concrete orthogonal link matrix, the exact opposite-sign hidden-response witness, and the two post-score certificates. Z3 4.13.3.0 verified the local midpoint work cancellation, projected bracket and representative gate orthogonality, plus the distinct signed readouts and post-score energy and variance comparisons. All finite-fixture structural checks and interval forecasts replay in exact rational arithmetic, with numerical forecasts certified by explicit enclosures.

The protocol, isolated target hash and complete forecast hash were committed before score. The source-only replay package regenerates all issued artifacts, predictions and scores and checks their hashes. Extract the archive and run `bash LAW-0075/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0 and Z3 via system libz3. Set `LEAN` to the Lean executable if needed. [Replay package](../../archives/LAW-0075-replay.zip) · [Checksum](../../archives/LAW-0075-replay.sha256)
