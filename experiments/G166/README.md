# Reproduce G166

Run `bash replay.sh` in this directory to recreate [the summary](observations.csv), [all timestamp bins](arrival_bins.csv), [numerical checks](checks.csv) and [the figure](figure.svg). Read the [preregistered comparisons](protocol.md) and [results](result.md). The physical CTMC terminal reaction is implemented in instrument.py; quantum.py uses the B27 two-particle Hamiltonian. Four-point Gaussian quadrature integrates each bin, with a six-point held-case check. Each artifact is self-contained. [Environment](environment.txt)
