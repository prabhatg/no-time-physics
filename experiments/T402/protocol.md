# T402 · Can a recoil record refocus a flavor fringe?

This prospective extension uses an active operation absent from the initial B150 cohort. The initial conditional clock was exactly G464's joint count divided by G463's recoil-tag count at each setting. [Retained initial study](initial/result.md)

At emission the two mass channels acquire a relative phase linear in the local recoil momentum. Each returned momentum record drives a phase correction on its paired flavor subsystem. Two cohorts receive analyzer phases separated by π. The observable is the signed difference in their positive flavor tag probabilities, per returned pair. The physical comparison switches the sign, strength, offset and resolution of the feedback. No threshold or recoil postselection enters this primary observable.

## Calibration and rules

Use the shared single-line recoil width σ = 0.16, a source in branch 1 with weight 0.64, and analyzer angle 0.59 radians. A separate phase actuator produces one radian per unit gain and one marked momentum width. Its sign is calibrated with two labeled pointer marks. For parent rest-frame mass M, daughter mass R and channel masses m₁,m₂, determine packet centers p₁,p₂ by two-body energy balance. Let z = (q−(p₁+p₂)/2)/σ and g(z) denote the Gaussian recoil packet amplitude. Add source shear uz to the branch-2 phase. The feedback adds −v(z−d+η), where d is the readout zero offset and η is independent Gaussian meter noise of calibrated RMS r. The device only observes its meter port, record return and paired flavor tag. It cannot access the emission channel or the unsmeared momentum.

The local-record forecast for the base-phase minus π-shifted probability is

D = 4√[w(1−w)] cosβ sinβ exp[−(p₁−p₂)²/(8σ²)] exp[−((u−v)²+v²r²)/2] cos(φ+vd).

The rival actuator applies the same phase to every returning pair using the actual population mean of the momentum meter. This fits the unperturbed calibration and every v=0 cohort. For active feedback, the rival residual dephasing factor remains exp(−u²/2), and the phase is φ−v[(w−1/2)(p₁−p₂)/σ−d]. Unit conversion and arm weights are held fixed for both rules. The real comparison requires record-specific feedback and a transversely coherent flavor analyzer. An ordinary neutrino detector does not supply them.

## Frozen cases and controls

Case 0 calibrates the phase-off reference. Case 1 exposes uncompensated shear. Cases 2–4 use signed matched or wrong-sign feedback. Case 5 adds finite meter resolution. Cases 6–7 move the readout zero, with the last scoring a signed quadrature. Every case issues 4,096 shots at each of its two analyzer phases. Every 37th shot misses return, and each other multiple of 53 exhausts the record. Returns use equal-weight deterministic Born-probability strata. All outcomes and denominators are retained. No empirical sampling uncertainty or independent-calibration error is assigned.

Forecasts are frozen numerically before scoring in [forecasts.json](forecasts.json). Reject a rule if any signed difference has absolute forecast-minus-observation error greater than 0.01. The independent benchmark solves for each line center by bisection and integrates the phase-dependent detected wavefunctions over recoil and meter noise directly, using 1,024 and 4,096 recoil intervals and 10 and 24 Gaussian quadrature nodes. A candidate/independent discrepancy greater than 0.0001 flags a numerical failure.

## Supplied physics

The test assumes two-body relativistic energies at c=1, a parent rest frame, Gaussian recoil amplitudes, prescribed channel masses and source weights, Born detection, the externally programmed phase shear in radians (ℏ=1), the external analyzer phase and event order. The simulator supplies no propagation clock, weak vertex, macroscopic ruler or gravity. Covariances for independent experiments cannot be inferred from the simulated deterministic cohorts. All 16 profile settings share the same apparatus calibration.
