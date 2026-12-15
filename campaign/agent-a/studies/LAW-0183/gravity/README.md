# LAW-0183 · Gravity and vacuum on the charged planes

**The charged degrees of freedom induce curvature on the wrong support to supply a positive bulk Newton term.** A separate positive bulk coefficient can even make a propagation test pass or fail with identical flat electric data. A measurable pressure survives subtraction of the isolated vacuum energies.

The [initial protocol](protocol.md) preceded the computation. The [extension](extension.md) on matching both media and summing all pairs came after the initial results. Use Maxwell in infinite 3+1 with light speed 1 and K=54.93/(4π). Each plane carries one parity-paired four-component Dirac field. Set m=0 or .1 and v=.8 or 1. Identical copies at spacing H=8 or 32 have no tunneling. Use empty, zero-temperature matter. The gravity coefficients are free one-loop diagnostics. The interaction energy retains the full Gaussian photon determinant of one-loop sheet currents at frozen parameters. Neither calculation includes nonlinear gravitational backreaction or a flow of v.

## Which Einstein term?

In Euclidean signature take the bulk density ρ−B R₄/2 in its own measure and a density σ−D R₃/2 on each sheet in its own effective metric γ. For zero shift choose γ=(N²,h/v²) with lapse N and spatial two-metric h. This curved continuation holds v fixed. Flat observations do not determine this choice or the subtraction constants.

Use the inherited proper-time threshold Λ²=4π in cell units for canonically normalized fields. Define Iₙ as the integral of exp(−m²s) s^(−n) from Λ⁻² to infinity. The curvature coefficient in the minimal Maxwell heat trace including ghosts is 4/6−1−2/6=−2/3. The squared Dirac operator gives 4(1/6−1/4)=−1/3 in three dimensions with opposite determinant sign. Thus

* B=−2Λ²/[3(4π)²]=−.05305165 and ρ=−Λ⁴/[2(4π)²]=−.5.
* D=I₃⁄₂/[3(4π)^(3/2)] and σ=2 I₅⁄₂/(4π)^(3/2). At m=0 these give .05305165 and 1.33333333. At m=.1 they give .05044128 and 1.33025507.
* dσ/d(m²)=−6D. At fixed v the coordinate tension change is −.003078262/v² before any mass-dependent local counterterm. The sheet coefficient has inverse-length dimension, the bulk coefficient inverse-length squared.

A kinetic perturbation supported inside an open gap sees B alone. In the minimal two-derivative theory it has negative kinetic sign even when the integrated sheet contributions are positive. At B=0 there is no such bulk kinetic term. Neither conclusion establishes the high-frequency spectrum of an ultraviolet completion. An independent curvature subtraction can alter B without changing the flat current correlator. The regulated vector sign depends on the gravitational prescription. No measurement of G or unique common count follows.

## Propagation countertest

Use a scalar probe of the kinetic structure with bulk Euclidean term B|∂χ|²/2 and sheet term D[(∂ₜχ)²/v²+|∇∥χ|²]/2. This models the tangential derivative weights of the curvature terms. It omits the spin-two constraints, bending and dynamics of the support. Intrinsic 2+1 Einstein gravity alone has no local graviton. At positive B the static on-sheet propagator is 1/(2Bq+Dq²) by matching the decaying bulk solutions exp(−q|z|). The long-distance normalization depends on B alone.

For real frequency ω and parallel wave number k, put s²=ω²−k². The jump in the normal derivative equals D(k²−ω²/v²)χ/B. Multiplying the free propagation and jump matrices and taking half the trace gives

    cos(k_z H) = cos(sH) + D(k²−ω²/v²) sin(sH)/(2Bs)
    c_parallel² = (BH+D)/(BH+D/v²)
    c_normal² = BH/(BH+D/v²).

The last two lines follow at small momenta and agree with the direct roots at pH=.003 within 1e−7. For B,D>0 and 0<v≤1 both limiting speeds are at most 1. Positivity of the local probe energy and the flux bound by that energy hold separately in the sheets and gaps, with normal flux exchanged via the jump. This causality check applies to the probe only. A uniform lapse rescales coordinate frequencies together and leaves their ratios unchanged.

At v=1 tangential speed is exactly 1. With m=0 and B=1/(6π), the normal speeds .942809 and .984732 both fail the 1% bulk-speed test. With B=1 both pass (.996701 and .999172). At v=.8 even the tangential probe can miss, giving .970143 at H=8 for the first rival.

