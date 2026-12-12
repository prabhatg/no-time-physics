# LAW-0074 · A local canonical spring update and two exact-match obstructions

## Meaning of one event

Use the free-end torsional chain H=(p-transpose M-inverse p+q-transpose Kq)/2, with positive diagonal rotor inertias M and a nearest-neighbor elastic Laplacian K. Compare readouts at reporting pitch h=1/2 in model units. A microscopic event moves influence by at most one link. A bounded number r of local substeps gives maximum reach r. Require the preparation, state evolution and readout of any proposed finite auxiliary lift to be local for a strictly local boundary comparison. A chain-wide solve or initial encoding is a different notion of one event.

Two exact targets are retained. The physical reference is the original Hamiltonian flow sampled at h, independently enclosed with rational Taylor sums and rigorous norm-tail bounds. The algorithmic reference is the full-block midpoint of LAW-0073. It uses the same H and h. Compare exact first-event far-end pulse transfer to both, and compare the physical dispersive eigenphase with the local candidate. The homogeneous bulk comparison represents the infinite or arbitrarily large chain, so the stencil-radius bound is independent of chain length.

## Constructive candidate

Apply drift-kick-drift with microscopic pitch delta=h/r. The first half drift is local, the elastic kick reads nearest neighbors, and the last half drift is local. Each factor is canonical, preserving canonical commutators in the supplied representation. The update conserves total angular momentum and the positive quadratic shadow energy

```text
H_delta = [q^T K q + p^T (M^(-1) - delta^2 M^(-1) K M^(-1) / 4) p] / 2.
```

The elastic term and the balanced static end-torque response are exactly those of the given chain. Shadow and physical energy are scored separately. Require the conservation bound and static compliance to hold exactly for every fixture and refinement. The homogeneous one-microstep trace is 2−delta² omega²; r microsteps give Chebyshev composition of its half-trace. The physical target half-trace is cos(h omega), and midpoint gives (1−h² omega²/4)/(1+h² omega²/4).

## Holdout and decision rule

Seed 741207 issues sixteen chains of 11 through 18 sites, then twenty homogeneous bulk modes, with opaque identifiers. Boundary fixtures start at zero positions with unit momentum at one end, mixed across sides. Freeze all boundary and mode forecasts and target hashes before scoring. Each fixture records both ends and the center at four reporting marks. Use r=1,2,4,8. Test the balanced static end force as a separate equilibrium. All invariants are exact rational quantities. An independent reference bounds the continuous-time samples and modal cosines, with no floating-point tails used to decide nonzero reach. It records exact midpoint far-end transfer separately. Also audit the candidate canonical and shadow-energy matrix identities exactly for each fixture and refinement.

Require all per-microstep shadow and angular checks, canonical and energy-metric audits, exact static compliance, exact support, and unchanged results under reversed definition-record order. Require the first far-end readout to be exactly zero for every candidate first block and both references to be nonzero. Require r=8 to reduce the maximum certified absolute boundary error and modal half-trace error by more than 32 times relative to r=1, with nonzero residuals certified. The boundary maximum uses the recorded q and p endpoints and center over four marks in the stipulated dimensionless model units. Record physical-energy changes as an expected limit. The requested exact simultaneous match succeeds only if the target spectrum and boundary response are equal and the conserved energy is the original H. Record an exact mismatch as a failed target, even if the registered obstruction test passes.

## Analytical scope

The same-state reflection-symmetric case reduces to an even Laurent stencil. Conservation of H and the canonical form makes it commute with the original Hamiltonian generator A. For a homogeneous nonzero mode, this gives S=aI+bA and a²+omega²b²=1. In the variable x=2cos(k), real even Laurent polynomials are ordinary polynomials, and the two terms have incompatible degree parity if b is nonzero.

Also test the broader finite-channel spectral obstruction by analytic continuation. A translation-invariant finite-range symbol has Laurent polynomial entries and a monic characteristic polynomial. Its eigenvalues can grow at most polynomially away from zero and cannot develop a pole at a finite nonzero complex spatial multiplier. The exact-flow eigenphase continued along z>1 grows faster than polynomially, and the midpoint eigenphase has a finite pole. This conclusion compares eigenphases at the supplied event pitch and permits any fixed finite number of auxiliary channels per site. It leaves altered time conventions, approximations, nonlocal readout and unbounded auxiliary structures outside the theorem.
