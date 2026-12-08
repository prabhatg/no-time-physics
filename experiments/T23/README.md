# Replay T23

Run `bash replay.sh` with the dependencies in [environment.txt](environment.txt). The replay validates both frozen hashes, including the original blank-port display, recomputes the local and global scattering calculations and time-evolved packets in a fresh directory, compares the tables field by field, and checks dark-port outputs explicitly. It regenerates the SVG.

```sh
PYTHONDONTWRITEBYTECODE=1 python forecast.py --out /tmp/T23-forecast
PYTHONDONTWRITEBYTECODE=1 python run.py --reference /tmp/T23-forecast --out /tmp/T23-score
```

- [Protocol](T23_protocol.md) and [result](T23_result.md) give geometry, measures, competing predictions, thresholds, and limitations.
- [Calibration and local forecast](forecast.py) predicts by cascading calibrated two-sided material scatterers at each momentum. [Spectrum table](spectra.csv) holds probability quadrature weights, not probability densities.
- [Independent global calculation](run.py) solves the open finite device using outgoing self-energies. [Packet time propagation](realtime.py) separately evolves initially localized packets with a Chebyshev expansion of the complete real-space Hamiltonian.
- [Full predicted density matrices](predicted_density.csv), [global matrices](benchmark_density.csv), and [finite-packet positions traced over each lead](realspace_density.csv) use S,A,B basis order and per-launch normalization. Undefinable conditional readings are marked `nan`.
- The [original Git records](history/README.md) preserve the two pre-score commits in readable form. The protocol was committed at bafc3ea44acc856acf4e85f4b3edfdedb2497c31 and the forecasts at e30f5040435d81ad65c255134bc5fdb45c50cf4b. The [forecast manifest](forecast.sha256) refers to those original bytes. The two corrected display files have their original versions in original_display/.
