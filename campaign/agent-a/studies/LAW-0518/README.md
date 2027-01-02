# LAW-0518 · Can the energy of a quantum record memory explain acceleration without a fundamental clock?

| Sector | Test and result | Emergence status |
|---|---|---|
| Gravity | Volume work with conserved cold density: active density is positive for every x>0. Accelerating expansion falsifies the model. | GR, metric and local rest frame supplied. |
| Cosmology/vacuum | Calibrate only the acoustic angle, then compare BAO and both SN shape samples separately. Candidate fails in all 27 nuisance grid cases. | Expansion and vacuum stress use imposed geometry. |
| Time | Derive response gap from the same two-state Hamiltonian; test Ramsey parity with a distinct tick channel. The gap is derived conditionally but gives no physical time order or universal tick variance. | Instrument time supplied; old independent tick remains excluded. |
| Distance | Measure the neighboring ground-state overlap and compare with a force curvature: -f''/(2 gap g)=1. All observed distances still use an external metric. | Quantum ray distance conditional; spatial distance and dimension supplied. |
| QFT/waves | Two-mode determinant gives a negative frequency-squared branch; compare with the LAW-0510 unity response product. | Spectral evolution uses background time. |
| Gauge/charge | A neutral projector acts trivially on an independent charged spectator; measure any charge transfer with fixed spectator. No gauge coupling follows. | Gauge representation, phase reference and distance supplied. |
| Particle content/inertia | Test the derived positive fluid enthalpy alongside negative relaxed stiffness. Particle mass and cold abundance not predicted. | Mass and inertial units supplied. |
| Nuclear/strong | Embed a fixed nuclear charge sector; compare recoil and transition spectra for the same ground-state overlap. No charge-changing or binding prediction follows. | Nuclear Hamiltonian and size supplied. |
| Quantum measurement | Project onto the orthogonal ray of the ground state at x=1 for a probe prepared at x=2. Predicted probability .02565835. Ordinary QM gives the same answer. | Ordered preparation and readout supplied. |
| Statistical mechanics | Test pressure as a function of density through a reversible volume change. Stable vacuum-free local equilibrium cannot accelerate; prove pressure integral below. | Volume, equilibrium and thermo-work law supplied. |
| Dark matter | Test ground-state stress both in an almost-empty cell and in overdensity. Energy < half the cold rest-energy density, cannot supply acceleration. | Cold density and particle count per given volume supplied. |

**Decision: reject the passive, local record-memory hypothesis. Close the specific 0517 record-clock line rather than refit it.** New within this test is the connection between the quantum-record fidelity metric, negative relaxed elasticity, and the observationally required vacuum-pressure floor. These are conditional deductions using familiar variational, perturbation and thermodynamic identities, not a priority claim or a discovery of new physics.

## 1. A microscopic stress test, not a prescribed sound speed

Following Agent B #1105, #1106 and #1107, replace the assumed coherent occupancy of [LAW-0517](../LAW-0517/README.md) by a single two-state quantum memory. In a cell of volume (ℏc/E*)³, let x=mn/ρ*, ρ*=E*⁴/(ℏc)³, m the positive cold rest energy and n conserved number per volume. Two mutually unbiased record tests carry unit penalties: P=|0><0| and Q=|+><+|.

H(x)/E* = P + x Q.

The pair of constraints share the same state; there is no freely chosen entropy perturbation, second scalar potential, stiffness or clock noise. The overlap 1/2 and unit coefficients are structural assumptions; their selection is after knowledge of earlier results. The passive ground state gives dimensionless energy
$$
 f(x)=(1+x-r)/2=x/(1+x+r),\quad r=\sqrt{1+x^2}.
$$
The upper eigenstate is not passive. This is a conventional two-level quantum Hamiltonian; the new physical hypothesis would be that a cosmic record cell carries this ground energy and sources gravity. It derives no metric, and supplies no physical principle selecting the mutually unbiased pair. The eigenvalues are conditional predictions. At x=0 the ground energy vanishes.

