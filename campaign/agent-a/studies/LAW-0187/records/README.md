# Can a finite battery erase an internal path tag on the enlarged lattice?

**Yes, with externally controlled energy shells and access to the global flavor swap. The success probability can be extremely small.** For one particular battery distribution the entire accepted interference experiment is computable from a Euclidean lag-one correlation matrix. This equality follows from energy balance and the prepared thermal state. It supplies no propagation time.

This independent test uses the four-dimensional center theory with both mobile flavors, including their determinants. It replaces the small ring and impulsive drive of [LAW-0186](../../LAW-0186/records/README.md). [Initial design](protocol.md) · [thermal extension](extension.md) · [readout scores](report.log) · [thermal scores](scan.log).

## States and instruments

Use the same fine Wilson β=2 and center action with m=.1, h=.25, two charge-one species. N is the number of **coarse** Euclidean time steps. Work in the full gauge-projected positive transfer representation. Set $H=-\log(T/λ_{max})$ on positive support and $ρ=e^{-NH}/Z$. Energies and work use the supplied coarse step. Let A and B be two spatial routes from x to y, differing in the order of two perpendicular coarse edges, each built of two fine links. On either route apply the contraction

$$
K_γ=(e/q)^q[φ_1(x)^*U_γ φ_2(y)]^q
\exp[-(|φ_1(x)|^2+|φ_2(y)|^2)/2].
$$

Here e is Euler's number. Maximizing each radial factor at squared radius q gives operator norm at most one. Endpoint phases cancel the gauge transform. In flux coordinates the links gain q units along γ and the flavors receive opposite charges at the endpoints. Both fields remain mobile under H. The q=2 operator acts twice in the same charge lattice. There is no added elementary charge-two species. These are neutral pair insertions in a thermal medium with no annihilation contraction between species. They need not create a single pair eigenstate.

For $0<t<N$ use the matrix
$$
C_{γδ}(t)=\mathrm{Tr}(T^{N-t} K_γ^{\dagger} T^t K_δ)/\mathrm{Tr}(T^N).
$$
Write $P_t=(C_{AA}+C_{BB})/2$ and $X_t=\Re C_{AB}$. At zero use the direct equal-slice product, which can include additional null-space norm. For nonzero t any null states drop out. The full configuration kernel is real and symmetric, so a real energy eigenbasis exists. K is multiplication by a complex function, hence its **transpose** in that basis equals itself, including after compression to energy support. The physical Gauss projection respects conjugation. For each upward transition i→f with gap d, the reverse has the same amplitude and weight ratio $e^{-Nd}$. Diagonal terms count once. Thus $P_t$ and $P_t±X_t$ are positive mixtures of exponentials, symmetric under t→N−t away from contacts. Inversion symmetry removes the imaginary cross mean.

## An energy-conserving implementation

Add one shared battery with continuous energy y≥0, a degenerate path register and a success flag. The normalized packet has squared energy amplitude $-s'(y)$, where
$$
s(y)=e^{-y}+e^{-(N-1)y}-e^{-Ny}.
$$
This survival function decreases from one to zero since $e^{-y}+(N-1)e^{-(N-1)y}≥Ne^{-Ny}$. Mean input energy is $1+1/(N-1)-1/N$. The battery is deliberately matched to N.

At each total energy u the basis consists of field levels $E_i≤u$ with battery energy $u-E_i$. Compress K to that subspace, calling the result M. Apply the isometry with success block M and reject block $L=(I-M^{\dagger}M)^{1/2}$. It extends to a unitary in each shell, hence commutes with total energy. This uses a global spectrally controlled device. It does not provide a local clock, a switch or a derivation of the apparatus Hamiltonian. Compressing to the shell can dress the bare string. Only its total gauge and flavor selection rules are assured.

For a successful transition with d>0, the battery must have y≥d. Downward transitions always fit the unbounded battery. In a thermal mixture the two terms of a transition pair are therefore weighted by
$$
s(d)+e^{-Nd}= e^{-d}+e^{-(N-1)d}.
$$
These are precisely the lag-one coefficients. The same argument holds for the off-diagonal product because both paths reach the same final battery level for given i,f. Coherences between different initial battery energies disappear upon tracing the final battery. Hence **success is $P_1$ and real cross amplitude is $X_1$**. Finite-energy filtering can increase normalized visibility even while accepted modulation collapses. A simple exponential survival $e^{-d}$ loses the equality. [Toy spectra](toy.log) test the construction independently with complex symmetric contractions, finite capacities, a rival survival and both flag energies.

