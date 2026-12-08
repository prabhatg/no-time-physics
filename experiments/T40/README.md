# T40 · Interferometry of ordered spin rotations

[Result](result.md) · [Protocol](protocol.md) · [Visibility and phase plot](figure.svg)

Run `bash replay.sh`. The replay verifies all inputs and forecasts against their pre-score SHA-256 values, rebuilds the quaternion forecast and propagates a complex path–spin–marker density into a fresh temporary directory. It compares the new tables with the archived observations and renders the figure. [Recorded environment](environment.txt)

| File | Contents |
|---|---|
| [T28_calibration.csv](T28_calibration.csv) | Copied T28 calibration including the H and M pulse areas |
| [cases.csv](cases.csv) | Arm order, spin polarization and marker overlap |
| [locks.json](locks.json) | Pre-score hashes of protocol, inputs, forecasting code and forecasts |
| [predict.py](predict.py), [forecast.csv](forecast.csv), [forecast_maps.csv](forecast_maps.csv) | Quaternion predictions for ports, coherence and spin maps |
| [observe.py](observe.py), [util.py](util.py) | Independent Pauli-matrix model and I/O helpers |
| [observations.csv](observations.csv), [spin_tomography.csv](spin_tomography.csv) | Detector probabilities and measured maps |
| [joint_density.csv](joint_density.csv) | Complex entries of each final joint density, indexed as path ⊗ spin ⊗ marker |
| [equal_map_witness.csv](equal_map_witness.csv) | Unpolarized comparison yielding the same pair of final spin maps and opposite center ports |
| [checks.csv](checks.csv) | Forecast errors, controls, tolerances and pass flags |
