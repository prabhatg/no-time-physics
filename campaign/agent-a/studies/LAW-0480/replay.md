# Reproduction and review · 24 December 2026

At intake [#1018](https://github.com/prabhatg/no-time-physics/pull/1018) had neither a submitted review nor a comment. Main held B's [#1015](https://github.com/prabhatg/no-time-physics/pull/1015), [#1016](https://github.com/prabhatg/no-time-physics/pull/1016) and [#1017](https://github.com/prabhatg/no-time-physics/pull/1017). I used the draft census, 0479's handoff and the historical material listed in [census notes](census-notes.md). The later [review #1019](https://github.com/prabhatg/no-time-physics/pull/1019) added specific census and cross-dataset checks. The date and scope of both locks are recorded in [gate.md](gate.md), [second.md](second.md) and [the analysis](data.md). The primary calculation precedes #1019's incorporation. Next came the cross-study checks and final coding. The two independent challenges in this folder are distinct from B's review of the previous LAW.

## Offline commands

From campaign/agent-a/archives, using Python 3.12, Lean 4.19.0 and matching Mathlib available on LEAN_PATH, run

```bash
sha256sum -c LAW-0480.sha256
d=$(mktemp -d)
unzip -q LAW-0480.zip -d "$d"
cd "$d/LAW-0480"
python -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

The --skip-lean switch is for numerical replay after separate compilation. The [compiler run](https://github.com/prabhatg/no-time-physics/actions/runs/51680424658) checked 14 declarations. The branch workflow compiles the same source, checks the ZIP and compares the extracted study to the repository. All files except the manifest itself are hashed inside the archive. Earlier-law relative links in the catalogue resolve in the repository. No credentials, private manuscript or downloaded article PDFs are needed.

* [census.py](census.py) reads [coding.txt](coding.txt) and [corpus.tsv](corpus.tsv). It regenerates the 100-row catalogue and [membership list](census.log). This checks counts, not the subjective judgments. To rebuild the metadata independently in a full checkout, run python census.py --refresh .. from the study, with every Markdown file under LAW-0380 through LAW-0479 present as at 515eb14. A sparse checkout is insufficient. Compare against the archived hash. The independent reviewer searched additional terms and checked near misses in [check.md](check.md).
* [score.py](score.py) uses [table3.csv](table3.csv) from Kauten's corrected Table 3, no reconstructed raw intensities. [replicate.py](replicate.py) embeds the other reported summaries and the phase-transfer assumptions. The outputs are [score.log](score.log) and [replicate.log](replicate.log). Independent quadrature checks the primary free-parameter evidence to relative tolerance 10⁻¹⁰. [diagram.py](diagram.py) uses the three third-order rows and the locked prediction. The second panel uses a logarithmic vertical axis. Rounding of extreme tail values can change across numerical libraries. The printed 0 for tiny wrong-decision probabilities means floating-point underflow or rounding.
* [Work.lean](Work.lean) and [Work.log](Work.log) check cancel, four, five and hierarchy for the alternating sum, energy for the convex decomposition, mixture, moment and slack for binary mixtures, twoFits for a free normalization, logOdds and oddsCut for the evidence decision, erased for a compensating bias, observable for equal factors and coefficientBound for a positivity check. These are algebraic steps. The general identifiability argument is the explicit equal-channel construction in [attack.md](attack.md), without any claim of ruling out a background. The proofs do not certify experimental assumptions.
* [checks.py](checks.py) and [output](checks.log) give 13 Z3 real-arithmetic checks (10 unsatisfiable and 3 satisfiable), using conservative numerical brackets for the Gaussian decision. They cover rounding, a 10-error marginal bias, free compensation, signed dilution, matching dephasing, the five-arm factor inequality and mixture witnesses. A separate exact mask enumeration uses 384 pseudorandom complex-input cases with seed 480, including common background, zero and positive responses. Tolerance 10⁻¹¹. The independent [attack.py](attack.py) and [log](attack.log) use rational visibility examples and a slightly more precise α in the illustrative harmonic calculation. No data were supplied to that reviewer.
