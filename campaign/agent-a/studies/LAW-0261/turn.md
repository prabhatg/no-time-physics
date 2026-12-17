# Two failures of a smooth reservoir

The [fluid calculation](current.md) is a conditional transfer map. We find two independent reasons why it cannot yet be connected to the inflation solution as a prediction.

## A nonlinear field returns through zero

The [linear review](resonance/README.md) finds that radial variations become large compared with the returning field while angular energy is small. Test this with a nonlinear continuation in a plane-symmetric subclass. Use W=G²/f≈1601.48 GeV, τ=Wt, spatial coordinate W times comoving length, X the signed Cartesian field in f units, and hold the orthogonal field at zero. Retain the large-field term U=(1−X⁴)², and neglect the tiny tilt and chiral terms for this short test. With b the scale factor,

    X″ + 3h X′ − b⁻² ∂²X + 8X³(X⁴−1) = 0,
    h = b′/b = f sqrt(⟨X′²/2+(∂X)²/(2b²)+U⟩/3)/M.

This is an averaged Friedmann source with periodic boundaries. Local metric perturbations, particle currents and environmental damping are omitted. Gradients use the discrete nearest-neighbor Laplacian. Periodicity cancels the spring work pairwise, leaving d⟨E⟩/dτ=−h⟨3X′²+(∂X)²/b²⟩. Compare this independent work integral with direct Hamiltonian energy. Start at X=.001 with X′=2X² on the homogeneous outgoing branch. Add a traveling mode with k=.021, rms δX=kW/(2πf), displacement proportional to cos and velocity to k sin. This is a classical test of a specified initial fluctuation. It is neither a sampled quantum state nor a restart after reheating.

[Protocol](nonlinear.md) · [Nonlinear solver](nonlinear.py) · [Grid results](nonlinear.log)

| Relative wave | First rms > .1 of reference | First negative X | Minimum X at τ=620.75 |
|---|---:|---:|---:|
|0|none|none|.005426|
|.01|none|none|.005188|
|.1|82.50|none|.003277|
|1|44.25|79.00|−.007338 on 512 sites|

Times are relative to τ=499.75 near the first outer turn, sampled every .25 in this interval. The homogeneous first inner turn is near +120.6. All four meshes from 64 to 512 give the same sampled flag and sign crossing at unit amplitude. The minimum on coarse grids is unstable and the late mean still changes from .178 to .194 between 256 and 512. The energy plus work residual is <3×10⁻¹³. Profile convergence after steepening does not follow from energy conservation. The crossing of the signed coordinate is meaningful in this invariant plane. A transverse field could rotate around the origin. No defect density or energy partition is inferred.

This is a counterexample to assuming that homogeneous oscillations automatically persist up to perturbative reheating. It does not rule out later effective matter domination by fragments. A restart using the same D₀ or an assigned thermal fraction would hide precisely the missing calculation.

## A narrow daughter line challenges the thermal assumption

Even if a pressureless radial reservoir forms, the daughters of σ→aa initially have momentum p₀=m/2. For one massless real degree of freedom the number per logarithmic momentum is p³ n(p)/(2π²). Two daughters are injected per decay. The dilute occupation added as a characteristic redshifts through an ideal narrow line is

    K = (2Γ₀ D_phys/m) (2π²)/(H p₀³) = 32π² Γ₀ D_phys/(H m⁴).

For D_phys=D₀ this gives **K≈1.55×10⁹**. More strikingly the dimensionless small-signal gain coefficient loses all explicit dependence on the Planck or QCD scales,

    2 K H / m = π/16 × D_phys/D₀.

This cancellation follows from D₀=m²f²/32 and Γ₀=m³/(32πf²). [Lean](Current.lean) checks the cleared identity. [Arb](checks.log) evaluates it. It relies on the given canonical width and reservoir normalization. It is not universal across actions.

For a narrow top-hat of width ε in ln p and isotropic uncorrelated daughters, stimulated net loss contains 1+2n. Locally, along a characteristic, use ṅ≈(KH/ε)(1+2n)−γ n with a trial linear sink. A finite stationary nonnegative solution needs γ>2KH/ε. At ten percent of D₀ and ε=.1 that exceeds .196 m. Expansion alone gives a residence time ε/H, far longer than the inverse initial gain in this model. Even the dilute estimate dwarfs n_B(m/2)≈2T_a/m at the thermal peaks. Equal number and energy cannot fix the line occupation. Three equal phase-volume cells centered at (.5,1,1.5)p₀ with populations (3,0,3) and (0,6,0) preserve both moments while changing stimulation from 1 to 13. A second energy moment distinguishes this pair. More bins can match more moments.

This is a local consistency diagnostic. Stimulated gain cannot be integrated exponentially through an undepleted condensate. Correlations, induced inverse decay, fragmentation, broadening of the parent line, and nonlinear depletion may all intervene. The challenge to a closure using only energy persists even with the equilibrium inverse reactions included. The decisive new measurement in a field calculation is the occupation and anomalous pair correlator around half the instantaneous radial frequency, together with the surviving coherent fraction. A measured final radiation share alone cannot identify them.
