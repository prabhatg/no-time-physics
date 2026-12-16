# A positive energy limit from a circular probe

[Plan](plan.md) · [Tensor and aperture checks](geometry.py) · [Values](geometry.log) · [Single-ray follow-up](ray-plan.md) · [Bounds](ray.py) · [Outputs](ray.log)

## A classical branch

Use the Einstein action with the focusing convention Rᵤᵤ=8πGTᵤᵤ on null matter, positive null dust streams and a minimally coupled scalar test field. In 3+1 dimensions, signature +−−−, take ℏ=c=1. In null coordinates u,v and the Euclidean transverse plane X use

    ds² = 2 du dv − dX² + Φ(u,X) du²,
    Tᵤᵤ = f(u) e(X),        ∫ f du = 1,       e ≥ 0,       ∫ e d²X = E.

E is an integrated light-front momentum, not an arbitrary rest-frame energy. Null dust is independent of v and travels along the parallel vector ∂ᵥ. It is conserved even for a compact transverse profile. [SymPy](geometry.py) gives det g=−1 and Rᵤᵤ=ΔΦ/2, with no other Ricci component. Fix the incoming transverse boundary by excluding added harmonic tidal fields. With Δ log r=2πδ²(X), integration over u gives

    ∫ Φ du = 8G ∫ e(Y) log(|X−Y|/r₀) d²Y.

Any common reference r₀ cancels. For the scalar mode exp(−ipv)ψ, p>0,

    i ∂ᵤψ = [(m²−Δ)/(2p) + pΦ/2] ψ.