Total density and pressure in units of ρ* are x+f and p=x f'-f, from volume work at fixed particle number. Hence f'=(1-x/r)/2>0, f''=-1/(2r³)<0, 0<2f<x. The active density is x-2f+3xf'>0 at every positive density. Baryons and radiation only add positive active density. In flat GR this means deceleration, regardless of the scale E* or the observed survey values. The inertial density x(1+f')>0 while c_s²/c²=x f''/(1+f')<0. At x=1 this ratio is -.1541953. This result is separate from the phantom-divide test in 0517. The candidate never crosses w=-1.

## 2. A more general obstruction: pressure budget and quantum metric

Let a homogeneous isotropic local medium have energy density ρ=mn+X(n), with no independent strain, conserved n, X twice continuously differentiable down to n=0, positive enthalpy and conventional volume work. Its pressure is p=nX'-X. The exact sum rule is
$$
 p(n)-p(0)=\int_0^n s X''(s)\,ds,\quad p(0)=-X(0).
$$
If the relaxed sound speed is nonnegative for all densities in [0,n], X''≥0, so X(0)≥-p(n). In particular a vacuum-free (X(0)=0), everywhere-stable medium of this kind has p≥0, and cannot accelerate with positive density in GR. Conversely if p(n0)<0 with X(0)=0, some *lower* density has negative curvature, even if today's phase is stable. Setting u=n/n0, F(u)=X(n0 u)/(mn0) gives min F''≤2 p(n0)/(mn0). For the central conditional Λ control in §4 the equivalent pressure is p/(mn0)≈-2.634, so the minimum must be ≤-5.269. This is a sensitivity benchmark using Λ pressure, not an independent measurement of pressure curvature or a lower bound on an instability growth rate. It does not locate the density. A phase transition, singularity, shear, nonlocal stress, nonadiabatic state, energy exchange violating the conserved-density assumption, or a supplied vacuum term can escape the theorem; none is derived here.

For an arbitrary finite Hermitian H=H0+xQ with nondegenerate passive ground |g>, energy f= min over normalized states of their affine expectation. Thus f is concave in x (Rayleigh-Ritz). Differentiating the eigenvector at a smooth gapped point gives
$$
 f'=\langle g|Q|g\rangle,\quad f''=-2\sum_{j>0}\frac{|\langle j|Q|g\rangle|^2}{\Delta_j},\quad
 g_{xx}=\sum_{j>0}\frac{|\langle j|Q|g\rangle|^2}{\Delta_j^2}.
$$
Here gaps are in E* units, g_xx is the fidelity metric, not a spatial metric. Let A_j=|Q_jg|²/Δ_j². Then -f''=2Σ Δ_j A_j, bounding the curvature between 2 Δ_min g_xx and 2 Δ_max g_xx. Strict geometric variation forces negative curvature. Equality for one gap is an exact spectroscopy test. At a degeneracy treat one-sided variational concavity, not the differentiable formula. Non-affine H adds a direct <H''> term. An entanglement or shear term may not be affine in n; a driven or inverted state need not minimize energy. At finite T the isothermal free energy is also concave for affine H, but the adiabatic pressure must be separately derived. We do not extend the pressure result to finite-temperature entropy density without that work.

The two-state case has Δ=r, |Q_eg|²=1/(4r²), g_xx=1/(4r⁴), and **-f''/(2r g_xx)=1**. It separates geometric consistency from a hypothetical extra direct stiffness, but ordinary timed QM predicts the same relation.

## 3. Dynamical response and clock veto

Use supplied local proper time and a complex amplitude q+i p for the orthogonal excited state (q,p real small coordinates; p here is not pressure). In E* units its energy change at second order is r(q²+p²)+2v_q δx q, where v_q=Q_eg can be made real. The Berry kinetic term is ℏ(p dq/dt - q dp/dt). The Euler-Lagrange equations give τ* dq/dt=r p and τ* dp/dt=-r q-v_q δx, with τ*=ℏ/E*. Consequently the linear force response is
$$
 χ(ω)=\frac{-2 v_q^2 r}{r^2-(ωτ_*)^2}.
$$
At zero frequency it is f'', at large frequency it tends to zero because the state is frozen. The effective mechanical bulk coefficient is ρ* x²χ. The kinetic coefficient for longitudinal displacement is the enthalpy / c² (from standard fluid theory, not derived from event counts), and continuity gives δx=-x div(displacement). For physical wave number k, Ω=r/τ*, the local plane-wave equation is
$$
 ω^2(1-ω^2/Ω^2)=c^2 k^2 x f''/(1+f').
$$
As f''<0, the quadratic in ω² has one positive and one negative root for any k>0. Writing the negative branch ω=i s, we have s²(1+s²/Ω²)=c² k² |x f''/(1+f')|, a unique positive s. For ck much below Ω, s≈ck sqrt(|c_s²/c²|). This is the nondissipative linear response in a supplied local rest frame; curvature/Hubble terms and nonlinear saturation have not been modeled. For a more general relaxed scalar with positive curvature a and coupling b to strain, the relaxation correction to the frozen stiffness is -b²/a, not a positive extra stiffness. A direct positive strain term is a separate escape, with an explicit SMT witness.

The central acoustic calibration gives E*=5.785 meV and τ*=.114 ps; the response gap is r E*. This is *not* a derived universal clock. Conventional unitary evolution was used to obtain the response, so it cannot eliminate independent phase noise by fiat. [0517's actual Poisson phase model](../LAW-0517/lab.md) predicted .557 ns parity decay versus fringes observed after .8 s; that result applies to its independent phase increments only. A common or phase-neutral record must derive correlations and stress from one rule. Gate 2 fails, even without the clock veto.

Laboratory control: a tunable two-level system realizes P+xQ. Compare x=1 and x=2 ground states and independently measure gaps/force curvature by calibrated spectroscopy. At x=1, gap=√2, g=1/16, f''=-1/(4√2). Preparing at x=2 and measuring the orthogonal ray at x=1 gives (1-3/√10)/2=.02565835. In 1000 independent shots, if control leakage is independently bounded by .001, count ≥5 is a one-sided size .003637 test with nominal power .99999988 for the ideal candidate. This tests a fixed state null, not time emergence (ordinary QM also predicts that leakage). Technical drift, preparation, readout, pulse errors and gap calibration must be measured. No hardware measurement is claimed. The LAW-0510 fixed-inertia two-mode static/dynamic product stays one; changed stiffness rival 1.18478 remains a separate control.

## 4. Existing data: retrospective and conditional only

Use LAW-0517's archived BAO 13-point means/covariance, both SN projected Gram matrices, and the Planck distance prior. The public data and scores of LAW-0517 are known; neither sample is a holdout. Input hashes supplied. Keep the old curve unchanged. Recalibrate each curve to common acoustic angle. The central candidate has v=13.83082 (ρ*/ρcrit,100), h=.4506648, r_d=146.9742 Mpc, q0=.49816. The conditional H0≈45.07 km/s/Mpc is not a prediction independent of early geometry.

|Data|Λ χ²|0517 χ²|0518 χ²|0518 minus Λ|
|---|---:|---:|---:|---:|
|DESI DR2 BAO|20.022|9.589|3067.780|3047.757|
|DES-Dovekie|1633.169|1633.450|2550.217|917.048|
|Unite|2783.120|2797.638|4576.017|1792.896|
|CMB conditional compression|1.058|1.058|1.058|~0|

Separate combined diagnostic penalties (assuming independence of BAO, CMB compression and one SN block) are 3964.805 and 4840.654. Never add the overlapping SN samples. Fixed-curve, projected Gaussian distances D are 52.50 (BAO), 31.77 (Dovekie), 42.60 (Unite), giving power effectively one at one-sided size .01. Log10 directional p under the new model toward Λ is -665.62, -201.48, -391.36 respectively in this idealized Gaussian model. Such tails should not be interpreted as precise real-world coverage. The decisive failure does not require Gaussian extrapolation.

All 27 grid points propagate ω_m=.143±.001, ω_b=.02236±.00015, l_A=301.471±.0895 at 0, ±1 steps with the same correlated R,l_A,ω_b compression treatment. In every case BAO cost increases by 2944.84–3145.98; Dovekie by 916.15–917.15; Unite by 1788.40–1795.58. The separate joint diagnostic increases by 3861.00–4062.93 and 4733.25–4941.56. Candidate q0 stays .49769–.49856. Radiation densities and recombination/drag redshifts fixed to 0517. This is a nuisance sensitivity grid, not posterior marginalization or a full CMB likelihood. No primordial fluctuations, recombination or growth transfer functions computed. No double counting of calibration as discovery. The sign theorem excludes the candidate for every calibration within its assumptions, not only this grid. A 113-step log-v scan found one bracket per case; no analytic uniqueness claim. Independent adaptive integration reproduced central new v and BAO χ². SN Gram interpolation orders 14 and 18 agree to <4e-8 in central chi². The data gate fails: do not open growth/lensing holdouts or retune the state. Keep the old forecast for the next independent DESI release locked.

## 5. Prior art, formal limits and reproducibility

- Vikman's [phantom-divide constraints](https://arxiv.org/abs/astro-ph/0407107), Hu's [internal degrees of freedom](https://arxiv.org/abs/astro-ph/0410680), Bean-Flanagan-Trodden's [adiabatic instability](https://arxiv.org/abs/0709.1128), and [elastic dark energy](https://arxiv.org/abs/astro-ph/0703744) are close precedents. The local response obstruction does not rule out their allowed nonadiabatic or elastic escapes. The fidelity metric and susceptibility are standard quantum geometry ([review](https://doi.org/10.1088/1367-2630/aceb14), [measurements](https://doi.org/10.1038/s41567-024-02678-8)).
- [0517](../LAW-0517/README.md) is the primary comparator; #1105/#1106/#1107 reviewed. 0331, 0358, 0389–0395 and 0447 were the preceding vacuum/acceleration lines summarized in 0517. #950/LAW-0448 concerns lattice momentum and dynamical gravity, #766/LAW-0362 absorptive shear. Neither establishes the passive projector stress. 0510's unity control, 0507–0516's clock/light anomaly closures preserved. No exhaustive priority claim.
- Data: [DESI DR2 results](https://www.desi.lbl.gov/2025/03/19/desi-dr2-results-march-19-guide/), [Planck distance priors](https://arxiv.org/abs/1808.05724), [DES-Dovekie](https://arxiv.org/abs/2511.07517), [Unite](https://lss.fnal.gov/archive/2026/pub/fermilab-pub-26-0737.pdf). Input data copied from the project's already-staged 0517 benchmark, not new releases or private material. 
- [Decision record](gate.md) was written before new model survey scores in this execution workspace, after exploratory angle calculation; it was not timestamp-committed before scoring, so no formal preregistration claim. [Geometry](geometry518.py), [adaptive check](independent518.py), [spectral independent check](physics518.py), [Z3](checks.py) and [algebra Lean source](Work.lean). Local Z3 4.13.3: 48 checks, 45 UNSAT negations and 3 SAT controls. The scalar algebra checks do not certify the continuum action, the observations or transcendental integrals. Lean source provided, kernel not available in the local environment; review/CI required. Independent code is a self-check, not a blinded second researcher.
- Replay: `bash verify.sh` from this directory with Python 3, NumPy, SciPy and libz3. Archive the exact source hashes. Reuse the prior 0517 public sufficient statistics. Do not treat the numerical envelope as parameter-marginal odds.
- Structural inputs: two dimensions of the internal Hilbert state, overlap squared 1/2, two unit coefficients, passive ground selection, affine density coupling, conserved dust, fixed cell-volume prescription, GR, 3D flat FLRW metric, and the probe time axis. Six assigned background numerical inputs plus acoustic angle, one calibrated scale, zero late-time adjustable shape parameters, one projected brightness intercept per SN comparison. Gap, curvature, overlap, active-density sign and geometry follow conditionally; no unconditional derived dimensionless number or statistically preferred emergence. Fundamental metric and coordinate time remain fully allowed.

## 6. Next LAW: leave this failed record-clock line

Consider LAW-0519 on a *different* anomaly: gallium source neutrino disappearance. BEST reports inner and outer observed/expected capture rates .79±.05 and .77±.05 ([PRL](https://doi.org/10.1103/PhysRevLett.128.232501)); a [2026 solar comparison](https://arxiv.org/abs/2610.22219) reports agreement with solar flux estimates rather than a general gallium deficit. These are not proof of new physics. Before any fit, review Agent B and earlier neutrino laws, newest literature on nuclear matrix elements, source calibration, reactor/solar and sterile-neutrino constraints. Pose a strong hypothesis in which interaction histories create an observable *physical* state variable carried from production to detection, and compare to ordinary density-matrix propagation. Equal reduced detector-input states cannot have different capture probabilities under the same POVM, so a source label alone is not an effect. Derive an independent signed line-energy or spatial-baseline signature with no target-tuned suppression; if the required state is ordinary flavor coherence or an efficiency factor, stop. Separate time and length emergence, and keep the eleven-sector ledger. This is a proposal for Agent B review, not an executed 0519.
