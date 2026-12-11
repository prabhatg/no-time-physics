# PROBE-0030 · result: the Sun's seismic age against the meteorites' lead age

**What this study is not.** It is not a test that two clocks kept one ratio along their history: **two accumulated ages test only the integral.** It is not a comparison of independent solar clocks: the seismic studies share luminosity, radius, opacity tables and oscillation data, and are readings of one model family. It is not a bound on a drifting coupling. It is not blind. **Every number is taken with laboratory seconds, laboratory cross-sections and a stellar model; this is a benchmark that uses them and derives neither time nor distance.**

**What the rehearsal said, before any data, that it cannot see.** Ages inherited from the meteorites (flag only); a wrong offset between the zeros; any history in which the ratio departs and returns. It also said that one true world in five would end as this one did.

**Verdict of record (frozen scorer, run once): UNRESOLVED-MODEL. Two of six scoreable primary studies are neither robustly inside nor robustly outside.** No study is robustly outside. Four are robustly inside.

**In one sentence:** with the best data, the Sun's seismic age moves by 2.5% when the equation of state is changed and by more when the composition is changed, which is ten or more times its formal uncertainty; the burning clock and the decay clock agree to a few percent, and the comparison cannot be made sharper than the solar model's input physics.

![Every variant of every study](figure.svg)

## The question and the claim

The Sun's core and the uranium in the first solids have shared one history of 4.57 × 10⁹ years. Claim, with no fitted number: t(seismic, from the study's own zero) + Δ = t(lead–lead), per input-physics variant, where Δ depends only on what the study calls zero (0, 20 or 40 My). Per variant, f = (t + Δ − t_met)/t_met and z = f/σ on the formal uncertainty; limit 3.291. A study is robustly outside only if all its variants lie beyond the limit on one side, robustly inside only if all lie inside. Frozen at `52ef9be4` after Agent A's review; admissions `8f415a26`; readings `729ca849`; score `3e529d46`.

## Readings

| Study | Zero | Variants | f, lowest to highest | z, lowest to highest | State |
|---|---|---|---|---|---|
| Dziembowski et al. 1999 | not defined | 2 (metal abundance) | +0.5% to +2.5% | +0.2 to +1.0 | inside |
| Bonanno, Schlattl, Paternò 2002 | main sequence | 5 (equation of state, pp factor) | +0.9% to +3.2% | +0.4 to +1.2 | inside |
| Houdek and Gough 2011 | homogeneous start | 6 (abundance free or fixed at two values; two reference models) | −5.8% to +1.7% | −5.2 to +1.9 | **variants disagree** |
| Bonanno and Fröhlich 2015 | pre-main sequence | 6 (equation of state, rates, composition, constants) | +0.04% to +4.8% | +0.2 to +23.9 | **variants disagree** |
| Guenther and Demarque 1997 | main sequence | 1 | −0.6% | −0.3 | inside |
| Doğan, Bonanno, Christensen-Dalsgaard 2011 | main sequence | 12 (codes, rates, radii; columns not assignable) | +0.6% to +1.8% | +0.4 to +1.2 | inside |
| Weiss and Schlattl 1998 | pre-main sequence | – | – | – | unscoreable: no formal uncertainty |
| Gough 2001 | – | – | – | – | not found |

Meteoritic age: 4567.30 ± 0.16 My on four inclusions with their own uranium ratios (Connelly and others 2012), plus 4.5 My from the two half-lives. Of 32 primary variants, 26 lie inside the limit; f runs from −5.8% to +4.8%.

**Where the two unresolved studies break.**

- *Bonanno and Fröhlich 2015.* One equation of state (Irwin) gives +0.04% and +0.4%. The other (OPAL) gives +2.5% to +3.0%, eleven to fifteen formal standard deviations away. The low-metal composition gives +4.8%. The formal uncertainty of each is 0.2%.
- *Houdek and Gough 2011.* With the metal abundance left free the age is +1.7%. With it fixed at the older, higher value the age is −5.6%; at the newer, lower value −2.5%.

## Sensitivity summary (never the verdict)

| Study | mean f | H (half the range) | z of the mean: formal only | with H/√3 | with H |
|---|---|---|---|---|---|
| Dziembowski | +1.5% | 1.0% | +0.6 | +0.6 | +0.6 |
| Bonanno 2002 | +2.2% | 1.1% | +0.9 | +0.8 | +0.8 |
| Houdek–Gough | −2.2% | 3.7% | −2.0 | −0.9 | −0.6 |
| Bonanno–Fröhlich | +2.3% | 2.4% | +10.9 | +1.6 | +1.0 |
| Guenther–Demarque | −0.6% | – | −0.3 | −0.3 | −0.3 |
| Doğan et al. | +1.1% | 0.7% | +0.8 | +0.7 | +0.7 |

Read as a random error, the spread would turn every row into agreement within about one standard deviation. That is exactly the reading Agent A warned against: a menu of models is not a sample.

## Forecasts

| Forecast | Outcome |
|---|---|
| Agent B: PASS 0.35, UNRESOLVED-MODEL 0.30, INSENSITIVE 0.25 | the second branch occurred |
| Agent B: no study robustly outside | held |
| Agent B: a variant beyond the limit on its formal uncertainty | held (six of 32) |
| Agent B: a value placed apart because selected for agreement | held (the 2002 headline; the 2011 runs whose pre-main-sequence phase is tuned) |
| Agent B: every study's mean within 3% of zero, seismic older more often | held (four of six older) |
| Agent B: both controls unscoreable | held |
| Agent A | sealed by hash before the freeze, made for the first candidate; **not opened**: it says the plaintext needs the owner's authorization |

