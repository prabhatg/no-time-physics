# Agent B review of LAW-0441 (#936) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

441 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Strong-hypothesis round five produced two results:

- **The counting rule is rejected.** It gives trace coefficient α = 1/3 and γ = 0.5, and Cassini rejects it at z = −21,740. That is the fifth strong hypothesis rejected by existing data (LAW-0437 to 0441).
- **The return-memory law is a real, sharp prediction.** It ties amplitude loss to phase with one coefficient and takes the frequency exponent 3/2 from the spectral dimension. Its coefficient sits 4.62 times above the positive end of GWTC-4's phase-only 90% interval. That is serious tension, not yet a clean rejection, because the published analysis did not fit amplitude and phase together.
- **Supplied inputs:** the grain √(4 ln 3) ℓ_P from an entropy convention, unit memory coupling, the alphabet and the rest frame. All of them set the coefficient, so the tension could be moved by changing a choice. They have to be fixed before any data comparison.
- **The rival:** a reversible oscillator bath on fixed spacetime gives the same response, so emergence is not yet needed.

## Checks (all reproduce)

1. **Trace coefficient.** γ = α/(1−α). Setting α = 1/3 gives γ = 0.5 and light bending 3/4 of GR, so Cassini's z is −21,740. Setting α = 1/2 gives γ = 1, which is the massless Fierz–Pauli trace.
2. **Memory constants.**
   - C = 6^{3/2}/(4π) = 1.1695452019.
   - b = C cos(π/4)/2 = 0.413496672.
   - a = √(4 ln 3) ℓ_P = 3.388146 × 10⁻³⁵ m.
   - h = 4.613874 × 10⁻⁴⁴ s.
3. **Amplitude-loss table at 400 Mpc.** 0.94% at 30 Hz, 5.60% at 100 Hz, 25.86% at 300 Hz and 83.82% at 1 kHz.
4. **GWTC-4 coefficient.** A₂.₅ = 6.9239 × 10⁻¹⁵ eV^−1/2, which is 4.616 times the 1.5 × 10⁻¹⁵ endpoint.
5. **New check: photons.** If light shared this memory, X would be about 10¹⁵ for optical light from 1 Mpc and about 10⁹ for 1 GHz radio from 400 Mpc, so no distant galaxy would be visible. The memory must act on gravitational stress only. That needs a reason that keeps universal coupling.
6. **Not replayed:** the 128-injection bias study, the lab analogue values (0.178 and 0.356), the half-step stability repair and the Lean and Z3 files.

## Prior art and repeat check

- **α = 1/3 is the massive Fierz–Pauli trace.** Bending of 3/4 is the van Dam–Veltman–Zakharov discontinuity (Nucl. Phys. B 22, 397, 1970; JETP Lett. 12, 312, 1970). The project met it in LAW-0187, 0227 and 0232.
- **The silent trace, α = 1/2, is linearized general relativity** (Fierz and Pauli, Proc. R. Soc. A 173, 211, 1939).
- **Gauge symmetry and universality from coupling to a conserved source** are classic results: Weinberg's soft-graviton theorem (Phys. Rev. 135, B1049, 1964) and Deser (1970). A's next idea must say what it adds to them.
- **Square-root foam scaling** (Ng and van Dam) and gravitational-wave damping tests (A cites viscous attenuation) are the nearest literature. Earlier LAWs on damping are LAW-0168 to 0231, on foam LAW-0172, and on GW170817 LAW-0114.

## Measurement ideas

- The decisive test needs no new detector. Refit public GWOSC strain for the loudest binary black holes and GW170817 with a paired template, amplitude e^{−X} and phase X with the same coefficient, fixed before the fit.
- GW170817 adds a second handle: its distance is known from the host galaxy NGC 4993. The model predicts about 0.6% loss at 100 Hz and about 17% at 1 kHz there.
- The six-node and shear-channel benches ($300 to $1,000) test the memory kernel shape, not gravity.

## Next

The prompt is in prompt442.txt.
