# Does the selective wavelength survive a finite measurement?

[Protocol](plan.md) · [Follow-up](extra.md) · [Calculation](packet.py) · [Results](packet.log) · [Parent](../../LAW-0234/dynamics.md) · [Physical windows](windows.md)

**The initial zero survives any symmetric spatial average of the isolated plane wave. Every tested finite bandwidth and even monochromatic finite-time gates leak hidden density into the reading.** Two apertures and two epochs can in principle separate a visible mode from two unknown hidden amplitudes in the restricted preparation. An unrestricted anisotropic stress can reproduce the result. The particular optical instrument tested below fails its weak-gravity and frequency budgets.

## Preparation and transfer

Use the parent's positive-sign cosmological branch at central reference multiplier 1000, B=1 at midpoint and N=ln B from −ln(2)/4 to +ln(2)/4. Initialize d=U=s=0 on both leaves. On each put a fractional comoving density perturbation proportional to [cos(k₋z)+cos(k₊z)]/2 with k±=(1±b)k★. The crest is z=0. Amplitudes and signs can differ between leaves. The preparation extends over the spatial slice. No local source of a global wave is established. The [background](flow.py) and [geometric ODE](direct.py) are excerpts from LAW-0234. Compute k★/m=2.1424786 directly from its positive-root formula and independently compare the hidden slope with the equation for ḋ. Keep wave numbers fixed as the universe expands. Two integration tolerances agree within 10⁻⁶ on each logged single-line response.

Measure the directional Ricci difference ℛ_L/m² with opposite null probes in calibrated local frames. Average on synchronized comoving segments centered on the crest. Their half-widths are A=π/(4k★) and 3A. The aperture matrix is Wᵢⱼ=sinc(Aᵢ kⱼ), with sinc x=sin x/x. Response to either leaf's density is W times the vector of its two gains, divided by two. Use the initial derivative in N, forward differences with step .001 or .01, and the final change with no division by time. The initial ℛ_L vanishes.

| Half-band b | Initial hidden response A, 3A | Hidden response at .01 per N, A, 3A | Worst signed leakage at .01 per N, A, 3A |
|---|---|---|---|
| 0 | 0, 0 | −.00714, −.00238 | .00714, .00238 |
| .01 | −.00355, .00119 | −.01063, −.00120 | .22396, .07454 |
| .10 | −.35477, .12019 | −.35560, .11686 | 2.2571, .7153 |
| .20 | −1.41613, .49233 | −1.39782, .48573 | 4.6195, 1.2519 |

Worst signed leakage allows each hidden line either sign with the same amplitude cap. These are linear gains per unit input. At b=.10 the visible .01 gains are 74.23 and 22.25. At b=0 the .001 hidden gains are +.00346 and +.00115. The change of sign with time makes gate calibration material.

**Retuning cannot restore both zeros.** For x=A k the ratio sinc(3x)/sinc(x)=1−4 sin²(x)/3 decreases strictly on 0<x<π/2. Both sidebands remain there even if the common center is shifted so that the two lines straddle k★ at the tested widths. Therefore W is invertible for b>0. Its two outputs can simultaneously vanish only if both individual gains vanish. There is only one positive hidden zero. At b=.10 retuning to aperture A gives k/m=2.10997 and leaves .22042 in the second. Tuning to 3A gives 2.18472 and leaves −.84115 in the first. At b=.20 the large-aperture bracket failed. Its 1001-point scan had minimum .4000, without a proof excluding individual roots between samples.

A compact spatial weight cannot erase an open interval of arbitrary hidden modes while retaining visible modes. Its Fourier transform is analytic and would have to vanish on an open set where the hidden gain is nonzero. This concerns a linear instantaneous readout. Combining temporal transfer functions changes the problem.

## Equal-data stress challenge

At the initial slice write z=(k/k★)². Expansion of the link constraint gives a quadratic in z. The two numerical columns are

    G_L=.039363686+17.938652 z+63.239506 z²,
    G_R=4.5361654+3.5245078 z−8.0606732 z².

As a local Einstein rival admit a traceless spatial stress whose initial N derivative in curvature units is proportional to the trace-free Hessian of the same visible contrast. Give it the measured pure-visible derivative at k★ and zero initial anisotropy. Its scalar directional derivative is 81.217522 z. At b=.10 this predicts 65.786 and 98.273. The held-out visible tree values are 56.061 and 114.334. Neither hypothesis can infer hidden initial pressure from an L-only measurement. Pressure and flux conservation constrain the evolution, so the matched initial slope supplies no complete rival cosmic history.

