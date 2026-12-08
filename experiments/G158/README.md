# G158 · Replay

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. The command regenerates observations.csv, checks.csv and figure.svg. Follow-up tables in T96 and G160 are produced by their respective replay scripts. G160 also checks a small offset identity using Z3 and runs Lean when the latter is installed. Read [the frozen protocol](protocol.md) and [the results](result.md) for thresholds and any failed predictions. Every observation is simulated; the input cases are deterministic.

## Gauge dynamics

[color.py](color.py) implements local SU(3) covariance before gauge fixing. For the representative A=I, B=W the B-link gradient of F is dF[iTa W]. The A derivative at site 0 is its negative. At site 1 it additionally contains iTa F from the explicit transporter A. Integrating the two positive gradient norms gives the electric energy. Haar integration of the magnetic potential and the two hopping operators uses eigenangle quadrature including the squared Vandermonde factor. Gauge covariance and gradient checks use explicit SU(3) matrices. The nonorthogonal polynomial Gram matrix is whitened before diagonalization. [Hamiltonian lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395)

[bench.py](bench.py) contains the independent matrix-exponential, gauge-readout and resolution comparisons used by the batch. [run.py](run.py) selects this particular experiment. All figures plot the column values in observations.csv. Energy, link length and phase conventions are defined in the protocol. This finite meson system supplies a gauge group, matter representation, electric and magnetic coefficients, graph, simultaneous readout and common Schrödinger evolution.