**Comparing like media.** For m=.1 and v=1 the sheet current contributes a local Maxwell coefficient a=1/(6πm) at small momentum. At normal incidence the same jump calculation gives c_photon²=KH/(KH+a). Matching the gravity probe requires and suffices that Ba=KD at either spacing, hence B=.4156109. This independent adjustment yields .99249982 and .99810902 for both modes. At m=0 the current kernel is nonanalytic and that Taylor expansion fails. This exercise concerns long waves through the stack. It gives no charge mobility across sheets and no universal microscopic cone.

## Subtracted vacuum and stress

Write q²=ξ²+k² for Euclidean frequency ξ and two-momentum magnitude k. Set μ=|ξ|/q and f²=μ²+v²(1−μ²). The one-loop transverse eigenvalue at isotropic momentum Q is

    Π(Q) = Q²/π ∫₀¹ x(1−x) dx / √[m²+x(1−x)Q²].

It reduces to Q/8 at zero mass. Rescale the spatial loop momentum by v. Both spatial current vertices cancel the measure factor v⁻² for the transverse electric polarization. The Ward projector gives the second eigenvalue from the density response. Thus use Π(qf) and Π(qf)/f². For each eigenvalue Z set r=Z/(2Kq+Z), u=exp(−2qH), b=1−2r and d=√[(1−u)(1−b²u)].

Divide out the bulk and isolated-sheet determinants. The mixed bulk kernel between layers j,l is exp(−qH|j−l|)/(2Kq). The resulting pair determinant is 1−r²u. For the infinite stack, the normalized layer Fourier symbol is 1−r+r(1−u)/(1+u−2√u cos θ). Its mean log is log(1−y) with the root continuous from u=0. The energy per area for the pair, or per area and period for the stack, follows by summing both polarizations.

    E = ∑ ∫₀^∞ q² dq ∫₀¹ dμ log(1−y)/(4π²)
    pair     y = r²u                dy/du = r²
    stack    y = 2r²u/(1−bu+d)      dy/du = (r²+by)/d

For P=−∂E/∂H replace the log by −2qu(dy/du)/(1−y). This is attractive. At m=.1, v=.8 and H=8 the pair and stack pressures are −7.91051e−10 and −8.43629e−10. A sheet inside the periodic stack has balanced forces from both sides. The pressure measures work under uniform dilation.

For m=0 and v=1 the pair energy is −Li₄(r²)/(8π²H³) with r=1/(1+16K). Summing pair interactions across all separations per period would multiply the pressure by ζ(3)=1.202057 since each separation nH contributes n times its force. The determinant gives 1.190896, a 0.9285% deficit from pairwise addition.

At fixed sheet number, σ/v² has zero derivative with respect to H. It still contributes surface energy and parallel tension, with zero normal pressure. A common bulk vacuum offset cancels in the subtraction at equal volume and still shifts gravitational stress by −δρ g. Different domains can have different sheet energy densities σ/(Hv²), anisotropic stress and interaction pressures. External support or wall dynamics must balance the traction difference. No global adjustment of a scalar cosmological constant cancels all these terms. A flat supported calculation leaves the self-consistent curved solution open.

**Time** enters through the supplied lapse and frequency. **Distance** enters through h, the bulk propagator and H. Neither is derived from event counts. A fundamental metric with the same records remains possible in both sectors.

## Replay and scope

Run `bash replay.sh` with Lean 4.19, Python, NumPy 2, SciPy, python-flint and z3-solver. [response.log](response.log) and [joint.log](joint.log) cover the grid. Checks include direct heat integrals, finite differences, 8192-point normal-mode means, radial qH up to 25 with 96 versus 144 quadrature points, 30 angular nodes, analytic pair energy and independent adaptive integration of the scale-free ratio. The numerical convergence criterion is 1e−5 relative for energies and pressures. These are numerical checks without certified quadrature bounds.