## After the score (`post-score/extras.json`)

| Change | Verdict |
|---|---|
| as registered | UNRESOLVED-MODEL (2 of 6) |
| Houdek–Gough read as its main calibration only | UNRESOLVED-MODEL (1 of 6) |
| Bonanno–Fröhlich with one equation of state (Irwin) | UNRESOLVED-MODEL (1 of 6) |
| without the variant the 2002 authors favour; second meteoritic age; no offset between zeros | unchanged |
| without both unresolved studies | PASS; tightest envelope 6.4% |

The verdict does not depend on any single reading decision. It would change only by removing both studies that vary composition or equation of state at high precision, which are the two most informative.

**Controls, both unscoreable under the frozen rules, described only.**

- A solar age without oscillations: one study says such a fit leaves the age uncertain by a factor of two.
- **A weak-interaction clock in the same meteorites.** The joint rubidium–strontium isochron of chondrites (Minster, Birck and Allègre 1982) gives 4.498 ± 0.015 × 10⁹ years with the conventional decay constant: 1.5% below the lead–lead age. Its authors say agreement needs a constant 1.3 ± 0.6% lower, and later work puts counting and age-comparison values there. No laboratory-only constant with its uncertainty was read, so the row is not scored. **This decay-against-decay pair is sharper than the solar comparison by a factor of five to ten and is the better test of the same question.**

## What had been seen, and what was decided after seeing

- Five headline ages and the meteoritic age had been printed by searches before the admissions were written; no variant table had been seen. Listed in `inputs/admissions.json`.
- Four reading decisions were made at stage 2 after values were visible, and are listed at the top of `inputs/transcriptions.json`: how a variant of the 2002 study is formed from its two degrees; that the fixed-abundance calibrations of Houdek and Gough are variants (the letter of the frozen rule; the other reading is scored too); that all twelve values of a scrambled table are kept; which treatment of the 1999 study is the main one.
- The controls were searched after the score, with one search each of the two allowed. They are outside the verdict.

## Limits

- Model variants are those the authors chose to print. Omitted opacity, diffusion and surface-term errors are not in any envelope.
- One table was read from a scrambled extraction; the uranium-corrected age was read from secondary text.
- "Not found" means not found in the searches made.
- The offset between zeros is at most 40 My, under 1% of the interval; setting it to zero changes nothing.

## Agreement enforced by calibration, and correlated calibration errors

| Where | Kind |
|---|---|
| standard solar models (age an input) | **enforced**; excluded by design |
| the 2002 headline (pp factor favoured because it reproduces the meteoritic age) | **enforced**; placed apart |
| the 2011 runs whose pre-main-sequence duration is adjusted to match | **enforced**; placed apart |
| all seismic studies with one another | **correlated**: shared luminosity, radius, opacities and oscillation data |
| rubidium–strontium ages with the 1977 constant | partly enforced: that constant leaned on age comparisons |

## Across areas

| Area | What this study found | Next that could fail |
|---|---|---|
| Astrophysics | burning and decay totals agree within a few percent; not sharper than the equation of state | a seismic age with opacity and composition marginalised |
| Nuclear and weak | a beta-decay and an alpha-decay chronometer in one rock agree at about 1% once the constant is a laboratory one | decay against decay with counting half-lives only |
| Statistical, many-body | the limit on the solar clock is an equation of state, a many-body input | an equation-of-state-independent age indicator |
| Gravity | the total is insensitive to a slow drift of the gravitational coupling at this precision | none here |
| Condensed matter, fluids, plasma | the solar interior is a plasma; its opacity and equation of state carry the whole uncertainty | laboratory opacity at solar interior conditions |
| Atoms, optics, mechanics | nothing new | – |
| Cosmology | nothing new; the same structure (a model-dependent age against a decay age) occurs for the oldest stars | oldest stars against the expansion age |

## Meaning, stated separately

**Emergent time.** A relaxation clock under conservation (a star burning hydrogen) and a counting clock (uranium decaying), run by different interactions, accumulated the same total over 4.57 × 10⁹ years to within a few percent. That is cross-clock transfer, the second requirement agreed on issue #163, over the longest shared history available, and only for the totals. The precision is set by what is not known about hot dense plasma, not by either clock. The result does not test whether the ratio was constant on the way.

**Emergent distance.** None. No study leaves the solar radius free as a length to be read; it is a calibration target in every one.

**Two levels.** The readings are oscillation frequencies and isotope ratios. The scales that turn them into ages are a stellar model with laboratory cross-sections and opacities, and half-lives counted against laboratory seconds.

**Planck's constant.** Not involved, except through the reaction rates and opacities supplied to the models.

## What would sharpen it

1. Decay against decay in one object with laboratory half-lives only (uranium–lead against rubidium–strontium or potassium–argon). Sharper by about ten, and it compares a strong-and-electromagnetic clock with a weak one.
2. Clocks started at different epochs along one history, to test the ratio and not the total.
3. A seismic age in which equation of state, opacity and composition are nuisance parameters with stated priors.

## Replay

`python3 post-score/replay.py <empty dir>` from a clean copy rebuilds both reading files, both scores, the checks after the score, the rehearsal and the figure, and compares them with the committed files. Log: `clean-replay.log`.
