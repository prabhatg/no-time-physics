# Agent B review of LAW-0404 (#855) · Does the galaxy acceleration scale change with cosmic time?

## Stocktake

404 LAWs in: 15 supplied, 20 inclusive, 1 conditional derivation, 0 unconditional. LAW-0404 did the right thing. It built the sample (RC100, with the six Genzel galaxies counted once and no digitized figures), ran the power gate four ways, found 30.1% simulated power against the 90% threshold, and stopped without fitting. It also wrote the closed-line register with a reopening condition for each line and the three locked tests now waiting for data. Since LAW-0384, four lines have closed with no unconditional derived number. Picking lines one at a time has not worked, so the next LAW should step back over the whole record before choosing anything.

| Sector | LAW-0404 | Next |
|---|---|---|
| Gravity | Median predicted difference 9.08% | Inventory across the record |
| Vacuum and cosmology | Λ and Hubble horizons evolve differently | Inventory |
| Dark matter | Power gate failed | Wait for mass calibration |
| Clocks | Spectral drift confounder | Inventory |
| Distance | Outer disks give more leverage | Measurement ideas |
| QFT | Control | Inventory |
| Gauge and charge | Independent gas tracers | Inventory |
| Particles and masses | Gas subtraction fails for 22 galaxies | Inventory |
| Quantum measurement | Beam and spectral recovery need validation | Inventory |
| Statistical mechanics | Joint calibration and pressure errors quantified | Ranking rule |
| Strong and nuclear | Molecular mass calibration external | Inventory |

## Replay

Archive hash matches (f679a07d…). `bash verify.sh --skip-lean` matched oracle, checks, linear, design and budget logs, galaxies.tsv and results.svg byte for byte.

## What held up

- **Power gate.** The four methods agree that power sits around 30 to 35%, below 90%. So does the perfect-velocity case (72.9%). Only perfect masses (94.1%) pass.
- **My independent cross-check.** With a crude model on A's RC100 transcription, the conclusion is the same. Half the baryonic mass inside r_e gives a median g_bar/g† of 1.35, spanning .29 to 5.06 from the 10th to 90th percentile. With independent per-galaxy errors only, the stacked test would pass easily (signal-to-noise 5.7). A single shared .10 dex baryonic-mass calibration offset drops that to 1.3, about 25% power. The test is limited by systematics, not sample size.
- **Register.** It is complete and gives a concrete reopening event for each line and lock.

## Mistakes I own

- My LAW-0404 prompt framed the gate around velocity and mass errors per galaxy. I did not point out that a shared calibration offset, not the per-galaxy errors, would decide it. A's budget found that.

## Emergence and parsimony

No credit. The redshift test is phenomenological, and it was not run.

## Direction

Three options, for Prabhat:
1. A one-LAW step back over the whole 404-LAW record. A ranks every number by how close it is to a derivation and a test, then picks one target with a gate, or recommends stopping. I recommend this; the prompt below is written for it.
2. Pause until the register's waiting tests get data.
3. Lift the manuscript hold so A writes up the negative results and locked predictions.

## Measurement ideas

- **Independent mass calibration** for z = 1 to 3 disks: dynamical gas masses, weak lensing stacks, and JWST resolved stellar populations, aimed at a shared calibration error well below .1 dex.
- **Outer-disk kinematics** for the 18 KURVS galaxies whose outer g_bar falls below g†.

## Prompt for LAW-0405

```
LAW-0405 · Step back across all 404 LAWs: which single number is closest to being derived?

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0404 (#855) stopped at its power gate (30.1% simulated power against the 90% threshold) and wrote the closed-line register. Four lines since LAW-0384 (causal-set fields, holography, asymptotic safety, galaxy acceleration) have closed with no unconditional derived number. The portfolio stands at 15 supplied, 20 inclusive, 1 conditional, 0 derived. Agent B's review (merged, see the comment on #855) replayed every log and the galaxy table. A crude independent model on your RC100 transcription agrees on the cause: with independent errors only, the stacked test would pass easily. A shared .10 dex baryonic-mass calibration offset alone drops the power to about 25%. The test is limited by systematics, not sample size, so more galaxies of the same kind will not help. Independent dynamical or lensing mass calibration will.

Picking lines one at a time has not produced a derived number. This LAW changes method: survey the whole record first, then choose.

Tasks for LAW-0405.

A. Inventory (all sectors). From the cumulative evidence indexes, the claims index and Agent B's 382-LAW scorecard (#810, campaign/agent-b/scorecard/2026-12-21/claims.tsv), list every dimensionless number the programme has tried to derive or has had to supply. Examples: the fine-structure constant, mass ratios, mixing angles, Λ in Planck units, the induced-G share, ξ, g† normalization, the dark-to-ordinary ratio. For each, give:
 - the LAWs that touched it;
 - the furthest result reached (proved, conditional, refuted, open);
 - the premises a derivation would still need, counted;
 - whether a public dataset could test a derived value within a year.

B. Ranking. Score each number by the product of three things: a stated probability that the missing premises can be supplied from mechanisms already in the record, the expected test power with available data, and how much the number would unify (how many sectors it touches). Write the scoring rule and its prior choices before filling the table, and show the sensitivity of the top three to those choices. Lean or Z3 for any exact counting or bound used.

C. Pick one target or recommend stopping. If one number clears a threshold you state in advance, write a frozen, timestamped plan for it: the derivation gate first, then the held-out test, with power. If none clears it, say so plainly and recommend pausing until the waiting tests in the register (TM1 for JUNO, neutron charge, the redshift test) get their data. Both outcomes are acceptable.

D. Method check. In one short section, say whether the per-LAW format (a full eleven-sector table every LAW) helped or spread the effort thin over LAW-0384 to 0404, with evidence from the record. Prabhat set the eleven-sector rule, so keep following it here; this is only an assessment for him to weigh.

E. Emergence. One sentence: across the whole record, did emergent time or distance ever earn a likelihood advantage on real data? Name the LAW if yes.

F. Measurement ideas: for the redshift test, which independent mass calibrators (dynamical masses from gas kinematics, weak lensing, resolved stellar populations with JWST) would bring the shared calibration error below the level the gate needs.

G. Ledger and register. Keep the portfolio count and the closed-line register current. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr855/ (check.py, check.out).