In the impulse limit the instantaneous phase is −4Gp times the log integral. This is exact for the test mode across a prescribed impulsive branch. It ignores counterpropagating stress and uses calibrated transverse phases before free propagation can mix the outputs. Finite pulse width adds diffraction and noncommuting kinetic terms. For context see [Adamo, Cristofoli and Tourkine](https://arxiv.org/abs/2112.09113). The quantum experiment below postulates coherent control of the branch phase. A classical metric solution by itself does not imply that postulate.

## Why use two rings?

For a uniform circular distribution at radius r the angular average of log distance to a point at radius s is log max(r,s). Expand log(1−z) inside the circle and integrate the real part termwise. The boundary follows by the integrable logarithmic singularity. With b=2a and L=log(b/a), subtracting the inner potential from the outer potential gives the weight

    w(s) = [log max(b,s)−log max(a,s)] / L.

It is 1 inside a, 0 outside b, and between 0 and 1 everywhere. This also holds for matched finite annuli with the outer radius exactly twice the inner for each radial quantile. It survives arbitrary angular structure of the **source**. [Pulse.shell and energy](Pulse.lean) bound finite positive sums. The integral follows by positive approximation. Negative stress, an unknown harmonic solution singular inside the rings, a meter not sampling the stated measure, or an uncontrolled nongravitational phase can invalidate the bound.

The source has two equal-momentum states. One is a uniform disk of radius R=a/4, the other a circular shell at 4a. The latter can be broadened away from the probe. The meter either samples the inner or outer annulus with the same total p. The central phase difference minus the exterior one is χ=4GEpL. The coupling relative to a reference G₀ is g=G/G₀. Matching the earlier K=8πGm²/q² requires the same mass and charge calibration. Measuring χ without knowing Ep gives only a product.

The ideal collective meter uses a fixed transverse momentum distribution in each logical state. Its bilinear phase is the integral of the test phase over that distribution. Treat this as an additional interaction law, realizable formally by summing the phases of many fixed rays in a prescribed classical branch. A single angular wavefunction does not generally have this phase. A regular polygon of n rays instead averages logs to log|rⁿ−sⁿ exp(inφ)|/n by polynomial factorization. A point arbitrarily close to a vertex makes the response unbounded. At s=.99a even 64 aligned rays have 1.681% error relative to the full log band. With equal angle weights the mean complex amplitude differs from the exponential of the mean by .2371 at that offset and χ=π/3. The [numerical checks](geometry.log) compare 4,096 and 8,192 angles. No position-uniform finite-polygon bound holds for point sources.

## Resource and causal ledger

In the input and output flat regions one can encode each path by degenerate modes. A lossless switch routes the same E into the chosen profile. The rejected input is vacuum or a separately accounted parked channel. A private independent bit chooses the p rail. For ideal logical gates the free energies obey

    E_in = E + B + p + E_reference + E_switch + E_support + E_dump,
    E_out = E + B + p + E_reference + E_switch + E_support + E_dump

in a fixed frame with the common conversion from null momenta to frame energies understood. This equation describes the degenerate routing model only. The logical switches commute with the assigned free energy. The spare carrier B may remain parked in the exterior sector in the reference implementation or be routed with the visible pulse at reduced coupling. Thus even equal total energy and an identical net work ledger permit the same **differential** signal. Exterior measurements that determine an absolute total gravitational flux with an independently calibrated incoming energy are extra data. The exact visible-channel copy matches the logical gate in both cases after removal of local phases. It does not promise identical exterior geometry for a fixed audited total energy at two different G.

Every positive co-propagating contribution inside the interaction, including reference light, rejected beam, moving support or pump radiation, counts against B unless independently subtracted. A fixed common unitary independent of meter choice does not generate distinguishability. The model assumes the switch and reference outside the interaction give no direct distinguishable signal. A massive support, recoil, transverse stress, a dump in the meter cone or a field carrying the rail bit is not covered merely by listing its energy. Full backreaction of two beams would include Tᵥᵥ. Measurement stores a record, and clearing random bits for reuse needs a reservoir. An ideal isothermal reset of an unbiased independent bit costs at least kT ln 2 under the usual reversible entropy accounting. Uncomputing a coherent copy need not erase a classical bit. No stress-free switch, complete Einstein solution of an apparatus, or costless reset is claimed.

For the scale screen set G=1, p/E=.001, a=10⁶, χ=π/3. Then E=19.4344, p=.0194344 in Planck units. For uniform equal-duration profiles and fractional half-width ε, the narrow inner annulus area is 4πa²ε. The peak meter to disk stress ratio is .001/(64ε). Unknown independent radial offsets change the log band fraction by at most log[(1+ε)/(1−ε)]/L for the central signal. The initial grid .0001,.001,.005,.01,.02 passes neither pair of conditions simultaneously. **Exploratory** ε=.002 passes both at .78125% and .57708%. This only compares peak scales and radial error. The aperture metric does not bound all local interactions, the momentum spread or the backreaction phase to 1%. At fixed finite exposure a meter wavepacket, its focusing and path references are additional physical inputs.

## A different test using one pair of rays

After the failure of amplitude averaging, prepare the known central disk. Privately rotate the two meter rays by the same uniform angle φ. The two momenta are coherent alternatives. Estimate the meter sine quadrature itself, not the phase of its angular mean. Use a known reference zero for the exterior signal. Hidden stress is fixed independently of φ, with total ≤B per trial. Permit positive classical profiles or a mixture over commuting profile eigenstates. No angle-dependent response or postinteraction modification of the meter is allowed.

For a point at radius s, write Y for the difference of the log distances divided by L. Its mean is w(s). Fourier series and Parseval give Var Y ≤ C=π²/(12L²), because each cosine coefficient is a difference of two numbers in [0,1] divided by nL. This is uniform even at the integrable singularity. The hidden signal Z is a positive weighted sum of Y, with weights summing to at most r=B/E. Conditional on the hidden profile, 0≤mean Z≤r and Var Z≤Cr² by the triangle inequality in mean square. Thus E[(1+Z)₋²]≤Cr² for the negative part. For t=gχ, the inequality sin u ≤ u+(u₋)²/2 follows from sin u≤u for u≥0 and the unit second derivative bound otherwise. Consequently

    E sin[t(1+Z)] ≤ t(1+r) + t²Cr²/2.

This is a uniform necessary condition, with no sharpness claim at finite angle. For a clean signal sin χ at g=1/2 the lower bound on r tends to 1 as χ decreases to zero. At χ=.1 it gives .95744 using exact means. With 10⁸ independent attempts, .8 efficiency and the same conservative double-error allowance as in the [quantum test](measurement.md), the planned lower limit is .94488 at 95%. At χ=.01 and 10⁶ attempts it yields no exclusion. These are ideal point-ray statements. Contact with a localized carrier or correlations with the angle selector can defeat them. They do not assume that a spatially extended one-particle state measures the averaged phase.
