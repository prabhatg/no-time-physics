# How to verify LAW-0101

Extract the archive and run **bash verify.sh** inside LAW-0101. Use [the baseline versions](environment.txt) with [these compiler and sampling additions](build.txt). The verifier checks the manifest, copies inputs, source and documentation to a fresh temporary directory, rebuilds all outputs without a network and verifies every hash. Compilers and floating point libraries can change an individual Markov history. Use the stated versions for byte comparisons. Other builds should check the identities, thresholds and chain statistics.

## Design order

Each protocol was committed locally before the associated scores. Public commits reproduce those trees with different Git identifiers. Public upload times are separate from calculation order. The same investigator wrote the primary and independent numerical paths. This is not a peer review.

| Decision | Public tree | Results |
|---|---|---|
| [Primary question](protocol.md) and [sector choices](sectors.md) | [ec70e74 local](https://github.com/prabhatg/no-time-physics/commit/16760bcf41bc4460b22362a5f18802ba3f5fae62) | [Rotor](rotor.csv), [internal readout](internal.csv), [matrix audit](quantum.log) |
| [Fluctuating gauge comparison](gauge.md) | [4d3445b local](https://github.com/prabhatg/no-time-physics/commit/040487854c54b4980dcc8a27edddaf9bf6b9a169) | [Gauge log](gauge.log), [chains](chains.csv), [blocks](blocks.csv) |
| [Thermal and growth transfer](transfer.md) | [f580257 local](https://github.com/prabhatg/no-time-physics/commit/1d09b66c9fb83b6800079e38b23c41560e45b053) | [Thermal tests](thermal.csv), [growth](growth.csv), [GR audit](growth.log) |
| [Relational clock and reference](clock.md) | [30019ee local](https://github.com/prabhatg/no-time-physics/commit/50a0185f1ff60220c9d50257a57f3a001561d86a) | [Clock readings](clock.csv), [cutoffs and phase budget](relational.log) |

The finite clock alignment, angle-mixture comparison, compensation diagnostic, threshold derivative and volume moments are exploratory. See [memory](memory.log), [twist](twist.log) and [moments](moments.log). The first heat integration had a small artificial entropy loss. Its [raw refinement record](raw.csv) and the adopted positive entropy form remain together. The fitted mass and coupling are carried over from LAW-0100. The original inputs and temperature control are retained. Each log maps to the Python file with the same stem, except for the proof tools. The inherited production and flux scripts are imported without modification.

## Data and figure

The [build script](reproduce.sh) compiles [gauge.cpp](gauge.cpp) and preserves the original [compressed sample table](gauge.samples.gz). Each whitespace-delimited row is ensemble, chain, sweep, count of upper radii, upper count in first time slice, normalized plaquette, hopping mean, accepted links and successful site changes. The reweighting code uses normalized weights separately for each chain. Ensemble numbers 0, 1 and 2 denote free, soft and fixed. The compressed rows can be inspected with gzip -dc. The random generator is mt19937_64 with four deterministic seeds per ensemble.

[Figure source](figure.py) · [Figure](results.svg) · [Hashes](MANIFEST.sha256)

- Panel A uses the conditional B column of [memory.csv](memory.csv) at orthogonal records and infinite overlap. Zero in the width column denotes the separate unselected diagonal protocol.
- Panel B uses dV in [chains.csv](chains.csv) with standard error across the four chains, including exact zero under the constraint.
- Panel C uses the total density in [thermal.csv](thermal.csv) at γ=1, 2,048 intervals, reference crossover scale and source. The line is the inherited target. [Condensate samples](history.csv) and [momentum bins](bins.csv) show the transfer.
- Panel D plots D/a from [series.csv](series.csv). The calibrated 40 GeV curves coincide. Growth in each of the four matched histories is separately checked against a second implementation.

## Formal limits

[Lean source](Sector.lean) · [Axioms](lean.log) · [SMT queries](checks.smt2) · [Solver outputs](solver.log)

Lean checks 18 implications over integer counts and scaled units, including equality along all finite comparison paths, exchange, the rotor lattice condition, the boundary derivative, moment sufficiency, compensation and charge transport. Z3 gives eleven exclusions and three witnesses. The half-shift changes the rotor characteristic from 0 to 1/2. Allocations (1,1) and (2,0) share a total despite different first-region counts. The equal-first-moment alternatives are replayed in twist.py, with all eight-unit assignments enumerated in moments.py. The real polynomial counterterm and entropy identities are conditional algebra. The complex operator criterion, continuum dynamics, quantum measure and empirical mapping are not Lean-certified. No solver unknowns or proof holes are accepted.
