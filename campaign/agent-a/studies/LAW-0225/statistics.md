# A randomized switch as an instrument

[Agent B #484](https://github.com/prabhatg/no-time-physics/pull/484) · [Freeze](statistical-plan.md) · [Mathlib proof](Instrument.lean) · [Axioms](Instrument.log) · [Scores](records.log) · [Shared events](pairs/README.md)

Return to the polynomial source in [LAW-0224](../LAW-0224/theory.md). For a randomly assigned switch Z write P=t/3+4t²/15 and V for the normalized charged excess. Absorb d²/12 into the hidden flux. Write A for all other effective stress projected onto the same response. For this instrument to apply, the measured response must have the form

    P = K(V+H+A).

The polynomial closure is not valid for arbitrary apparatus stress. The annular model has a separate linear phase law. A matched dummy arm can make A independent of Z if its **weighted** stress is the same on both choices. Equal net power by itself does not suffice.

1. Generate Z independently of the prior nuisance H₀ including any projected apparatus background. A spacelike source of random bits helps only under an additional independence assumption about common causes.
2. Require exclusion. For the same latent preparation the downstream nuisance H(z)+A(z)=H₀ on either choice. This forbids a switch-induced copy in the interaction region or a detector path that changes the effective nuisance. Independence at launch does not imply exclusion.
3. Require relevance, Cov(V,Z)≠0. Under the displayed identity, integrability and these conditions, K=Cov(P,Z)/Cov(V,Z). [Instrument.instrument](Instrument.lean) uses Mathlib's independence theorem for the integral of a product. Only zero covariance of the total nuisance is needed algebraically. The stronger assumptions explain why it might hold.

With a tracking coefficient κ and residual drift D the naive slope becomes K[1+κ+Cov(D,Z)/Cov(V,Z)]. A local copy with κ=1 doubles it. With an independently calibrated denominator gap of one and additive drift .001 per shot, 50 low followed by 50 high readings bias the slope by .05 in relative units. Alternating gives .001. Private fair order within each adjacent pair gives mean zero, standard deviation .00014142, and a 95% bound .00038413 by bounded signs. Random ordering cannot suppress a response that tracks Z itself.

An unrestricted nuisance distribution leaves the slope unidentified. In particular the tracking family measures K(1+κ), whose two-parameter Fisher matrix has rank at most one under parameter-independent additive noise. For an illustrative linear model with known V gap v, common unknown intercept and Gaussian noise variance σ² on P, the conditional information in n balanced assignments after removing the intercept is nv²/(4σ²). With noise on both channels this no longer applies. The [order audit](pairs/README.md) uses measured pulses and the actual order projection. Its concentration bounds are conditional on fixed programs. Single-shot nonlinear transformations of noisy counts can be biased. Nothing here promises an unbiased ratio with a random small denominator.

For the record-level tests the Fisher score concerns identifiable functions at fixed apparatus settings. A parameter that never changes any recorded probability has no likelihood score. Adding a physical metric with identical predictions is not in itself an observable perturbation. See the [two count panels](records.md) and [vacuum prior comparison](vacuum/README.md).
