# G183 · Two routes for an optical delay with the same redshift

The two-sheet round-trip delay was **1.12513819** times the flat echo in both simulated worlds. Their predicted and observed echoes agree across every tested source. This degeneracy extends to each cell. At the same local lapse N a proper spatial factor B and a photon-specific index n enter the travel time only as Bn/N. Swapping the same positive factor from B to n preserves every arrival. The lapse-only rule still fits the point calibration and missed all four nonzero echo ratios at tolerance 0.001.

The algebraic supplement asks Z3 four real-arithmetic questions about a cell. Equal redshift and light transit allow different spatial factors. Equal independently fixed rod pitch and equal cell rod count eliminate that freedom within the stated model. Allowing the pitch to change restores it. The G184 corridor instrument provides the finite-resolution spatial readout for this pair of worlds. The exact algebra concerns one cell and imposes no unique profile from measurements of a finite number of paths. [Hypotheses, solver queries and witness](identifiability/README.md)

The experiment uses a supplied null propagation or optical-medium law and a supported static source. The echo constrains a combination of couplings and does not by itself identify a spatial metric. The setup is synthetic; the earlier Cassini and Galileo summaries provide the motivating degeneracy only.

## How the predictions were tested

A reference transition registered 100,000,000 cycles while the short-fixture interior transition registered 95,839,047. The fitted coupling was 0.084999990653. The experiment committed this fit and both rivals’ numerical forecasts before generating the held readings. The predictor was given the source positions, strengths, boundary geometry and candidate field laws. The source coupling was the only fitted parameter. Each pass count below excludes the flat control and retains all eligible predeclared source/energy combinations.

| Synthetic fixture | Frozen forecast | Held rows passing | Largest absolute error |
|---|---|---:|---:|
| metric | metric | 4/4 | 1.801e-08 |
| metric | photon medium | 4/4 | 1.801e-08 |
| metric | lapse only | 0/4 | 0.0648245987 |
| photon medium | metric | 4/4 | 1.801e-08 |
| photon medium | photon medium | 4/4 | 1.801e-08 |
| photon medium | lapse only | 0/4 | 0.0648245987 |

Errors use absolute difference in reading/flat ratio, with limit 0.001. The flat controls gave unit ratio in both worlds. The largest 512-to-1024-grid change was 2.46e-08 in score units at the stored precision, below the 0.0005 registered refinement limit. The table represents deterministic synthetic instrument readings. There are no sampled population error bars. The simulations use an explicit boundary time; a common static source alone does not yield an emergent-time dynamics.

[Protocol](protocol.md) · [Frozen numerical forecasts](predictions.csv) · [All measured ratios and errors](observations.csv) · [Instrument records](raw.csv) · [Figure](figure.svg) · [Replay](README.md)
