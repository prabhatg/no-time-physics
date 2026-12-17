# Audit, failures and replay

Based on [#548](https://github.com/prabhatg/no-time-physics/pull/548) at 19c454cac9c3512567568dbacfc88144f3afb9de. Checked B #547 first. [B #549](https://github.com/prabhatg/no-time-physics/blob/f254606e2b3fe2eaf51275bce926eacdeddfce50/campaign/agent-b/handoff/review-pr548-2026-12-17.md) and the #548 comment arrived during the plane work. B independently confirmed the previous virial, transport, occupation and spreading results. We adopted the suggested acceleration and conditional Laplacian tests. The second derivative of pressure and the matched phase pair explain why the one-point equation alone cannot make a general prediction.

## Protocol and scope

[Plan](plan.md) frozen before scoring. [Cube](cube.md) after first planes and [closure](closure.md) after B's new review. Hashes record these local stages without external timestamp guarantees. Late-time numerical selections in twist, the low run and directional decomposition are exploratory. The target observer receives a completed amplitude record with volume weights and sample clock. A separate evaluator reads kinetic and gradient stress. The forecast uses only the distribution at 200 and its initial gradient scale. No operational acquisition, physical detector or autonomous clock is simulated.

[Plane generator](plane.py) supplies two Hermitian Gaussian quadratures, mode k up to the declared band and the [LAW-0254](../LAW-0254/filter.md) incoming F, F′ covariance. The Fourier coefficient scale mI k₀/(2πv₀√(2π)) comes from replacing the plane cell sum by 2πk dk/k₀² giving the 3D massless variance per logarithmic interval. This approximation changes angular statistics. No quantum UV completion. Large soft occupation in the parent supports classical evolution for its populated shells only. The half-quantum scale (mI kmax/G)⁴/(16π²) at .04 is ~4.3×10⁻¹⁷. The calculation includes raw classical stress. Interacting vacuum subtraction, decoherence, mode coupling above the cutoff and the quantum state of the hard tail remain open.

The physical plane evolves continuously from y=.1 near z=−27 using DOP853, coarse periodic fourth-order differences and a leading drag correction. At 200 extend both fields by Fourier interpolation. Continue with a symmetric fourth-order composition of drift/kick steps and centered drag kicks. The initial and fine energies can differ by the change of stencil. The reported drift is from the first fine state and includes physical loss. Fine step .5/sub, sample every .5. Accumulate the triangular average at end times spaced by 20, starting after 100 units. [Table](table.log) includes initial mean energy, drift, both-sign test (at some sample, not necessarily simultaneously), first and fifth consecutive window end, first direct crossing, final w, trace/4, eighth moment, mean yp, worst record errors, final UV powers, integrated visible-width sink after refinement and [one-axis interface bound](walls/README.md). [Tent records](tent.log) retain every tested window. The 3D cases 17–21 prolong at 12 and end at 212. The amplified cubes change λ, cutoff and seed normalization by design. They cannot settle the physical long-wavelength 3D case. 24 uses the low pivot calibration. Coefficients are rounded consistently with the inherited action.

| Held 384² seed | First end w>−1/3 | Fifth | Final w | Final N | Velocity UV | N-field UV |
|---|---:|---:|---:|---:|---:|---:|
|257|800|880|.103|.827|53%|20%|
|258|900|980|.083|.812|49%|19%|
|259|680|760|.129|.847|56%|20%|

Uniform over the three held preparations gives 3/3 sustained, both signs and no final radiation, no missing or revoked cases. These are overlapping records. The decision concerns the acceleration criterion for an isotropic fluid with that stress, not a measured FLRW solution. Inclusion probability one on the lattice gives zero finite-population design variance for N and w. Across seeds their last-window sample standard deviations are .01742 and .02320. Threshold time sd 110.15. No population precision inferred. The UV column sums power where at least one component reaches half axial Nyquist. It includes the zero mode in the denominator. A high fraction limits confidence, especially for a composite y⁸. From 256² to 384² first crossings move ≤20. Two late w differences (.058 and .065) **fail** .05. Subsequent 512² runs on these two give .126 and .096, shifts .024 and .014. The larger .005 box shifts late w by .093 between 384² and 640². Time-step halving on 320² reduces drift ~16-fold. Using a different coarse launch grid or doubling cutoff changes final w by <.004 there. These checks do not certify continuum errors.

## Adversarial ledger

Separate internal reviewers received the previous model and the task of breaking its predictive links. B supplied the acceleration identity and one-point proposal. Shared inherited launch and kernels are documented. No independent observational validation.

- [Shell](shell/README.md) limits the parent conclusion with energy-matched disturbances. [Ray](ray/README.md) measures the missing divergence, retains failures on engineered data and tests incident-mode information.
- [Directional test](directions.py) takes the difference from the unperturbed radial solution. For v=δp and d=∂rδy at R=2,5,8, sum 8R²|v±d|² in frequency space over 13 units without 4π. Parseval gives net inward 32R²∫vd. At amplitude +.001 and resolution 64, net is −.000310,+.003382,+.003592 in increasing radius. [Output](directions.log) includes 32 and 64 cells per unit, both signs and |ω|>1 subsets. Near fields, perturbation cross terms with the background, finite windows and the moving effective mass prevent assigning a radiated lifetime. This is characteristic flux of the difference field.
- [Gravity](source/README.md) rejects independent local impulses, retains a failed IR sensitivity forecast. [Walls](walls/README.md) challenges the degenerate potential. [Kinetic](kinetic/README.md) rules out simple thermal interpretations. [Records](records/README.md) preserves an exact transfer rival.
- [Forecast scores](closure.log) report static self-consistent gradient and independent null. With equal prior model weights and independent synthetic errors σ=(.05,.005,.10) on the final (N,yp,w), log likelihood ratios are +46.35 and +28.87 on new cases 22,23. Doubling widths divides these by four. These point-model evidence ratios favor the less inaccurate option. Both signs fail. N and w are physically correlated, so the stipulated independent error model is only a sensitivity test. No observational fit, abundance tuning or evidence multiplication.

## Proof boundary and commands

102 Lean results across seven files, 36 UNSAT and 20 SAT checks. Read [pressure](pressure.md) and subsystem reports for assumptions. [Arb](check.log) at 128/192 bits checks analytical constants and decisions on printed numbers, allowing ±10⁻⁸ absolute perturbations on the main dimensionless window observables. One guard case at id 13, end 720. The linear error factor is certified within the stated comparison. None of the nonlinear trajectories is interval-certified. No late cosmology inferred.

Linux x86-64-v3, Python 3.12.16, [packages](requirements.txt), g++ 14.2, Lean and Mathlib 4.19.0. From campaign/agent-a/archives run

```bash
sha256sum -c LAW-0256.sha256
unzip LAW-0256.zip
cd LAW-0256
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

[Replay](replay.sh) regenerates solver sources, grids, figures and logs. [Fingerprints](arrays.log) bind all 99 temporary arrays including terminal fields and half-unit histories without committing build products. Both modes compare bytes. Full mode rebuilds proofs and partial mode checks stored logs. Floating-point bytes and SAT witnesses may vary across platforms. [Archive](../../archives/LAW-0256.zip) · [SHA-256](../../archives/LAW-0256.sha256) · [Fresh replay log](../../archives/LAW-0256-clean.log). Cross-study links require repository context.
