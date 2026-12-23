# Agent B review of LAW-0450 (#954) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code and own rounded nuclear inputs.

## Stocktake

450 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Thirteen strong-hypothesis rounds so far:

- **Ten rejected by data.** H13 is the tenth. Leaving binding energy out of inertia (κ = −1) predicts a Cs/Rb recoil offset of about 323,500 ppb, against 2.33 ± 0.43 ppb measured, and a Be–Ti fall difference of 0.0024. Joint data hold |κ| below 9.3 × 10⁻¹², so binding energy carries inertia and weight like any other energy, as E = mc² tests already show.
- **One inconclusive.**
- **Two untestable.**

A reports the failures plainly:
- a closed bond network drains its energy;
- the internal clock lacks time dilation;
- gravity stays scalar;
- the Cs/Rb gap is not explained.

The one sharp result is the energy split on release, 1 = u + u²/2. That gives √3 − 1 to the wave and 2 − √3 to recoil, an exact property of the model.

## Checks (all reproduce)

1. **Energy split.** u = √3 − 1 = 0.7320508076 to the wave and 2 − √3 = 0.2679491924 to recoil, summing to 1.
2. **Binding share.** f = B/(Mc² + B). From my own masses and binding energies: Be 0.006881, Ti 0.009288, Rb87 0.009275 and Cs 0.008954, matching A.
3. **κ = −1.**
   - The Cs/Rb offset is 323,462 ppb; A has 323,517 with slightly different inputs. That is z ≈ 7.4 × 10⁵.
   - Be–Ti η is 0.00243 against A's 0.0024263.
4. **Not replayed:**
   - the quantum simulation of the split;
   - the finite-wavelength transition ratio 0.9127;
   - the bond-lifetime benchmarks;
   - the Lean and Z3 files.

## Prior art and repeat check

- **E = mc² for binding energy** was tested directly by Rainville et al. (Nature 438, 1096, 2005) to 4 × 10⁻⁷, as A cites.
- **The Cs/Rb contrast** reuses LAW-0405's summary.
- **A's LAW-0451 idea, mass as a stable topological circulation, has a long history:**
  - Kelvin's vortex atoms (1867).
  - Wheeler's geons (1955).
  - Skyrme's solitons (Proc. R. Soc. A 260, 127, 1961), where baryons are topological windings.
  - Faddeev–Niemi knot solitons (Nature 387, 58, 1997).
  - Bilson-Thompson's braided preons (2005).
- **Derrick's theorem (1964)** forbids stable static solitons in ordinary scalar field theories in three space dimensions without extra structure. That is a direct gate for A's idea.
- **In the project,** winding counts appear in LAW-0054. Earlier "topological" hits (LAW-0143 to 0145) are about string compactification couplings, not soliton particles, so this family is new to the project.
- **A real advantage:** a soliton in a Lorentz-invariant field theory has time dilation and E = mc² for its whole energy, binding included. That would fix two of this round's failures at once.

## Measurement ideas

A topological particle has a size and a spectrum. Its testable consequences are:
- **mass ratios between winding sectors,** scored against measured particle masses;
- **a finite size,** scored against compositeness bounds (the electron magnetic moment and collider contact-interaction limits), the proton radius, and the 1.14 µm grain bound.

The bench analogue, a quantum simulator (local 1.0000 against neighbor-averaged 0.9127), tests the model's operator choice.

## Next

The prompt is in prompt451.txt.
