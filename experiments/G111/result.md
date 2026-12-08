# G111 · Pair screening makes static-pair energy an ambiguous distance standard

With link tension fixed to one energy unit and matter energy 0.9 per charge, the static-pair energy was **1.8** on chains of three, four and five links when hopping was disabled. An independent optical counter measured **6, 8 and 10 ticks**. In the lowest-energy state two dynamical charges screen the two external charges. Extending an empty intervening chain then costs no further string energy.

| Links | Potential, hopping 0 | Potential, hopping 0.2 | Bare unbroken string | Optical return, ticks |
|---:|---:|---:|---:|---:|
| 1 | 1.000000 | 0.967000 | 1 | 2 |
| 2 | 1.800000 | 1.731772 | 2 | 4 |
| 3 | 1.800000 | 1.750175 | 3 | 6 |
| 4 | 1.800000 | 1.750282 | 4 | 8 |
| 5 | 1.800000 | 1.750284 | 5 | 10 |

These entries are potential energies V(L) relative to the matched vacuum at that length. At finite hopping the increase from four to five links was approximately 1.32 × 10⁻⁶ energy units. The small slope means that finite-precision energy readings make a poor length standard in this regime. The exact degeneracy applies to zero hopping. At five links and finite hopping the charged ground state's electric, matter, and kinetic contributions were 0.090535, 1.827067, and −0.238657; subtracting the vacuum energy of −0.071338 yields 1.750284. Raising the matter cost to 1.6 gave V(5)=3.140669.

In this explicitly dynamical Z₂ link model, flipping an electric link simultaneously flips both adjacent matter occupations and conserves the local parity form of Gauss's law. An electric-basis forecast eliminated the dependent matter bits; the independent evaluator constructed a sparse Hamiltonian on all matter and flux bits, selecting the physical ground sector with a positive penalty for each Gauss violation. The resonance wording in the protocol referred to the positive one-link response criterion. What was scored was its static energy; no driven resonance or spectral line was measured. Ideal spectral access, open boundaries and one light tick per graph edge are supplied. Comparing the two external source sectors would require preparing the conditional ground states and accounting for external work. The finite ground-state comparison does not evolve the creation or breaking of a real string. All 193 numerical checks passed. Lean and Z3 separately verified conservation of the two endpoint Gauss parities at each local move.

This Hamiltonian uses a discrete Abelian gauge group. Screening by dynamical matter is the connection to the wider question of interaction-built matter. Quantitative claims about color, quarks, masses or QCD cannot be obtained from this model.

[Ground-state ledgers](observations.csv) · [Predictions](forecast.csv) · [Exact local identity](formal/LocalGauss.lean) · [Figure](figure.svg)

## Later driven measurement

A separately frozen [one-link spectroscopy supplement](spectroscopy/README.md) applied a finite external drive at the primary static gap. For pulse duration 256 ℏ/σ, the measured ground-line probability was **0.348745** at the predicted frequency, below **0.000154** at both nominal first-null side frequencies, and zero with a forbidden projected source flip. The supplement’s 110 checks run through the ordinary replay and are counted separately from the 193 primary checks. [Lab-frame observations](spectroscopy/observations.csv) · [Supplement protocol](spectroscopy/protocol.md)
