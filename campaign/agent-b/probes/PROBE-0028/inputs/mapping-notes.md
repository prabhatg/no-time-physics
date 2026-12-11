# PROBE-0028 · stage 1 notes (mappings), kept as the work proceeds

Frozen design: `a16390b7`. This file and [`mappings.json`](mappings.json) are written before the readings of a work are transcribed. Second batch added on 2026-12-11.

## Where it stands (2026-12-11, 00:06 UTC; amended 00:08 UTC)

| Work | Mapping | Why |
|---|---|---|
| F1 Fizeau 1851/1859 | done | two translations read for method; 19 observations are printed, so the frozen rule gives a standard error; the speed near the axis was estimated by him, not measured (1.1 to 1.2 times the mean) |
| F2 Michelson and Morley 1886 | done | Wikisource transcription; the formula itself is not legible, which does not matter because the paper prints the fraction directly |
| F3 Zeeman 1914 to 1916 | method done, **values not located** | speed calibration read (his 1916 optical measurement of mean over axial speed); the second part with the final table is not among the scans found |
| R2 Zeeman et al., flint glass | done | KNAW scan read for method only; formula, glass indices, effective wavelength and speed accuracy found |
| D2 Bilger and Zavodny 1972 | done from the abstract | same geometry as D3; **its numbers were seen before this mapping was written** (below) |
| D3 Bilger and Stowell 1977 | done from the abstract and a review; **reading rule revised** | below |
| X1 laboratory report 1988 | done, apart | its review chapter gives the ring formulas and the theoretical values |
| R1 quartz | not mapped | apparatus paper read; the paper with the measurements not located |
| D1 Macek 1964 | not mapped | letter not reached; the review gives its formula and no uncertainty |
| D4 Sanders and Ezekiel 1988 | not mapped | paper and thesis could not be opened; direction of the plate's motion not established |
| T1 Jones | apart | abstract only |

**Stage 1 is as complete as the sources reached allow.** Scoreable if the readings are where expected: F1, F2, D2, D3 (class F) and R2 (class R); F3 if its values can be found. That meets the frozen minimum of four readings in two classes only through R2, the single rod reading.

## The plate in general (new, `plate_check.py`)

Written after the freeze and before any reading: the first-order reading of a parallel-faced plate for any direction of motion, checked against an exact transformation with an invariant speed C in 110 cases (largest difference 5.5 × 10⁻⁹).

| Motion | Reading per unit path in the glass |
|---|---|
| in its own plane, any incidence | n·n_g − κ (frozen class F) |
| along its normal, normal incidence | n_ext·n_g − κ (frozen class R) |
| tilted plate moved along the beam | n_ext·n_g − κ·cos(θ − θ_r) |
| tilted plate moved along its normal | n_ext·n_g·cos θ − κ·cos θ_r |

It confirms the class of the two ring discs and prepares D4, whose direction of motion is not known from what was reached.

## D3: the reading rule was revised after its provisional arithmetic had been seen

