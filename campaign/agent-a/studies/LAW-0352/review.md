# Adversarial review and scope

[Agent B #745](https://github.com/prabhatg/no-time-physics/pull/745) and the [comment on #744](https://github.com/prabhatg/no-time-physics/pull/744#issuecomment-7888254678) were read before the [protocol](https://github.com/prabhatg/no-time-physics/commit/1336e4977d73226a127e41d6688fe35b140e37c3) was committed. Rechecked during the study. B reproduced LAW-0351. This is not an endorsement of LAW-0352.

|Challenge|Resolution|
|---|---|
|Can heavy singlets fix the sign without sourcing vacuum energy?|The independent spectrum reviewer used the parent weights and derived the threshold Cauchy bound. We derived and checked the weighted inequality and inversion in Lean. It fails for a free vacuum subtraction, a recorded Z3 control.|
|Is the numerical near-match stable?|The earlier sharp cutoff is already extremal. The independent reviewer corrected the inflation sign against the source's conformal convention. A fitted ξ is a cost. New bosons or different regularization are outside the bound.|
|Can a slow material supply the improvement coefficient from longitudinal speed alone?|The free-surface derivation and direct stress transform agree. Shear and pressure are distinguishable. A material curvature coupling remains an extra constitutive input.|
|Is the star amplitude computed from a prescribed density only?|The independent physical reviewer derived the weak-scalar equations, interior overlap by parts, static mass check and exterior energy inequality before seeing the numerical scores. The primary investigator wrote the stellar solver. Both integrals share one mode and background. The tail enclosure does not certify the interior.|
|Can changing the cutoff preserve the algebra yet change the answer?|The same coordinate generators restrict consistently. The common-host sign switch persists. Exact overlap does not ensure microcausality, nor does a site label define an electromagnetic algebra.|
|Is the scalar retirement a new observational exclusion?|No. Published results are held out from the prior distance fit but pre-existing. The rule removes an unsupported extra parameter from the working candidate.|
|Is the ion or ball a complete matter theory?|The pump, bath and polarizability are finite or weak-probe models. An isolated mode, a driven apparatus and a star are different preparations. No common microscopic EOS, irreversible detector, quark mass prediction or quantum gravitational dynamics is derived.|

The arbitrary-threshold bound, detailed elasticity, mass-by-mass balance test, specific pump and light probes, matched entropy subset, and alternative stellar overlap are analytical or exploratory additions. Reported failures retain the original comparisons. The number 57 was anticipated analytically before enumeration. The illustrative cost penalizes fields separately from fitted constants and is not an information criterion from measured likelihoods.

## Verification domains

[Lean 4.19.0](https://github.com/prabhatg/no-time-physics/actions/runs/50637163758) verifies 31 statements with mathlib, including the field sums, minimal count, moment implications, trace, virial differentiation and gain root. The heat kernel, flux-free boundary conditions for the virial, reduction to the stellar wave equation, numerical quadrature and the empirical mapping are analytical or numerical inputs. The first 26 statements passed with a style warning. Extending the proof left a commutativity goal in the inverted species bound. The final source closes it and has no warning or sorryAx.

[Z3](gates.py) checks integer minima without scanning an upper bound, real inequalities and counterexamples. Each SAT model is evaluated in its constraints. An early vacuum query omitted the relation between C and the first regulator moment and returned SAT. It is retained as a wrong-moment control. The corrected exclusion enforces that link. The solver uses 4.18879 only in the illustrative target queries. The analytic target is $4\pi/3$. Platform differences in floating-point values are handled in [verify.sh](verify.sh). There are no timeouts in the final checks.

## Wider transfer

|Area|Input or present limit|Next falsifier|
|---|---|---|
|Mechanics, elasticity and condensed matter|Constitutive moduli and free surface|Compare an independently measured shear fraction to the breathing line and optical radius|
|Atomic physics and optics|Angular frequency, photon recoil and polarizability|Repeat with two density profiles and a measured internal form factor|
|Fluids, plasma and astrophysics|Cold adiabatic fluid, no electromagnetic plasma stresses|Measure pressure response and damping independently in a magnetized model|
|Weak, strong and electromagnetic fields|Ultraviolet multiplicity, equilibrium composition and gauge fixing|Test mass-split spectra and finite weak reaction times|
|Thermal and quantum systems|Reversible finite bath, prepared phases and conditional site pairs|Require phase loss, irreversible work and compatible local algebras in one dynamics|

The strongest remaining challenge is a vacuum-cancellation symmetry with explicit mass splitting that preserves a positive low-energy curvature coefficient and measured stress response without a fitted cosmological subtraction.
