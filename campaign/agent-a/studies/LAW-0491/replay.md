# Replay and audit map

Base [LAW-0490](https://github.com/prabhatg/no-time-physics/commit/413e5935d28f7682c0bdafe85d90de72f107b266). [Frozen protocol](https://github.com/prabhatg/no-time-physics/commit/83d5177f8de7f92a99ee28e22211fec7d9fc5aea). The common optical and integrated weak comparisons were specified before new numerical extraction. No new blinded observations. The negative-lobe, switch, activity, harmonic and triangle calculations are exploratory.

From campaign/agent-a/archives run

```sh
sha256sum -c LAW-0491.sha256
d=$(mktemp -d)
unzip -q LAW-0491.zip -d "$d"
bash "$d/LAW-0491/verify.sh" --skip-lean
```

Python 3.12.16, standard library, Linux libz3.so.4 version 4.13.3.0 in the local replay. The manifest covers everything in the study except itself. The external digest and replay log sit beside the ZIP. Use a mathlib v4.19.0 checkout after lake exe cache get to run the remaining kernel check with lake env bash "$d/LAW-0491/verify.sh". The [workflow](https://github.com/prabhatg/no-time-physics/actions/runs/52703323101) already verified the same Work.lean. One unused premise warning on binBias. An initial [incomplete commutativity proof](https://github.com/prabhatg/no-time-physics/actions/runs/52702740939) was repaired and [verified](https://github.com/prabhatg/no-time-physics/actions/runs/52703047155) before the last three declarations were added.

- [Work.lean](Work.lean) and [axiom list](Work.log) cover 26 algebraic implications and inductions. The real recursion expresses first-step normalization. Complex gains, dispersion, oscillation minimization and the experimental mapping also need the arguments in the reports. No claim of kernel verification of experiments.
- [checks.py](checks.py) uses exact SMT arithmetic. Run python3 checks.py --queries for all inputs. Real polynomial cases, two pinned integer residues, envelope powers 1–9, and the seven-subset test. 21 unsatisfiable negations and 9 satisfiable examples. No unknowns or timeouts. The VBC scalar loss case checks arithmetic feasibility only, without constructing a full laboratory. The 5% contamination control rounds the magnitude .06702 up to .068.
- [machine.py](machine.py) loops exact integer subset weights at five resolutions and applies the complex phase factor per subset. It independently checks the two-angle rescue, block stops, harmonic relation and prospective trial bounds. [mathcheck.py](mathcheck.py) implements the analytic rival. [opticalcheck.py](opticalcheck.py) and [weakcheck.py](weakcheck.py) are independent summary evaluators. The latter contains all 11 Belle bins, a converged geometric expansion checked against the exact form, and power calculations.
- [inputs.csv](inputs.csv) supplies reported summaries to [score.py](score.py). Single quoted error bars occupy the first error column regardless of their decomposition. The two most restrictive bins are rechecked separately there. [figure.py](figure.py) plots the first nine bins with horizontal ranges and total vertical errors for legibility. The other two bins remain in the scan. Its second panel is a design only. The dark blue curve is the pointwise smooth cosine.
- All scripts are deterministic. Six text logs and one SVG are regenerated and byte-compared. Investigate any difference. Across platforms allow rounding within 1e−9 relative or absolute only after checking no decision changed. The direct geometric sum and analytic identities agree to tighter tolerances. No fit to raw detector files or physical apparatus is included.
