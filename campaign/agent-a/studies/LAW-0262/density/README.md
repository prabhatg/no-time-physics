# What would a count density add?

**Counts alone leave the origin of a unit undecided. A specific stochastic coupling would predict an angular correlation.** In a Gaussian past-cone model, the rms of the shell average at z=2.33 is only .218 of the local rms after fixing today's value. A homogeneous stochastic rival with the same entire time-series distribution on a comoving worldline gives a ratio of one. Either can be constructed on a fundamental metric. Neither the noise nor its coupling follows from count density.

[Original plan](plan.md) · [Lean](Density.lean) · [Axiom report](Density.log) · [Solver tests](rivals.py) · [Witnesses](rivals.log) · [Interval calculation](cone.py) · [Bounds](cone.log)

## The extent of the degeneracy

Response to [B #560](https://github.com/prabhatg/no-time-physics/pull/560). Start with Poisson events of intensity d times invariant four-volume, causal order and covariantly transported local records. Let t→at, lengths→b times lengths, speed c→bc/a and density d→d/(ab³), in coordinates using a temporal and three spatial units. Each causal comparison and every cell intensity survives. Clock frequencies divide by a and wave numbers by b. Duration and length thus need separate tests. Fixing a numerical light speed forces a=b=λ. In equivalent geometric language g→λ²g preserves the cones and scales the four-volume by λ⁴. The compensating density then scales by λ⁻⁴.

Lean proves the cone and phase identities and equality of joint finite disjoint-cell count laws for **any** product rule with probabilities depending on the mean. Refine overlapping regions into disjoint atoms. The point-process interpretation follows by the usual Poisson coupling, pushing the same sampled event set to the new coordinates. Every observable built solely from those counts, order and unchanged marks then agrees sample by sample. This analytical extension assumes no detector introduces an untransformed scale. It does not prove arbitrary dynamics or marks to be scale-free.

A restricted converse, also checked in Lean, uses a calibrated shape L/T and count intensity dTL³. If two rectangular cells share both inputs, their positive lengths and times differ only by a common dilation and their densities by its inverse fourth power. One input fixes the remaining scale **within that class**. For a general spacetime a smooth positive conformal factor Ω(x) and compensating local density Ω(x)⁻⁴d preserve the point law and causal order while varying geometry. Homogeneity of both densities blocks this rival. Unknown thinning efficiency independently trades against intensity even in a homogeneous box. Z3 checks both threats in finite cells. None of this recovers a dimensional second or micron. Changing units and introducing a measured stochastic process are distinct operations.

## A conditional signal from overlapping past cones

Inspired by [Everpresent Lambda](https://arxiv.org/abs/astro-ph/0209274), take a centered Gaussian random measure B on spacetime, with independent increments and covariance equal to common four-volume. This is an added rule, equivalent at large counts to independent unit-variance marks divided by the square root of the count density. Gaussianity is exact in the continuum model only. Put V=H₀⁴ Vol and measure energy density in M_P²H₀² units with the **unreduced** M_P. For Planck counts d=M_P⁴ the variance rule is

    Y_i = A B(C_i)/V_i,       Cov(B(C_i),B(C_j)) = V_ij,
    rms(δρ_i/M_P⁴) = A/√N_i,      N_i = (M_P/H₀)⁴ V_i.

Here i is an event, C_i its past to a fixed initial surface and V_ij the intersection. The reference background is spatially flat FLRW with signature (−+++), Ω_m=.315, Ω_Λ=.685, no radiation, a=1 today, H₀=1.44×10⁻⁴² GeV, M_P=1.22×10¹⁹ GeV. Use the matter-plus-constant extrapolation to a=0. This is a specified geometry test, not the actual early plasma history. B's unit Hubble four-volume gives N≈5.15×10²⁴³ and rms 1.393×10⁻¹²² times A in Planck density units, or 12.35 times the supplied 2.5×10⁻⁴⁷ GeV⁴ for A=1. The actual model past cone gives V₀≈.123 and rms ≈34.9 times its Friedmann dark density. Even the prefactor depends on the domain. A=1 lies far outside perturbative control on this background.

Condition on Y₀=0 today, or subtract the measured Y₀ from each deviation. Since every observed past cone lies inside today's cone, Cov(Y_i,Y₀)=Var(Y₀)=A²/V₀. The residuals are independent of Y₀ for the Gaussian model. Their covariance is exactly

    A² [ V_ij/(V_i V_j) − 1/V₀ ].

For two emitters at redshift z set U=V_i=V_j, J=V_antipodal and W=angular average of V_ij. In conformal coordinates the radii on each prior slice are R, the emitters are at comoving distance L from us, and their separation is 2Lx for x=sin(angle/2). Two equal spheres overlap by (4π/3)(R−Lx)²(R+Lx/2) if R≥Lx and zero otherwise. Average with density 2x over [0,1]. Omitting 4π/3, the average is R³−LR²+L³/5 when R≥L and R⁵/(5L²) otherwise. Lean verifies the polynomial identities and the sign criterion J V₀<U². A common comoving worldline uses nested cones, giving the same Gaussian trajectory as one spatially uniform Brownian process indexed by V. Thus no amount of single-worldline sampling selects the angular law.

| z | Conditional antipodal correlation | Shell mean rms / point rms | Finite-bin rms of w+1 per A, local | Same on full sky |
|---|---:|---:|---:|---:|
|.51|+.12|.59|65|39|
|1|+.007|.42|87|37|
|2.33|−.0019|.218|219|48|

The [enclosures](cone.log) include the sign reversal. The full-sky rms ratio is √[(W/U²−1/V₀)/(1/U−1/V₀)]. Its z=2.33 value is in [.217,.219]. For [calibration noise](contrast.log) with independent error rms q times today's stochastic rms, the subtraction in the conditional covariance changes to 1/[(1+q²)V₀]. The antipodal sign there reverses back at q≈8.8. Removing the angular monopole uses a different covariance and cancels the calibration term entirely. Its antipodal correlation is (J−W)/(U−W)≈−.052. A uniform rival has exactly zero remaining variance, hence undefined residual correlation.

### What an instrument could read

For a provisional separate-patch response at fixed sound horizon and fixed matter history use δln(D_H/r_d)=−δρ/(2ρ_tot). The sensitivity scale from [DESI DR2 Lyα](https://arxiv.org/abs/2503.14739) at z=2.33 is √(.098²+.026²)/8.632=.01175. This treats the statistical and theoretical errors in quadrature. The single-patch response rms is approximately 22A and the all-sky mean response 4.8A, giving nominal unit signal at A≈.000535 or .00245 respectively.

A more direct discriminator is half the difference between opposite directions, with rms 15.5A in fractional D_H. [Test](extension.md) · [Implementation](contrast.py) · [Output](contrast.log). At A≈.000127, giving a pointwise 10% rms of ρ_Λ, the contrast has signal to noise .237 if each direction enjoyed the quoted independent survey-wide precision. Even then a single pair needs about 4.2× more precision. Real errors are survey-wide, have spatial covariance and cannot simply be assigned to two directions. Clustering, local structure, velocity gradients, selection, redshift integration, the BAO estimator, sky mask and metric perturbations need forward modeling. There is no empirical likelihood here. Euclid or DESI cap-to-cap expansion residuals motivate a covariance test, not a claimed detection. An ordinary metric model with the same random source would duplicate the signal.

## Conservation can even change the sign of the response

A separately conserved fluid with p=−ρ obeys ρ̇=0 by the continuity equation. Variable Y cannot simply be inserted in Einstein's equations as a vacuum constant. For an effective smooth density define a finite-bin w via 1+w=ln[ρ(z)/ρ(0)]/[3 ln(1+z)]. Linearization gives the rms in the table, √(1/U−1/V₀) A/[3ρ_Λ ln(1+z)] for a point. With Gaussian white increments this grows as z⁻¹ᐟ² near zero. No ordinary pointwise w(z) exists. A correlation time or explicit binning is necessary. The pressure prescription by itself supplies no momentum constraint or relativistic perturbation solution.

[Exploratory conservation rival](conserved.md) · [Moment evaluator](conserved.py) · [Results](conserved.log). Along a comoving worldline use pressureless matter compensating a variable vacuum with p=−ρ. At fixed present matter and vacuum residuals, t=ln(1+z), let Y(t) denote the conditional vacuum perturbation and R(t) the total perturbation. Local homogeneous conservation gives R′=3(R−Y), hence

    R(t)=−3 ∫₀ᵗ exp(3(t−s)) Y(s) ds.
    Var(R)/A²=6 ∫₀ᵗ E(E−1) C(s) ds,    E=exp(3(t−s)),    C(s)=1/V(s)−1/V₀.

This follows from Cov(Y(u),Y(v))/A²=C(min(u,v)). The numerical rms relative to fixed-matter response is .835, 1.438 and 2.328 at the three redshifts, with **negative** correlations −.721, −.605 and −.439 between total and vacuum perturbations. Conditioning both present values requires correlated boundary data. This is a backward reconstruction with specified conditional noise, not a generative choice of independent early matter. It changes no count statistics. A full interacting model must close energy and momentum exchange, keep densities physical and propagate metric and structural feedback. No such coupling is specified in the current action.

## Two other independent couplings

* For nonrelativistic momentum diffusion ∂f/∂t=k∇²_p f, the heating rate is 3k/m. Count density permits k=κ d^(3/4) by dimensions but does not fix κ, its mass dependence or the energy source. The [Kaloper–Mattingly estimate](https://arxiv.org/abs/astro-ph/0607485) k≲10⁻⁶¹ GeV³ for neutrino masses above .01 eV corresponds at Planck density to κ≲5.51×10⁻¹¹⁹. This is an older model-dependent estimate. A metric bath can produce the same diffusion.
* A Lorentz-invariant nonlocal kinetic symbol s exp(c s/√d), with s the invariant momentum squared, preserves the vacuum null root exactly, as also does its first-order truncation tested in Lean. No dispersion delay follows on that branch. A preferred-frame rival E²=p²(1±ξ p²/√d) would instead shift the group speed by ±3ξ p²/(2√d) at leading order. [LHAASO](https://arxiv.org/abs/2402.06009) reports a quadratic scale >6×10⁻⁸ M_P at 95% in its time-of-flight model, giving ξ<2.78×10¹⁴ in this convention. Reaching ξ=1 requires about 1.7×10⁷ in energy-scale reach. That restriction applies to the dispersion rival only.

## Verification and scope

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent environment. There are 17 Lean results, seven Z3 exclusions and seven witnesses. First proof attempts used a missing order lemma and an uncancelled cubic factor. Explicit sign reasoning and cancellation resolved these. The formal parts cover algebra, count products and finite comparisons. Continuum point-process, conservation and cosmological assumptions remain explicit.

For Arb enclosure of the geometry put u=√a. Then dη=F du with F=2/√(Ω_m+Ω_Λu⁶) decreasing. Bound each conformal radius by left and right sums. In each of 8192 cells enclose u⁸ F times each lens volume using the extrema of u, F, R and L. Lens volumes increase with R and decrease with L by inclusion or the cap formula. Compare with direct independent integration in a, a coincident-cone control and the analytic dust value 64π B(9,4)/3. The interacting calculation uses independent conformal moments and two integration tolerances. The conditional volume boxes are certified at the stated inputs. The transfer calculations are numerical. The Planck unit, cone assignment, background expansion, signal velocities and detector standards are independent physical inputs. The time and distance rescalings therefore establish an ambiguity. They do not establish emergence.
