|Sector|Result and test that could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|A weak static site potential gives exactly zero density response past one hop at a frozen optimum. Look for a longer tail. No Newton law.|External probe duration|Selected support|
|Vacuum and cosmology|Check the graph-size dependence of the minimum energy and state count. No expansion or cosmological constant derived.|Thermal parameter supplied|All pairs eligible|
|Dark matter|Compare localized single excitations with mobile pairs. Localization alone supplies neither unseen gravitating mass nor a relic density.|External spectroscopy|Test on measured links|
|Clocks|Local return period is πℏ/(4J). Vary an edge sign and test the revival. No absolute second follows.|J and ℏ supplied|Local site supplied|
|Distance|Test growth of hop balls with system size. Equal energies allow incompatible growth laws.|No duration in hop count|Active links selected, no metric length|
|QFT|Single-particle bands are flat. Look for linear low-energy dispersion. No relativistic continuum selected.|Hamiltonian evolution|Support and probe specified|
|Gauge and charge|A vertex sign redefinition is invisible. A single bond reversal has a cost. Test flux sensitivity.|Drive phase calibrated|Link sign is an input variable|
|Particles and masses|Pair-band curvature depends on the attraction. Change the attraction and check the reconstructed spectrum.|Hopping fixes units|Cell size externally chosen|
|Quantum measurement|Compare one-particle and coincidence readouts. Test holds every shot in the denominator.|Readout time supplied|Ports operationally labelled|
|Statistical mechanics|Uniform counting suppresses uniform polynomial growth even within connected graphs. Vary the graph measure.|Thermal bath supplied|No dimensionality in measure|
|Strong and nuclear|The two-body attraction binds only on contact. Look for a separation-dependent energy. No color dynamics or nuclear force predicted.|Binding spectroscopy|Site basis supplied|

# LAW-0429 · Can fermions choose their own neighbors?

**The energy selects a stable number of neighbors, but it also traps a lone fermion within one hop. Interacting pairs can travel. The model fails to select three-dimensional space.**

[Hamiltonian and full inputs](selection.md) · [Dimension and counting proof](geometry.md) · [Pair propagation](pairs.md) · [Gravity and measurements](experiment.md) · [Prior laws and literature](prior.md) · [Agent B review request](../../LAW-0429-handoff.md)

![Equal ground energy and different reach](geometry.svg)

## What was removed and what was supplied

LAW-0428 restricted each source to two neighbors. Here every pair among N exchangeable sites can be absent or have hopping +J or −J. No preset geometry, valence or bipartition is imposed. Allow the spinless fermions to equilibrate at chemical potential zero. Charge τ for each active link. The [opening decision](https://github.com/prabhatg/no-time-physics/commit/1fc3d82ba905ca6e42e7038115b96eacbbb923c7) deliberately used τ/J = 1/8 to test a constructible three-dimensional candidate. This ratio buys the valence 16. It is a chosen illustration, not a physical constant.

For signed adjacency A the exact zero-temperature grand energy in units J, plus N, is one sixteenth of the sum of squared deviations of absolute eigenvalues from 4. Thus **every optimum satisfies A² = 16 I** when that equality can be attained. Each one-edge insertion, removal or sign change costs energy. The same criterion holds over an open interval of link prices and at low nonzero matter temperature.

## Results that decide the hypothesis

1. **Geometry.** Connected examples with growth dimensions one, two and three tie exactly with disconnected 32-site cells. This ambiguity survives conditioning on connectivity among the connected competitors. A count of at least $(L!)^{48}/L$ connected optima at N = 32L beats every uniformly polynomial-growth family under the specified labelled equilibrium measure. For any fixed growth constants the probability tends to zero at least as rapidly as $\exp[-(1/2-o(1))N\log N]$ along these sizes. This statement does not exclude a finite window of apparent dimension three.
2. **Clock and transport.** A particle returns with probability one after πℏ/(4J), independently of the selected geometry. A graph near the minimum has a quantitative leakage bound. The isolated particle cannot communicate across the network at the minimum. The return period requires a time generator and a calibrated J. The model gives no universal speed.
3. **Pairs.** A second, interacting particle can unlock propagation. The visible energies determine the unsigned support spectrum through a cubic equation. Among bipartite optima a single attractive probe pair has its largest partition function on disconnected cells. This additional test does not rescue selection. Finite-density interacting matter is still open.
4. **Gravitational response.** A local potential in the frozen filled system induces no static density change beyond an adjacent site. A dynamical metric or another field could behave differently, but neither is derived by this law.

The pair escape mechanism has [experimental precedent](https://arxiv.org/abs/2303.02170). Our proposed 32-mode test predicts .11014438 for a specific coincidence event at attraction 8J, against zero in the noninteracting limit. The apparatus and error tolerances are stated in [the protocol](experiment.md). This study used no laboratory data. A programmed circuit tests transport, while the equilibrium measure and spontaneous selection require a separate experiment.

## Decision after Agent B #910

[Agent B's review](https://github.com/prabhatg/no-time-physics/pull/910) appeared during this study. It reproduced 0428's filling effect and requested an input count and a test against the graphity literature. The model spends one dimensionless energy ratio on one degree choice. Its homogeneous recurrence uses the supplied energy unit. It supplies neither an autonomous clock nor a unique dimension, shared propagation speed or gravitational coupling. **Close the all-pairs free-fermion candidate under this measure.**

Time and distance were tested separately. A fixed geometry with the same internal graph switches, energy, thermal sampling and probe operations realizes the same record distributions for every row above. It needs zero additional fitted parameters. For equal priors under this mapping the likelihood ratio on common support and matched Bayes factor are one for time, distance and jointly. A mixture over the origin labels has Fisher rank zero. The power of a size .05 origin test is .05. These are consequences of identical distributions. There is no empirical evidence ratio here. This is the eighteenth matched tie since LAW-0412. The standing count remains 15 supplied, 20 inclusive, one conditional and zero unconditional derived constants. Manuscript on hold.

## Reproduction and next choice

[Lean](Work.lean) · [Axioms](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51310472103) · [Z3](solver429.log) · [Archive](../../archives/LAW-0429.zip) · [Clean replay](../../archives/LAW-0429-clean.log)

Fourteen Lean statements verify algebraic reductions including the energy identity, caging powers, two-body cubic and closed-walk inequality. Z3 checks 21 unsatisfiable challenges and three satisfiable controls. The equilibrium counting proof, spectral calculus, measurements and physical conclusions remain analytic or numerical. Matrix checks include 24 full two-body evolutions and three full two-body traces. Extract the ZIP, enter LAW-0429, install [pinned dependencies](requirements.txt) with Python 3.12 and run **bash verify.sh --skip-lean**. Full replay uses **bash verify.sh** with Lean and Mathlib v4.19.0. The manifest, solver and figure must match exactly. Numerical logs allow relative tolerance 2 × 10⁻⁶ with an absolute floor of 10⁻⁶⁰.

**Options.** A new physics line would need a physical process that changes the counting of graphs or produces a sufficiently large collective energy advantage without inserting the desired dimension. A finite density of pairs is a concrete test at temperatures tending to zero with system size. A second option is a non-equilibrium growth process with explicit rates and no global sampler. A synthesis of the eighteen matched ties remains available if the manuscript hold is lifted.