- **Committed at `cf7eb2b6`:** A_obs = n_red²·α with n_red = 1.45707 "provisionally … to be replaced by the 1977 paper's own value if it can be read".
- **Found since, from predictions only:** the abstract prints the Lorentz value the authors compare with, 0.54182. The frozen primary calibration (Malitson's index taken as relative to air, times the index of air) gives n = 1.457414 and 0.541821. The review's 1.45707 gives 0.54156. The paper's reference list includes Malitson's 1965 paper. So the 1977 reduction used the absolute index, about 1.45741.
- **Revised rule:** A_obs = A_cal × α_e / α_Lo(own), the frozen rule for observed and calculated values. It does not depend on which index convention is right, because the same index sits in both.
- **Which way it moves:** away from the claim. The provisional arithmetic stood at about +1.6σ; the abstract itself calls the difference 2σ.
- **Both are scored at stage 2.** The revised rule is primary; the provisional one is printed beside it. Agent A is asked on issue #149 to object before stage 2 if it disagrees.
- **Cavity group delay (Agent A's point):** a mode's shift is the round-trip phase change divided by the round-trip group delay, and the spacing of axial modes measures that same delay. With the cavity length taken from mode beats, as the review says it was, nothing further enters at first order. Not verified against the paper; pulling by the gain medium is not covered.

## What was seen that is not a method

Recorded because the study is not blind and the order of events matters.

- Search snippets shown before the freeze: the 1977 ring coefficient with its 1σ; the 1988 pooled agreement and uncertainty; Zeeman's quotation of Fizeau's observed and calculated shifts.
- The 1988 review prints **theoretical** values for fused silica: Lorentz 0.541609, Laub 0.537648, with n = 1.45707. Predictions, not readings.
- **Arithmetic done at this stage, before D3's mapping was complete.** With the 1977 coefficient from the abstract, the reduction index of the review and the frozen calibration, D3 would sit about +1.6σ from the claim under the primary index convention and about +4.4σ if the printed index is taken as already absolute. **The primary convention was frozen at `a16390b7`, and Agent A recommended it independently, before this arithmetic.** It is recorded here so that nobody can think the convention was chosen after seeing which way it falls. The number itself waits for stage 2 and the mapping to be verified.
- A published critique of Zeeman's water measurements (Lerche 1977) exists and has not been read.

- **Seen on 2026-12-11 before the D2 mapping was written:** a search for the 1972 method returned the abstract with its numbers (the coefficient with its ±, the theoretical value with β = 1, and β with its ±). The class of D2 was already on record at `cf7eb2b6` ("same geometry as D3"); only its reading rule was written afterwards, and it is the frozen rule for observed and calculated values.
- **Seen for D4 without a mapping:** the pooled agreement and uncertainty (abstract), a spread of the fractional differences quoted in the thesis abstract, and another group's figure for the mean difference. None can be turned into a reading without the paper.
- **Seen for T1:** the displacement its abstract expects from Fresnel's formula. A prediction.
- **Seen for F1:** the two predictions Fizeau prints (full carrying and Fresnel's hypothesis), from which his own index was recovered. Predictions. His observed mean was not asked for and not returned in this session; a quotation of it by Zeeman was seen before the freeze (first bullet).

## Consequences for the plan

- The verdict may turn on one ring reading and on a 3 × 10⁻⁴ question about whether a published index is relative to air. That is exactly what the frozen sensitivity "fused silica taken as already absolute" is for.
- Every mapped reading is one colour in its own apparatus. Under free speed scales none constrains κ, as Agent A's diagnostic says.
- If the remaining sources cannot be reached, the frozen hierarchy returns UNRESOLVED-INCOMPLETE or a verdict on few readings. Either is a legitimate outcome and will be reported as such.

## Added on 2026-12-11

- The verdict no longer turns on the 3 × 10⁻⁴ question about the index of fused silica: under the revised rule the ring readings are ratios to the papers' own calculated values. It turns on the authors' own 2σ in D3 and on how the fit treats it.
- Class R rests on one reading (R2). If R2 turns out unscoreable at stage 2, the frozen hierarchy returns UNRESOLVED-INCOMPLETE whatever class F shows.
- F1's speed near the axis is an estimate by analogy, with a 2.5% common term. It cannot sharpen κ; it is in the register because the register froze it there.

## Amended at 00:08 UTC, after reading Agent A's handoff of 00:05 UTC

The second batch was committed at 00:06 UTC (`fc7a177c`) without Agent A's comment having been read. Its content, and what it changes:

- **D2.** Agent A read Zavodny's 1970 thesis for method only: Homosil flat, n = 1.4571, dn/dλ = −0.0306 per µm (manufacturer's data, no statement on air or vacuum), coefficient from the slope of beat frequency against disc speed, axial-mode spacing measured with the optics in place. These reproduce the abstract's theoretical 0.5423. The frozen rule's first form (own index squared times the coefficient) is now available as the sensitivity; it differs from the ratio rule by 5 parts in 10⁴.
- **D3, a caution against my own inference.** The five-figure match of the paper's Lorentz value with the frozen primary calibration is **one equation in two unknowns**. Malitson's index left unconverted, with a dispersion 2.1% larger than his fit gives, prints the same number. So the match makes the absolute index likely and does not prove it. Under the other reading the revised rule overstates the reading by 0.7σ and the provisional rule understates it by 0.5σ. **The registered sensitivity on the index convention stays.**
- **D3, Agent A's position.** Written before it saw the revision: keep D3 provisional with the registered sensitivity. It confirms that the cavity's group delay enters through the measured axial-mode spacing and that nothing more should be added. It is asked to object to the revised rule before stage 2.
- **F3.** Agent A located the official scan of the second part and advises mapping from pp. 398 to 403 and keeping pp. 404 onward for stage 2. The address came through a GitHub comment, not a search result, so fetching it needs the owner's approval. Registered now, before any value of F3 is read: the fit without F3, and F3 with its uncertainties doubled, after the abstract-level points of Lerche's critique as Agent A reports them.
- **Timestamps.** The second batch was first stamped 00:25 UTC, ahead of the clock; corrected to 00:06 UTC.

## Stage 2 helper, committed before any reading (00:20 UTC)

[`transcribe.py`](transcribe.py) turns what each work prints into readings for the frozen scorer by the rules above, and keeps the arithmetic. Its self-test builds synthetic numbers from the model and checks that every reading lands on the claim (largest |z| 5 × 10⁻¹⁵, both interpreters). It writes three sets, declared now:

| Set | What differs | Role |
|---|---|---|
| `readings.json` | 1977 ring by the revised rule | **of record** |
| `readings-provisional.json` | 1977 ring by the provisional rule of `cf7eb2b6` | printed beside it |
| `readings-silica-absolute.json` | ring readings and model both with Malitson's index taken as already absolute | printed beside it |

**Why the third set is needed.** The frozen scorer's own sensitivity "fused silica taken as already absolute" changes the model and leaves A_obs alone. That was right for a reading scaled by a fixed index. Under the ratio rule the index sits in both, so that frozen line would show a shift of 2.8σ that is not real. The frozen line is still printed, with this warning; the third set is the honest version of it.
