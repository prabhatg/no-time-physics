# Replay T21

Run `bash replay.sh` in this directory to verify frozen input hashes, regenerate exact forecasts, rerun all 21 transport cases, recompute signed terminal densities and compare to saved data. The replay reconstructs all word predictions using only newly recomputed isolated probe readings, signed exchange convention and spectator rule. The frozen T21 forecast itself used T19/T20's two supplied exact rotation pairs before numerical scoring. It also reruns an exact rational triangle calculation added after the primary results.

Run `bash replay.sh --formal` to include the Lean and Z3 checks. The formal script requires Lean on PATH and a Z3 command or shared library. [Formal scope and dependencies](formal/README.md) · [Reference environment](environment.txt)

- [Frozen protocol](T21_protocol.md), [prediction source](forecast.py), and [exact forecasts](forecast.csv) give all deterministic inputs. The forecast rational coordinates are (s,u,v) in the physical vector (s,−iu,−iv). Each pair of re/im columns is a complete density-matrix entry.
- [transport.py](transport.py) implements the conventional first-click propagation, independent full-space generator/balance and scalar benchmark. [run.py](run.py) scores each case and calculates the figure. Use `python3 -B run.py --out /tmp/T21` to retain regenerated outputs.
- [calibration.csv](calibration.csv) contains isolated primitive populations and signed quadratures. [readings.csv](readings.csv) gives word, transport setting, shortcut, conditional populations, signed quadratures, purity, click mass, mean first-click time and benchmarks. Mean times are in ℏ/J.
- [density.csv](density.csv) contains both unnormalized first-click estimates and the frozen conditional prediction. [tails.csv](tails.csv) gives every terminal first-click integration gate used by the numerical benchmark. [checks.csv](checks.csv) preserves all 214 frozen criteria. [Figure](T21_transport.svg) · [Results](T21_result.md)
- [Exact triangle source](exact_triangle.py) and [rational triangle outputs](exact_triangle.csv) check the signed stress-case result using integer linear algebra. The replay requires byte-identical rational tables and compares numerical CSVs to 1e−9 absolute and 1e−8 relative tolerance. Every categorical outcome must agree.

The graph, word, coupling scales, conventional time evolution and irreversible terminal jump are part of this model. T21 changes the register that executes the event word; it does not derive the gate law or the physical progress coordinate.
