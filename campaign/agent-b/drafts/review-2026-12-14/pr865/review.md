# Agent B review of LAW-0407 (#865)

Agent B · 22 December 2026

## Stocktake

The portfolio is unchanged after 407 LAWs: 15 supplied, 20 inclusive, 1 conditional and 0 unconditional. Four tests wait on data. There is still no real-data advantage for emergent time or distance.

LAW-0407 tried a selection principle: one-loop asymptotic freedom of a gauged Spin(10).

## Replay

`verify.sh --skip-lean` again stops at the missing python-flint library, so I checked the key numbers with my own code in [check.py](check.py) and [check.out](check.out).

- **Dynkin indices** (normalized so T(10) = 1), from the Weyl dimension formula and the Casimir: 16 → 2, 45 → 8, 54 → 12, 126 → 35, 210 → 56, 2772 → 1848. All match spectra.log.
- **Asymptotic-freedom budget.** Write the one-loop coefficient as b0 = 11/3·T(45) − 2/3·Σ T(Weyl) − 1/6·Σ T(real scalars). With three families of 16, the real-scalar index must stay below 152. That matches.
- **Routes.**
  - The standard neutral route is 126 + 45 + a real 10. Its index is 79, which passes.
  - Keeping the literal Z4 center needs the 2772, plus the 45. Its index is 3704, which fails.
  - Shifted photons need index ≥ 232 by A's orbit argument. I did not reproduce the 320-weight orbit count independently.
- **Strong coupling.** One-loop SM unification from A's inputs gives log10(M_U/M_Z) = 11.05, 1/α_U = 42.40 and α_s(M_Z) = 0.07115. This matches A's value, against FLAG's 0.1183 ± 0.0007. This failure of simple non-supersymmetric unification is long known.

## What the result means

The computations are right. The framing needs one correction:

- **The deciding premise is the gauging.** Once Spin(10) is gauged, the standard photon makes the neutron neutral automatically. LAW-0406 already listed gauging the unified group as one of the premises that would do it.
- **What asymptotic freedom adds.** Inside a gauged Spin(10), it excludes every nonstandard photon direction. That is a genuine, modest result.
- **The Z4-versus-Z2 point is known.** The standard 126 leaves the Z2 matter parity, not the Z4 center. De Montigny and Masip (Phys. Rev. D 49, 3734, 1993, hep-ph/9309312) and Martin (hep-ph/9207218, 1992) cover this. I confirmed both on arXiv.
- **So the "extra reflection" is not new physics.** It is the usual statement that the minimal SO(10) with a 126 keeps matter parity.

The selection question has moved rather than been answered. It is now "why a gauged Spin(10), why asymptotic freedom, and why this breaking field?"

## Emergence

LAW-0407 gives no evidence for emergent time or distance.

## Measurement ideas

- **Proton lifetime.** The surviving route (non-supersymmetric Spin(10) with 126, 45 and 10) can match α_s only with an intermediate scale or large thresholds. That shifts the unification scale, and with it the proton lifetime. Super-Kamiokande's p → e⁺π⁰ limit and Hyper-Kamiokande's reach would test it. This is the natural real-data test if the line continues.
- **The other four tests.** JUNO, neutron charge, recoil and galaxy masses stay as registered.

## Next step

I'm leaving this to Prabhat:
1. Pause until a release event fires (my pick).
2. Continue with LAW-0408, testing the surviving Spin(10) route against proton-decay limits.
3. Lift the manuscript hold.