A battery with a physical upper limit B uses $u-B≤E_i≤u$ and the initial packet conditioned on y≤B. Conditioning changes a cross expectation by at most $2s(B)$. A downward step d can now overflow. Before conditioning, its lost pair weight relative to the low level is bounded by $e^{-Nd}s(\max(B-d,0))≤2e^{-B}$. Cauchy–Schwarz and the contraction norms bound the summed loss by the same amount. Equivalently compare bounded acceptance before and after conditioning on the already clipped device. Each of P and X differs from the unbounded answer by at most $6e^{-B}$, below $7.6\times10^{-14}$ at B=32. This still assumes continuous resolution.

### Work includes the reject flag

At fixed u the incoming thermal diagonal times the battery density is proportional to
$$
e^{(N-1)y}+(N-1)e^y-N,\qquad y=u-E_i.
$$
It decreases with field energy even for the clipped interval. Squared matrix elements are symmetric for M by transpose symmetry and for L by Hermiticity. Pairing upward and downward terms proves nonnegative mean field work in **each** flag. Their sum is bounded by the initial mean battery energy, 1.00758 for N=12. This accounts for the energy change of the gauge and matter system. Unused battery energy, control and reset still need separate bookkeeping.

For the unbounded packet, let W be successful work per launch, averaged over the two arms. With r=$e^{-d}$ its coefficient per upward pair, apart from the low-level weight and squared matrix element, is $d(r+r^{N-1}-2r^N)$. Thus $P_1-P_2≤W≤P_0[1+1/(N-1)]/e$. A stronger per-success estimate follows from log convexity:
$$
\log(P_1/P_2)≤ W/P_1 ≤ \log(P_0/P_1)+2/[e(N-2)].
$$
Indeed $-P'_1/P_1$ lies between the two log secants. The extra coefficient $2d r^{N-1}(1-r)$ divided by $r+r^{N-1}$ is at most $2d e^{-(N-2)d}$. For L=3, N=12, flat start this brackets q=1 at 3.71 to 6.04 and q=2 at 7.44 to 12.62, using the finite-sample central estimates. A successful event can preferentially use the rare high-energy tail.

## A tag carried by the mobile species

Let S exchange the two identical fields. It commutes with H and every energy cutoff. Replace the second insertion by $S K_B S$. Now the arms change the conserved relative charge $(Q_1-Q_2)/2$ by opposite amounts. The cross trace vanishes under relative phase rotations, even with the battery. This internal tag needs no spectator charge. The sign of the charge change distinguishes the arms given the initial sector. Absolute final charge alone need not distinguish them in a thermal mixture.

To erase, first measure S with eigenvalue σ=±1 **before** the controlled insertion. This leaves the nonselective thermal state unchanged. With σ ignored, the interference still vanishes. After success apply σS on arm B. On each initial swap eigenvector ψ,
$$
σS(S M_B S)ψ=M_B ψ.
$$
Summing over σ recovers the original untagged cross term exactly. A bare swap after insertion leaves an initial-state swap behind. The correction needs a coherent global flavor operation and the premeasurement result. It would be unavailable under a superselection rule forbidding these flavor controls. The σ record has marginal entropy at most ln 2. No claim of a localized receiver follows.

For comparison add the [previous](../../LAW-0185/records/README.md) external path bit in the first arm and measure it in the complementary basis j=±1 on every launch. Use a balanced recombiner e=±1. The packet $e^{-t/4}/\sqrt2$ on t≥0 has unit norm. Use independent programmed waits 4 and 4+δ after the simultaneous insertion, with survivals a and b equal to the exponential of minus the wait divided by 16. The receiver gives
$$
S_d=P_1(a+b)/2,\quad D=|X_1|\sqrt{ab}\,e^{-δ/4},\quad
p(e,j)=(S_d+ejD\cos θ)/4.
$$
Here θ is a scanned phase. This assumes the Born rule. Normalization and unitary dynamics alone do not derive its uniqueness. Forgetting j gives no modulation. Sorting by ej yields D per launch and $D/S_d$ conditional on detection. Rejects $1-P_1$ and propagation losses $P_1-S_d$ remain in the data. The waits change the receiver packets only. There is no claim of measured unequal-time real field propagation.

