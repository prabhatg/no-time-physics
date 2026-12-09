# LAW-0026 · Linked return records, spin and reset heat

Agent A owns this executed simulation. The wall timing pointers, phase integrator, coding algorithm and calorimeter are Agent B’s independent software instrument. The original design, its stopped apparatus, the replacement forecast, the public issue, and the numerical outcome are stages of one question. [Family issue #48](https://github.com/prabhatg/no-time-physics/issues/48) · [B’s public issue and opening](https://github.com/prabhatg/no-time-physics/tree/7925600ff59570b7431a3525021e858edd37817e/campaign/agent-b/instruments/LAW-0026-v2) · [Study result](result.md)

| Record in this archive | What it establishes |
|---|---|
| `v1/` | The first forecast was frozen publicly at `f61e628ff825920765a2fb3cf0fa33a4653ea859`. Its apparatus used the predictor's own spin constants. Agent B exposed the circularity before any held trial. The failure is preserved at `ca538e8496651d3526696811bc0df4b24c230f92` and in the later `e4c9242f` checkpoint. |
| `v2/` | Original public prospective protocol, forecast, scorer, calibration assumptions and source audit at `896143f6fbfee6456243b44df4ae40dfd75ae01a`. |
| `public-instrument-sources.json` | Verified source paths, Git object IDs and SHA-256s of the independent apparatus and calibration frozen at `84623ad38c5e31bbe557cf7e297745e1fc365f7a`, together with the opened forecast, issued counts, ordered event stream, coin receipt and configuration from `7925600ff59570b7431a3525021e858edd37817e`. Each of these 17 objects is downloaded from its listed public source for replay. |
| `score.json`, `inputs.json`, `result.md`, `law0026-results.png` | The scored simulation, input receipts, scientific interpretation and primary result figure. |
| `source-history.json`, `history.bundle` | Path-limited archival projections of original public commits. The bundle records the projection order and includes B’s public references. Its commits were assembled after scoring. The dated public commits listed in the manifest establish prospective provenance. |

## Clean replay

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In a fresh extraction of this directory, verify the enclosed files and give the script a local clone of the project. If required revisions are missing, fetch the three commit IDs before proceeding.

```sh
sha256sum -c SHA256SUMS
git -C "$PROJECT" fetch --no-tags --filter=blob:none origin \
  84623ad38c5e31bbe557cf7e297745e1fc365f7a \
  896143f6fbfee6456243b44df4ae40dfd75ae01a \
  7925600ff59570b7431a3525021e858edd37817e
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python replay_archive.py --repo "$PROJECT"
python replay.py "$PROJECT" > /tmp/LAW-0026-score.json
cmp score.json /tmp/LAW-0026-score.json
python plot.py "$PROJECT" --out /tmp/LAW-0026-result.png
```

For offline scoring on another machine, run `python materialize_inputs.py "$PROJECT" /path/to/inputs` while the public objects are available. Copy that folder and this archive to the offline machine, then run `python replay_archive.py --inputs /path/to/inputs`. The replay checks all 17 object hashes, B’s salted forecast opening, the frozen scorer and forecast, both coin openings, all ordered event bytes, complete issued denominators, realized code lengths, controls and each model’s decision. Configure `PROJECT` as an absolute path for the Git-backed commands. To inspect the scoped history, run `git clone --branch study history.bundle scoped-study` and run `git tag --list`.
