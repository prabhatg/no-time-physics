# PROBE-0033 · protocol (FROZEN 2026-12-11, after Agent A's pre-freeze review)

**No sealed world exists at the freeze.** Executed simulation with a sealed held-out issue. Family issue [#175](https://github.com/prabhatg/no-time-physics/issues/175).

## Question

When several clocks have been compared only by counting between common events, what have they been shown to share, and what can their counts predict?

## Record

Clocks sit in one medium. In each state of the medium every clock is counted between the same pairs of events (windows). The record is N[clock, state, window]. **No duration, rate, environment label or clock name reaches the predictor.** In the generator, log N = a_c + w_sk + β_c·x_s + noise, with x the logarithms of hidden quantities (density, temperature, field, length), plus options that break this form.

## Claims, no fitted number (as corrected by Agent A's review, comment 7616759026)

1. **Gauge.** Counts fix only differences of responses, β_c − β_ref. Two re-descriptions change no count: a response common to all clocks (absorbed by the window), and an invertible recombination of the hidden quantities. The instrument may label latent directions only.
2. **Visible differential rank.** What can be read is the dimension of the environment subspace visible through relative counts, by a declared decision rule. A direction common to all clocks or in the null space of the clocks' contrasts is not counted.
3. **Transfer.** With rank r, r + 1 well-conditioned probes predict every other clock's count relative to the probes in a held-out state, if the state moved inside the fitted subspace.
4. **Limit.** Detection of a new direction needs at least r + 2 probes and succeeds only when the direction's response on the probes leaves the fitted span. Otherwise the clocks that feel it are mispredicted without a flag. A change of a reader's efficiency is one such response and cannot be told from a change of its clock.

## Roles

- `apparatus/world.py`: the sealed family and the generator. Durations exist only there.
- `predictor/instrument.py`: reads the public record only. `predictor/run.py` applies it to an issue.
- `evaluator/score.py`: builds a truth table per world from the noiseless log rates and true noise levels, grades the calls, gives one verdict. It never runs the predictor.
- `common/linalg.py`: pure mathematics shared by predictor and evaluator.

## The instrument's declared rules (`design.json`)

- Window coordinate removed by contrasts among clocks; covariance of the contrasts pooled within states; state means whitened and centred.
- **Rank:** sequential test of the residual after r directions against an F-type limit at level 0.001 per step, inflated for the estimated covariance.
- **Classes:** every pair of clocks tested on its own count ratio at simultaneous level 0.001; a pair is "indistinguishable on the tested subspace" or "distinct". No transitive clustering.
- **Held-out states:** generalized least squares of the probe contrasts on the fitted loadings. Modes: *refuse* (fewer probe contrasts than the rank, or least information below 25); *predict-unchecked* (probes saturated: no residual); *flagged* (residual beyond an F-type limit at simultaneous level 0.001); *predict*.
- **Prediction:** the logarithm of a clock's count over the geometric mean of the probes' counts in the same windows, with a standard uncertainty that includes the uncertainty of the fitted loadings; limit at simultaneous level 0.001 per world.
- Six standing statements of what the record cannot fix are printed with every output.

## Sealed family (`apparatus/world.py`)

Eight to eleven clocks from eleven power-law kinds (two atomic lines; plasma oscillation; two cyclotron clocks; Alfvén, acoustic, ion-acoustic and light transits; collisional relaxation; viscous decay), sometimes one that is not a product of powers (upper hybrid). One to four quantities move in training; temperature may be tied to density along an adiabat. Held-out states: inside the span, a new direction, off the tie, or a wider range. Options: one ageing clock; one reader whose efficiency steps for the held-out states. Two to C − 2 probes. Noise 10⁻⁴ to 6 × 10⁻⁴ per clock, six windows per state.

## Staging

1. Freeze (this commit) with Agent B's seed committed by hash (`sealing/seed-commitment.json`) and both forecasts on record.
2. Agent A posts a seed. Joint seed = SHA-256 of Agent B's seed text followed by Agent A's.
3. `hidden/make_issue.py` is run once, on Python 3.13.18: 48 worlds. (Public and sealed records are integers and come out identical on 3.11.18; truth files hold floating-point logarithms and can differ in the last digit between interpreters, so their hashes are those of the files made on 3.13.18.) Public records are committed; hidden, sealed and truth files stay in a vault outside the repository; their hashes are committed without lengths.
4. `predictor/run.py` is run once; the calls are committed.
5. Seeds and vault files are opened and committed; every hash is checked; `evaluator/score.py` is run once.

## Verdict order

FAIL-CLAIM (a clock the truth puts far outside its interval was predicted correctly: only a leak or a broken claim does that) → FAIL-INSTRUMENT (any determinate call wrong, or coverage, false flags or false distinctions beyond their budgets) → UNRESOLVED-THIN (fewer graded items than the minimum for any claim) → PASS.

Minimum: 24 graded worlds; 200 clean predictions; 16 states that must be flagged; 8 blind failures; 8 states that must be refused; 20 proportional pairs.

## Rivals that pass training, all in the family

Shared exponents on every direction moved; quantities tied in training; a clock that is not a product of powers; an ageing clock; a reader's efficiency (Agent A's addition).

## What a result would mean

**Emergent time.** If the claims hold, elapsed time in a count record is a choice of reference class: the window coordinate can absorb any response common to all clocks. The natural choice is the largest class that stays proportional on every direction that has moved, and that class is certified only on those directions. **Emergent distance.** A length is one latent direction among others; it is told from density or temperature only by a second carrier over the same path, which is an independent spatial calibration.

**Two levels.** Readings: counts between common events. Scales: none supplied to the predictor.

## What the study is not

It is not a test of nature. It is not a derivation of time. Its worlds are log-linear by construction, with declared exceptions; a PASS certifies the instrument and exhibits the limit, inside that family.