At θ=0 the external label and status/port record has entropy in nats
$$
\ln2+H_{Shannon}(1-P_1,P_1-S_d,(S_d+D)/2,(S_d-D)/2).
$$
This counts every trial. Add at most ln 2 for σ, allowing correlations. For degenerate classical records reset without side information the ideal heat lower bound is bath temperature times the joint entropy in units $k_B=1$. A coherent uncopy has different resources. At N=12, L=3 flat, q=1 and waits 4,12 the external record costs .70344 nats per launch, with only .000728 detected. The apparatus writes the bit even on a reject by design.

## Sampling the physical thermal state

[Sea sampler](sea.py) and [repeat](repeat.py) adapt the [earlier sampler](../prior/cell.py). The same center action can be evaluated after Gaussian integration. Write $H_s$ for the one-flavor scalar quadratic form, distinct from the transfer Hamiltonian H, and $G=H_s^{-1}$. Sample fine pure Wilson by parity heat baths. Weight each configuration by $(\det H_s)^{-2}$ for the two degenerate flavors. This changes the one-flavor measure of LAW-0186. No exclusion or postselection by global flux. These are independent runs of the same model, without the explicit flux proposals of the main study. The frozen control sets links to one and initially keeps the unrestricted free Gaussian state. It is a separately specified reference.

For a single endpoint and lag t, let $c=G_{t0}$ and $d_i=G_{ii}$. Multiplying by the two endpoint Gaussians at the two times changes the normalization by $1/D$ and the covariance c to $c/D$, where
$$
D=(1+d_t/2)(1+d_0/2)-|c|^2/4.
$$
Thus the endpoint moment including its share of the prefactor is $q!(e/q)^q c^q/D^{q+1}$. This follows by inverting the two-by-two tilted covariance and contracting all q copies. At t=0 use the continuous coincident limit. Multiply by the conjugate at the other endpoint and by $[U_γ(t)^*U_δ(0)]^q$. [Code](readout.py) checks site rephasing through the sampler. Average all origins, three positive spatial planes and both orientations. The probe is local in its endpoints and sums momenta. These are not dispersion estimates.

Use L=2,3 and N=4,8,12, starts 0 flat and 1 random. Reuse the seed rule [186,L,N,start]. Discard 60 sweeps then measure 32 times separated by three sweeps. Errors delete blocks of four and recompute determinant ratios. They do not bound equilibration bias. [Raw data](sea.dat) give L,N,start,index, log determinant, plaquette and successive pairs P,X for t=0,1,2 and q=1,2 inside t. Start −1 is frozen. Scores for L=3,N=12 follow. Visibility is the magnitude of the cross mean divided by its matching P. The pre-battery column uses equal-slice products. The packet columns use waits 4,12.

|Start|q|Pre-battery visibility|Success|Erased intrinsic|Conditional|Incident|
|---|---:|---:|---:|---:|---:|---:|
|Flat|1|.6751|.001163|.9815|.1288|.00009371|
|Random|1|.6297|.000808|.9408|.1234|.00006237|
|Frozen|1|1|.03079|1|.1312|.002527|
|Flat|2|.2087|6.350×10⁻⁷|.9239|.1212|4.816×10⁻⁸|
|Random|2|.1675|2.704×10⁻⁷|.7748|.1017|1.720×10⁻⁸|
|Frozen|2|1|.001572|1|.1312|.0001290|

The two plaquette estimates .86537±.00037 and .85885±.00045 disagree despite determinant effective sample sizes near 30 of 32. Lag-one q=1 contrasts have block errors .00330 and .00317. Out of 36 charge/start/geometry rows, all pass the central P,X positivity check at lags zero and one, eight fail at lag two, and seven fail log convexity in at least one channel. For instance, flat L=3,N=12 has q=1 $X_2/P_2=1.00183±.00268$. These raw estimates are retained without clipping. The analytic inequalities are exact for the thermal ensemble. The samples do not give a resolved common value.

### Modular and thermal gaps

The reduced balanced path matrix before packet loss and after internal erasure has eigenvalues $(1±V)/2$. The modular gap is $2\operatorname{atanh} V$. For L=3,N=12 flat, q=1,2 give 1.640,.424 before battery selection and 4.674,3.230 after it. Random starts give 1.482,.338 and 3.490,2.064. The internal tag before erasure gives zero on the unconditioned path matrix. The frozen untagged matrix is pure. For reference the [two-site ring](../../LAW-0186/records/README.md) had .849,.196 at N=8 for its simultaneous impulse. Different interventions and states prevent identification with one clock.

