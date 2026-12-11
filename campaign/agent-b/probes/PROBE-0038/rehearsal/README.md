# PROBE-0038 · rehearsal (before the freeze)

`python3 rehearsal/run.py rehearsal/out` (about 20 s). The reader is Agent A's draft, copied untouched from `94d33b5c` (`predict_agent_a_94d33b5c.py`, SHA-256 `3491a3459e08b89844123eb1b00af1c7d9414c805947b046708184d7c144cc68`). It needs NumPy and SciPy.

| Variant | Verdict |
|---|---|
| public seeds r1–r5 | PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK |
| F replaced by the E1 call (r1) | **FAIL-HOLDOUT; GAIN-LAW-NOT-BROKEN** (and the refusal arm fails) |
| the low-contrast run called (r1) | **REFUSAL-NOT-AS-REGISTERED** |
| one count added to one gate fringe of co-scaled world Y (r1) | **COLLISION-BROKEN** |
| calibration phase-step records replaced by their baselines (r1) | **WITNESS-FAILED** |

## Margins on r1–r5

- **F:** at most 0.090% on any gate ratio and 0.32% on either clock, over 10 called runs per seed. Both stress runs (dead time 0.002 with background equal to the signal) are included.
- **Gain law:** E1 and E2 miss world Y by about 12%; F is right on both worlds.
- **Low contrast:** refused every time.
- **Witness:** largest phase-step error 0.026 rad, against a tolerance of 0.1.
- **Reference-free sensitivity:**
  - wavelength drift off by 9.7% to 16.5%;
  - pitch drift off by 9.7% to 15.3%;
  - co-scaled world Y off by 14.7% to 19.7%;
  - the same-grid reference reads all of these within 0.05%.
