# Replay T13

[Frozen protocol](T13_protocol.md) · [Experiment report](T13_result.md) · [Reference environment](environment.txt)

From the experiment directory:

```sh
sha256sum -c protocol.sha256
sha256sum -c lock.sha256
tmpdir=$(mktemp -d)
python run.py select --out "$tmpdir"
python run.py score --lock "$tmpdir/locked.csv" --out "$tmpdir"
```

To measure B on the published inputs without rerunning the search:

```sh
python run.py score --lock locked.csv --out "$(mktemp -d)"
```

The selector accepts a fresh output directory, reads the two independent calibrations and evaluates only A phase, A population and chain occupancy on the routes. Its [trace](selection_A_only.csv) includes every residual-vector evaluation and stage. Its [attempt summary](attempts.csv) gives the optimizer's termination reason and cost before refinement. [jacobian.csv](jacobian.csv) records the final diagnostic derivative. [locked.csv](locked.csv) and [lock.sha256](lock.sha256) fix the route controls and rest-based predictions. The scorer checks the digest, independently propagates both locked states, then writes the [primary score](primary.csv), [control checks](checks.csv), [readings](readings.csv), [raw matrices](density.csv), [projective analyzer probabilities](analyzers.csv) and [figure](T13.svg). [calibration.csv](calibration.csv) preserves the rest pulses used in the scalar forecast.

The six-control search has more free variables than matched constraints. Different numerical library versions can reach different points on the same solution set. Use the published lock to replay the same physical routes. The gated predictions use time units ℏ/J, fixed graph couplings and a specified closed receiver.

## Verified archive replay

From the repository or extracted-archive root, run `bash experiments/T13/replay.sh`. It checks the file manifest, repeats the A-only selection in a temporary directory, scores the published lock, verifies all four exact-certificate tables byte for byte, repeats the independent Chebyshev computation and verifies the graph coloring. Floating-point tables use absolute and relative tolerances of 10⁻⁹ against the stored evidence.

With a different optimizer version, `bash experiments/T13/replay.sh --locked-only` skips the underdetermined search and still scores and certifies both published routes. Add `--formal` to either command to replay the Z3 and Lean checks. The reference versions are Z3 4.13.3 and Lean 4.19.0. [Independent analyzer audit](audit/audit_checks.csv) · [Exact matching argument](certificate/README.md) · [Symmetry and three-outcome readouts](formal/README.md)