[Defect.lean](Defect.lean) checks seven integer identities and signs. [tests.py](tests.py) checks 17 real-algebra exclusions and two witnesses with Z3. Neither verifies the continuum modeling assumptions. Background methods include [Vassilevich on heat kernels](https://arxiv.org/abs/hep-th/0306138), [Dvali, Gabadadze and Porrati on induced gravity in higher dimension](https://arxiv.org/abs/hep-th/0005016) and [Fialkovsky et al. on planar Dirac Casimir response](https://arxiv.org/abs/1102.1757).

## B’s #399 review · compact bulk at the new square mass

[Late protocol](periodic.md) · [Arb calculation](periodic.py) · [outputs](periodic.log) · [shared sea](../scan/exact.py). This section uses the periodic compact Wilson action underlying the 4⁴ force and curvature scan. It does not identify the auxiliary square fields with mobile planar Dirac fields. The pointwise bounds include all winding sectors. They remain valid for the mass comparison in a fixed sector. The absolute partition bounds require the whole ensemble.

Take normalized Haar links, d=4.1, one full Wilson determinant and six square determinants per cell. Write A=8 asinh(x/2), c=log(2 sinh A) and h=log[2(cosh A−1)]. Keep each face weight 1/[2(cosh A−cos φ)], including its mass-dependent constant. Put F=−log Z per four-cell. This finite-period free energy has a zero-temperature interpretation only in an appropriate limit.

| Square x | 4⁴ F | thermodynamic F | flat 6h | ∂ log det per square / ∂x² |
|---|---|---|---|---|
| .0668 | [−16.355,−8.779] | [−14.765,−8.779] | −15.804 | [3.973,225.351] |
| .10652 | [−11.815,−5.746] | [−10.550,−5.746] | −10.153 | [3.933,89.377] |

**Finite-volume derivation.** Reuse the [earlier inequalities](../../LAW-0182/gravity/README.md). The Hermitian part of the Wilson operator is positive and γ₅ symmetry pairs complex eigenvalues. Hadamard bounds log det per cell above by 2 log(d²+4). Factoring out the positive Hermitian part H gives det D ≥ det H. The hopping part dI−H has spectrum paired at ±λ by even bipartite parity, |λ|≤4 and mean square 2. The chord of log(1−λ²/d²) yields log det per cell ≥4g with g=log d + log(1−16/d²)/16. Antiperiodic temporal phases preserve these estimates.

Each face has Fourier coefficients exp(−c−A|n|). Bounding spatial weights by exp(−h), then integrating each temporal stack of spatial links conditional on time links, leaves a winding integer per column. Its absolute sum at period T is exp(−Tc)coth(TA/2). Thus F≥3(c+h)−2 log(d²+4)+3 log tanh(TA/2)/T. For the thermodynamic column use the earlier improved lower bound replacing the final term by c−h+log tanh(3A/2). It integrates disjoint spatial increment pairs after opening time and discarding the vanishing end costs.

For the opposite inequality retain the Haar-surviving closed currents around checkerboard cubes in three spatial directions at every time. Half a cube per site has disjoint faces. Each independent integer amplitude contributes exp(−6A|n|), giving F≤6c−4g+log tanh(3A)/2. All other pure-gauge Fourier contributions have nonnegative weights after replacing the determinant by its lower bound. This finite upper bound is looser than the earlier infinite-volume determinant estimate. The comparison uses it uniformly at both sizes.

**Walls and gravitational accounting.** At fixed links the ratio of new to old square determinants lies between its values at cos φ=±1. Integrating the positive measure therefore encloses F(.0668)−F(.10652) in [−5.652,−.163] per converted cell. The same bound scales by the fraction of converted faces for a prescribed subdomain. The Wilson sea can respond arbitrarily inside that bound. Additional mechanical wall energy is unknown. A global offset cancels here while gravitating in an absolute stress law. A mass-dependent offset changes the conversion cost itself. A single integration constant remains possible for conserved combined sources with supporting stress. It cannot correct an uncompensated wall force.

For an insertion x²→x²+ξR the derivative per face is 4 sinh A/[x√(4+x²)(cosh A−cos φ)]. At x=.0668 the induced shift of the bulk coefficient in the −M²R/2 convention is −12ξ times the face average. The purely quadratic inverse electric strength is 350.595 including the inherited sea correction. The moment involving this curvature derivative has its own suppression. A shared multiplicative correction to charge and gravity is an extra hypothesis. Even an exact measurement of that moment leaves ξ arbitrary, and the insertion supplies no curvature evolution law.

There is an independent check on integrating the scan. With y=x² the second derivative of −log Z is minus the mean sum of inverse squared eigenvalues of the varied rings minus the variance of the insertion. This follows by differentiating under the finite compact integral. Hence the endpoint mean slopes bracket the conversion secant, including for a fixed half-box converted continuously at its own y. A homogeneous endpoint derivative at the second mass is valid for a homogeneous conversion. Substituting it for the mixed half-box endpoint would require an additional measurement. Finite samples and poor winding coverage need separate errors.

The periodic test supplies temporal extent and spatial lattice spacing. Both could belong to a fundamental metric. Its absolute normalization differs from the continuum proper-time prescription above.