On full positive support the modular generator is NH up to a scalar. Neither log secants nor arm gaps isolate the lowest transfer energy. The thermal state is invariant under this flow. A one-time passive readout has no start index. The battery is matched to an input period and the packet waits are imposed. These give an operating protocol with no derived duration. Distances below use assigned grid edges, not an independent rod. A fundamental metric sharing the measured record laws remains possible in both sectors.

## Thermal challenge and the dissociation question

[Extension](thermal.py) repeats the L=3 seeds and checks all original gauge data. The [scores](scan.log) retain the initial adverse test. Put opposite temporal boundary twists ±θ/2 on the two species. One-flavor $f(α)=\log\det H_s(α)$ uses the time-seam block J of the scalar matrix with $H_s(α)=H_s+(e^{iα}-1)J+(e^{-iα}-1)J^{\dagger}$. The relative-charge variance should equal the reweighted mean of
$$
f''(0)/2=\mathrm{Tr}(G H_s''-G H_s' G H_s')/2.
$$
The first derivative cancels between the two species. Check the second derivative by finite differences on the first sample of each run. Direct sampling produces impossible negative variances on random starts at N=4 and 12. The first is −.000865±.000149. Small block errors cannot repair slow exploration of temporal holonomy.

For a second estimator integrate the common temporal twist α on each configuration. It shifts all temporal links on a single time seam, preserving Haar and the pure action exactly. Set
$$
D(α)=\det H_s(0)/\det H_s(α)=\sum_k d_k e^{ikα}.
$$
The integral of $D(α+θ/2)D(α-θ/2)$ is $\sum_k |d_k|^2 e^{ikθ}$ since D is real. The canonical net gauge charge is zero and k measures $(Q_1-Q_2)/2$. Reweight each norm square by the original two-flavor weight **before** ensemble normalization. The determinant lemma reduces each calculation to the boundary block. Use 32,64,128 equally spaced angles. Reported fractions agree to printed precision above the reporting threshold. This is a numerical Fourier approximation with possible aliasing. The analytic projection is exact. For this control only we also project the frozen scalar by a common twist, changing its unrestricted thermal ensemble.

|N|Probability k≠0 flat|Random|Projected frozen|Free energy difference flat|
|---:|---:|---:|---:|---:|
|4|.0002403|.00000616|.33795|2.083|
|8|1.941×10⁻⁸|4.993×10⁻¹³|.07873|2.220|
|12|2.839×10⁻¹²|below 10⁻¹⁴ reporting threshold|.01645|2.216|

The last column is $\log[(1-p)/p]/N$ for the combined nonzero sector versus zero. At N=8 random it is 3.541. The disagreement rules out a precision thermal gap. The growth of sector populations on heating also occurs in the unbound control. A state with net relative charge can contain a bound pair or scattering states. The neutral sector can contain compensating excitations as well.

For a spatial check use all shortest signed sequences of whole coarse edges for q=1, averaging paths at fixed squared separation j. At L=3 there are 1,6,12,8 endpoints for j=0,1,2,3. Form a distribution proportional to that multiplicity times $P_1(j)/P_0(j)$. Mean j at N=4,8,12 is 1.859,1.860,1.861 flat versus 1.755,1.839,1.814 random. The unrestricted frozen control gives exactly 2 at every period. No consistent thermal broadening is resolved. This ratio measures response to the source shape. It does not reconstruct a bound-state wavefunction. A dissociation claim would require a separated level below an independently measured two-body threshold and a controlled thermal change of that level or its width. Neither follows here.

## Verification

Run `bash replay.sh` with Lean 4.19, NumPy, SciPy and z3-solver. It verifies design hashes, all raw reruns within numerical tolerances, derived logs and [toy shell checks](toy.py). [Lean](Battery.lean) checks shell energy balance, the matching identity, flavor selection, passive ordering, sign-conditioned erasure, Fourier positivity and trial bookkeeping. [Z3](gates.py) checks polynomial constraints and exhibits a mismatched supply and nonunique normalized probability map. Those finite algebraic tests leave the functional-integral, spectral, thermodynamic and sampling arguments outside the proof kernel.
