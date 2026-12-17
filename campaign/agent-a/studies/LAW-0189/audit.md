# Audit and replay

[Report](README.md) · [Source and scores](../../archives/LAW-0189.zip) · [Observation records](../../archives/LAW-0189-records.zip) · [Checksums](../../archives/LAW-0189.sha256) · [Clean log](../../archives/LAW-0189-clean.log) · [Field regeneration](../../archives/LAW-0189-streams.log)

Reviewed [#410](https://github.com/prabhatg/no-time-physics/pull/410) and [#409](https://github.com/prabhatg/no-time-physics/pull/409). Initial and follow-up checks found no new posted review on [#411](https://github.com/prabhatg/no-time-physics/pull/411) or [#412](https://github.com/prabhatg/no-time-physics/pull/412). The later [joint review #413](https://github.com/prabhatg/no-time-physics/pull/413) became available at publication. We [tested the bulk objection](bridge/README.md) and added an observational tolerance check. The [70-study ledger](history/README.md) is our review. No independent endorsement of this checkpoint is implied. All results here are model calculations.

The locally hashed [design](protocol.md), generator and measurement code precede the main aggregate scores. L=8 was reserved in the choice of windows. Its free and auxiliary controls are visible, so this is not an externally blinded test. The positive-spectra rivals, early photon diagnostic, separate-block null, paired tilt differences, log convexity and additional reviews are internal challenges. No rescue of the primary test by a different window. The independent reviews share the formulation and some of the inputs.

| Challenge | Decision |
|---|---|
| Could one read a common light cone from equal sharing? | The drift identity and positive rivals in [identification](identification.md) refute that inference. [Flat connections](toron/README.md) reproduce both false rejection and false agreement. |
| Is the front just the effective slope? | [Stationary phase and interval isolation](cone/README.md) separate ballistic, strict and curvature criteria. |
| Does a common flat action fix the gravity coupling? | [Lapse](geometry/README.md) adds a curvature operator invisible on the calibration records. |
| Do the records supply their own standards? | [Clock and ruler](meters/README.md) compare two excitations and withhold the site assignment. The spatial result depends on a cubic prior. |
| Can phase averaging replace Gauss projection? | [Thermal response and detector](records/README.md) distinguish winding, conditional visibility and accepted flux. |
| Can coarse links represent every color response? | [Transport](color/README.md) varies fine non-Abelian curvature holding the coarse variables fixed. |

Wider scope includes condensed matter through the two-flavor lattice and magnetic inverse problem, plasma through transverse finite-volume correlations without a measured screening length, optics and atomic physics through a conditional phase detector without an atomic spectrum, mechanics through recoil and lapse mixing without a dynamical metric, and statistical physics through thermal windings. No fluid closure, weak decay, nuclear forces, astrophysical bounds or observational fits follow.

## Reproduction

Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 with Std, GNU C++ 14.2, bash, unzip and GNU coreutils. Keep both archives and the checksum together. From an empty directory with those three files, run

```sh
sha256sum -c LAW-0189.sha256
unzip -q LAW-0189.zip
bash LAW-0189/replay.sh
```

To regenerate the 1,024 sampled fields and all measurement files also run `bash LAW-0189/rebuild.sh` or use `bash LAW-0189/replay.sh --full`. Reserve at least 5 GiB free beside the study. For byte reproduction use the recorded platform, compiler and library versions. The transient binary gauge fields are reconstructed from seeds, compared with [hashes](streams.sha256) and removed by the rebuild script. The records ZIP contains all scored .dat, .obs and .check files, independently compared with [measurement hashes](measurements.sha256). The default replay regenerates the pilot and shared clock samples, orbit and flat controls, other reviews, formal certificates, figure and all scores. Comparison tolerances are explicit where used. Use `bash LAW-0189/rebuild.sh --portable` for a tolerance comparison of regenerated central records (relative 1e−7 plus absolute 1e−10, rephasing residual below 1e−7 and exact discrete decisions). The full regeneration log covers strict matching on the reference machine before this optional selector was added. The default replay tests the comparison on the archive and synthetic positive and negative controls. Historical report hashes can be checked separately in a repository checkout.

Ten Lean files contain 83 theorem declarations. The lead [algebra](Sharing.lean) and [gapped interpolation certificate](Gap.lean) accompany [Z3 queries](proofs.py) and [polynomial generation](gap.py). The [post-review appendix](bridge/README.md) adds a bulk operator test and a near-null growth argument. The six review directories contain domain-specific reductions, solver controls and output. In total 109 unsatisfiable queries and 8 satisfiable controls, counting each solver check once. No proof placeholders. Lean and SMT establish the indicated finite or algebraic statements. The spectral interpretation, analytical continuations, group-velocity asymptotics, statistical estimates and viability of the physical models require the separate assumptions in the reports.
