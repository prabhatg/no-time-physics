# LAW-0193 · When matching speeds hide the wrong binding

**Decision.** The tested rules do not yet deliver one limiting speed for charge, a mobile neutral pair and light in a single finite-strength state. Matching the three dispersion slopes to one percent can hide a large error in how binding energy moves. Two extra measurements on different momentum diagonals can separate a class of rivals invisible to all axial data.

[Protocol](protocol.md) · [Ten sectors and emergence](joint.md) · [Challenge ledger](audit.md) · [Next comparison](next.md) · [Previous study](../LAW-0192/README.md) · [Archive](../../archives/LAW-0193.zip) · [Clean replay](../../archives/LAW-0193-clean.log)

![Spectral exclusions on the face-center disk and moving gap ratios on a recoiling waveguide](figure.svg)

## Face-center results

* **Certified finite inequalities, conditional spectral conclusion.** The [full disk](disk.md) admits an exponential majorant at all time separations, including the collective part of the physical bilinear. Of 44 tested mass and replica settings, 40 give a positive exclusion interval. In 26 it extends above 1.50 M, where M=2 asinh m is the **bare** line energy. Four failures and weaker rates remain in the [table](tight.csv). Assuming a stationary positive-transfer limit, even arbitrarily small positive spectral weight below the bound is excluded. The proof does not determine the dressed two-charge threshold.
* **Certified local calibration margins.** Both [electric work settings](meter.md) can be matched on 28 of the grid rows. Fourteen of these rows exclude the 1.50 M benchmark at both settings, including N=8 at m=1/40 and 1/80. This tests finite local response, leaving the long-distance force open.
* **Certified at the leading symmetric saddle.** The [diagonal test](rival/README.md) adds a local mixed derivative while preserving the entire rest correlator, all axial pair spectra and leading gauge and charged kernels. At P/M=2 on a planar diagonal, the base speed spread is at most .217%, the rival at most .420% using the free Wilson light reference. The rival's moving gap misses by 2.045–2.046%. For the stated nearest-cell quadratic family one planar and one body-diagonal pole fix the remaining two coefficients. A [single compact face](ward/README.md) independently allows a 24.55% change in neutral flux curvature at matched gauge and charged-line data.
* **Certified finite recoil model.** [One static calibration](recoil/README.md) now sets the electric step and the transverse transition. The three-speed test passes in 8/16 settings. All 16 moving gaps are 1.46 to 3.21 times the target. This auxiliary test uses a gapped waveguide, not a massless induced photon.

## Order and common current

* **Proved in Lean.** [Current.onShell](Shell.lean) and Current.compression establish the cleared finite algebra. Write a=K eᵥ and b=KD eᵥ for Hermitian K,D. Then K[Pᵥ,D]K=ab†−ba† vanishes for a nonzero a exactly when b=λᵥa with λᵥ real. These scalars form a diagonal Λ with K(D−Λ)eᵥ=0 on those vertices. A zero a makes the wedge vanish without constraining b. This qualification matters at isolates.
* **Certified.** Testing [one smeared operator and its inverse](order/README.md) yields interior loops, yet on all eight orders and four smearings the chosen current fails exact conservation even restricted to any 20-dimensional invariant subspace of K. The proof uses a rank test, without choosing approximate eigenvectors. The nonzero algebraic field extension is analytical. **Numerical.** The low-mode residual improves in 2D at ε=.03 and worsens in 4D. Exact failure does not preclude a convergent continuum limit.
* **Certified regulator control.** A two-mode continuum [phase test](response/README.md) can be tuned to give equal magnitudes and opposite signs at δ²=11/360. **Numerical.** The shared four-dimensional inverse passes 0/12 tests at each of the two smaller floors. A separate smooth [noise and circuit control](circuit/README.md) reverses the sign of the old four-channel ratio. The state and dynamics have both changed.
* **Certified threshold.** The [field-only minimum](spin/README.md) at 1024 is **66**, settling the 65–66 bracket. The common free and dressed threshold remains 68. The separate direct smeared spinor contracts in two cases and fails affine consistency in every case.

No map equating the disk, leading saddle, waveguide and finite order is assumed. A fundamental metric remains compatible with all tested records. There is no empirical discovery claim. The manuscript remains on hold.

## Reproduction

Verify [SHA-256](../../archives/LAW-0193.sha256), unzip in an empty directory and run **bash LAW-0193/replay.sh**. The [manifest](MANIFEST.sha256) covers the study. Linux x86-64, Bash, coreutils, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 Std and g++ 14.2 C++17. The exact results rely on the explicit analytical reductions in each module. The replay checks the discrete evidence and numerical controls. The next decisive measurement is the nonaxial moving gap referenced to the dressed threshold and the transverse pole in that same state.