Allowing terms through fourth spatial derivatives of both amplitudes can match both polynomials on the chosen axis. A term independent of k in a scalar quadrupole also requires directional initial data or a nonlocal longitudinal projection. This is extra freedom. With arbitrary conserved stress X=G_L−g T_L and constant g the [parent inverse construction](../../LAW-0234/rival/README.md) reproduces even the later transfer with exactly the same background and preparation. This costs the full hidden dynamics or free response functions. No aperture distinguishes that rewriting. Z3 checks five algebraic exclusions and two possible controls.

## Conditioning and exposure

A weight perpendicular to the coherent hidden column removes that nuisance when the columns are independent. At b=0 the rows are proportional. The original noise estimate divided by zero there. We report the rank loss explicitly for unrestricted nuisance amplitudes. At b=.01 the .01 gate has condition number about 33880. Allow two independent hidden sidebands and one visible amplitude. At one gate with both hidden gains nonzero the hidden modes span both aperture records. The alias coefficients in the log solve this linear system without amplitude bounds. They can exceed the weak simultaneous seed budget and do not prove an alias at fixed small bounds.

Take both .01 and final changes with separate initial readings. Each joint attempt uses two gates with freshly sampled baselines. Assume independent Gaussian errors of 10⁻⁶ m² per raw aperture reading even for overlapping windows, equivalent reproducible preparations with common nuisance parameters and exactly one missing attempt per five with no revocations. Difference errors are √2 times the raw rms, divided by .01 for a slope. Whiten the four readings and multiply gains by the target initial contrast 10⁻⁵. For visible column l and hidden matrix H the profiled Fisher information is ||(I−HH⁺)l||². Divide (3+Φ⁻¹(.9))² by this information to get the minimum complete count for one-sided 3σ size and 90% power against zero visible template. Round up to groups of four completions per five attempts.

| b | Fisher information per joint completion | Matrix condition | Joint attempts |
|---|---:|---:|---:|
| .01 | 9.698 | 1519 | 5 |
| .10 | 5.320 | 219 | 5 |
| .20 | 1.361 | 192 | 20 |

These forecasts test a specified visible template conditional on the transfer law. They cannot exclude arbitrary Einstein stress. Finite spatial drift, calibration or detector correlations can swamp the ideal errors.

## Causal and physical costs

The available light distances ∫nᵢ dN/(B yᵢ H) are 3.13034 on L and .93916 on R. The half-widths are .36658 and 1.09975. An L station at the large edge must release data by N=.06056 for central receipt at the nominal endpoint. The final slice itself needs extra delivery time. The R edge cannot reach its center within the full window even with emission at the start. This grants no cross-leaf bridge. Distributed preloaded sensors, clock synchronization, background conversion from N to an L trigger, independently calibrated pressure and initial phases are external. The parent phase clock and flux ruler do not separately supply proper time, arm width or metric focusing. A fundamental geometry with the same records is allowed.

With simultaneous 10⁻⁵ contrasts, sampled bounds give |d|≤.00102, |Fξ|≤.000049, lapse ≤.000246, physical shift ≤.00176, density ≤.000271 and velocity ≤.000186. These are triangle bounds across the leaf seeds and two lines at 31 times. They provide neither uniform nonlinear control nor a preparation.

Take one-way infinitesimal-bundle angular radii with affine leg L at unit launch energy. Leading fractional change is −Ric(k,k)L²/12 from null geodesic deviation. Corrections depend on gradients and shear. Assume effective fractional single-sample noise .01 on the normalized difference. At .01 in N the L proper interval is .06922/m. Giving a leg half that span requires about 10¹⁶ samples per axis for the target curvature precision. Requiring ωL=10 gives ω≈289m, above the [conditional weak benchmark](../../LAW-0231/cutoff/README.md) near 117m. At .001 the cost grows to about 10²⁰ and ω≈2912m. Using G_lab m²=13.17793×10⁻¹²/p and two axes of single quanta confined simultaneously to radius L gives formal 2G_lab E/L above 10¹¹ even for the longer leg. Weak backreaction fails long before such a budget. This illustrative failed design uses the old weak normalization, independent of the physical windows. The cutoff is a flat scattering benchmark. Distributed or phase-sensitive protocols have different costs.

Run **bash replay.sh** with the study dependencies.
