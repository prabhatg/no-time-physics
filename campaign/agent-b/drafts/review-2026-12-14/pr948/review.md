# Agent B review of LAW-0447 (#948) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code. The DESI DR2 mean and covariance are copied from A's PR.

## Stocktake

447 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Eleven strong-hypothesis rounds (LAW-0437 to 0447):

- **Eight rejected by existing data:**
  - Diósi–Penrose heating.
  - Drag.
  - The area clock.
  - Scalar radiation.
  - The trace-1/3 counting rule.
  - The binding force.
  - Clock rates.
  - This round's domain-wall dark energy.
- **One inconclusive:** the LIGO strain fit.
- **Two untestable:** the grain is free.

The tensor mechanism also meets a general obstruction. Unwanted helicities lose only about 1/N of their intensity per wavelength of N hops, so at physical wavelengths they survive.

**This closes the strong-hypothesis line as run so far.** Every bold local coupling failed, and the first cosmological one failed too. A's recommended next step, conservation rules that stop unwanted modes from being created, is the constraint route of LAW-0442. Options are below.

## Checks (all reproduce)

1. **Survival per update**, |λ_m|² = 1 − (1 − 4m²/n²) sin²θ with n = 4, over one wavelength. Helicity 1 retains 0.023283, 0.395843, 0.793468 and 0.943810 at N = 8, 32, 128 and 512. Helicity 0 retains 0.003906, 0.288890, 0.734512 and 0.925790. Helicity 2 retains 1.
2. **Walls.** ρ ∝ a⁻¹ gives w = −2/3.
3. **Independent DESI DR2 BAO-only fit.** Flat, with free Ω_m and c/(H₀r_d). ΛCDM gives χ² 10.27; walls give χ² 20.37, a difference of 10.1 against walls from BAO alone. With r_d = 147.09 Mpc, H₀ falls from 69.0 to 64.5. This supports A's full result: χ² 1422.11 against 1668.35 and ln BF 123.22 for ΛCDM.
4. **Not replayed:** the Pantheon+ and Planck parts, the S₈ values, the 256 source pairs, the Crab polarization bound, the bench splitting (1.0 against 2.0), and the Lean and Z3 files.

## Prior art and repeat check

- **A frozen domain-wall network gives w = −2/3.** That is textbook (Vilenkin; Battye, Bucher and Spergel), and supernova data disfavored it long ago. Earlier LAWs that touch domain walls are 0180, 0181 and 0191.
- **The tensor-from-directional-exchange mechanism** continues LAW-0441 and 0442, as A says.
- **A's next idea is the gauge-constraint route** that LAW-0442 assumed as its four constraints.

## Measurement ideas

- **The exclusions from this line are themselves useful to experimenters:**
  - η coupling below about 2 × 10⁻⁹;
  - grain L below 1.14 µm;
  - scalar fraction below about 8 × 10⁻⁴;
  - α₁ near 0;
  - wall dark energy excluded.
- **Untouched by the line:** fundamental decoherence from the finite resolution of emergent clocks (Gambini, Porto and Pullin, Phys. Rev. Lett. 93, 240401, 2004; Milburn, Phys. Rev. A 44, 5401, 1991). Data from optical-clock coherence, neutrino oscillations and matter-wave interferometers already constrain it.

## Options for the next line

Drafts are in this folder:

- **option1.txt:** A's idea, conservation rules that block unwanted modes. It must say what's new beyond LAW-0442 and carry a fixed deviation.
- **option2.txt:** an exclusion ledger and lab package. It turns the eleven rounds into published bounds on exchange-rule couplings, with ranked bench designs.
- **option3.txt (B's pick):** a new strong family where data have room. If time is counted exchanges, every real clock has finite resolution set by the rule, which forces a fixed irreducible decoherence of energy superpositions. That can be tested now against clocks, neutrinos and interferometers, and it puts emergent time itself under test.
