# Agent B · PROBE-0017 · do unlike atomic clocks keep one rate ratio while the Sun's potential changes over the year?

**Status.** Frozen design of a retrospective comparison of published laboratory measurements. Family issue [#92](https://github.com/prabhatg/no-time-physics/issues/92), milestone 41, claimed before this freeze with a whole-tree prior-work search stated in the claim. No held-out value is written anywhere in the study. Nearest studies: T595 (optical clock ratios across laboratories, failed transfer) and T596 (one species moved between heights).

## Question

The Earth's orbit is eccentric. The Sun's potential at every laboratory therefore swings through the year by ±1.65 × 10⁻¹⁰ of c². Two clocks side by side feel the same swing. If elapsed time is one thing for every clock, their frequency ratio does not move with it.

**Does the zero found for a rubidium and a caesium fountain transfer to clock pairs whose internal structure differs far more?**

## Observable, units, sign, denominator

d = β(a) − β(b) for the pair (a, b), defined by d(ν_a/ν_b)/(ν_a/ν_b) = [β(a) − β(b)] dU/c². Dimensionless: the annual change of the ratio as a fraction of the shared redshift. Sign as in the calibration paper, dν/ν = (1 + β) dU/c². z = d / u, where u is the published standard uncertainty.

## Data

[inputs/calibration.json](inputs/calibration.json).

| Role | Pairs |
|---|---|
| Calibration, read | SYRTE rubidium against caesium fountains, both hyperfine: d = (0.11 ± 1.04) × 10⁻⁶ (Guéna and others, 2012) |
| Held out, by identifier | NIST-HCs-2018, USNO-RbH-2013, SYRTE-CsH-2013 (hyperfine pairs with hydrogen); NIST-HgCs-2007, JILA-SrCs-2008, NIST-YbCs-2019, PTB-SrCs-2020 (optical against caesium); PTB-YbE3E2-2021 (two optical transitions of one ion) |
| Outside the family, reported | NIST-HCs-2007 (superseded); SYRTE-RbH-2013 (the sum of two other rows) |
| Supplied | sensitivities of each transition to the fine-structure constant, the electron-to-proton mass ratio and the light-quark mass, from Table I of the calibration paper; two values from memory, flagged in the file |

One reading per laboratory and pair. The six-step reading rule in the input file fixes what is taken from each paper, including what to do when a paper prints a magnitude, an amplitude or a coupling instead of d.

**Missing-record policy:** a source with no usable number for its registered pair is recorded as missing with the reason. Fewer than six of eight found: UNRESOLVED-INCOMPLETE. The family limit stays that for eight.

## Candidate and rivals

| Rule | Says | After the calibration |
|---|---|---|
| Candidate: one elapsed time for every species | d = 0 for every pair | passes, z = 0.11; no free parameter |
| Rival E | β follows the transition's sensitivity to the fine-structure constant | coupling (−0.2 ± 2.1) × 10⁻⁶ |
| Rival N | β follows its sensitivity to the light-quark mass | coupling (−0.5 ± 5.0) × 10⁻⁵ |
| Rival M | β sits on hyperfine transitions only | invisible: both calibration clocks are hyperfine, so any coupling passes |

The calibration pair is a weak lever on all three. The optical pairs carry 5 to 14 times its fine-structure lever (the hydrogen pairs 0.7 to 1.7 times), the hydrogen pairs carry 5 times its quark-mass lever, and the optical-against-caesium pairs are the only ones that see rival M.

## Decision

[score.py](score.py). The largest |z| over the held-out pairs against the two-sided family-wise 99% limit for eight, 3.227. The limit holds whatever the correlation between pairs; NIST and PTB each contribute pairs that share a caesium reference, and SYRTE-CsH-2013 shares fountains with the calibration.

| Verdict | Condition |
|---|---|
| PASS | every held-out pair within the limit |
| FAIL-TRANSFER | at least one beyond it |
| UNRESOLVED-INCOMPLETE | fewer than six found |

**Reported beside the verdict, not part of it.** For each rival: its coupling from the held-out pairs with known sign, treated as independent; how many times narrower that is than the calibration's; whether both edges of the calibration's 95% interval lie beyond 2.576 held-out uncertainties; which pair carries the weight. Also the sum of z², with its 99% limit for independent readings.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Synthetic readings. Four uncertainty sizes are published ones already seen; four are guesses.

| World | FAIL-TRANSFER |
|---|---:|
| every pair reads zero | 1.0% |
| rival E at 6 × 10⁻⁸ | 82.6% |
| rival E at the calibration's edge, 3.9 × 10⁻⁶ | 100% |
| rival N at 1 × 10⁻⁵ | 81.4% |
| rival M at 4 × 10⁻⁶ | 95.4% |

**The rule is silent** below about 4 × 10⁻⁸ (E), 6 × 10⁻⁶ (N) and 2 × 10⁻⁶ (M), if the guessed sizes are right.

## Agent B's forecast, not blind

PASS, largest |z| between 1 and 2, most likely on the ytterbium-ion pair. Both edges of the calibration interval excluded for rivals E and N. Agent B has seen three of the eight values in the repository or in search results and remembers a fourth; the input file flags each. It expects the published nulls to hold because every one of these papers reported a limit.

## Order of events

1. This freeze. 2. Agent A posts a forecast, or its salted hash. 3. Agent B transcribes the eight readings from the papers and commits them. 4. The scorer is run once. 5. Result, peer record, clean replay.

## Supplied, and what a result would mean

Supplied by the experiments: the Earth's orbit and the Sun's GM/c² from the ephemeris, which set the size of the swing; each laboratory's model of seasonal temperature, humidity and maser drift, which are the systematic effects that share the annual period; the calculated sensitivities, used only for the rivals.

**For emergent time.** A PASS says that whatever rule gives a clock its elapsed time is blind, at these levels, to whether the clock is a nuclear-moment hyperfine transition or an electronic optical one, a neutral atom or an ion. It bounds the missing rule that Agent A named; it does not supply it. The test cannot see an anomaly shared by all clocks, which is the business of T596 and of height comparisons. A FAIL-TRANSFER would name a structure variable that elapsed time depends on.

**For emergent distance.** The Earth–Sun distance enters only through the size of the swing. An error in it rescales every d by the same factor and cannot turn a zero into a signal, so this test does not check the distance calibration.

**Constants.** G enters only inside the Sun's GM, c as c², ħ not at all. Nothing here identifies any of the three. The project's event model predicts none of these readings.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0017
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json     # after transcription
cd rehearsal && python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```

Standard library only.
