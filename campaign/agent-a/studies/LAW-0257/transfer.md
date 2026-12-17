# What the trace can produce

[Forecast](forecast.log) · [Response](gravity.log) · [Sheet protocol](sheet-plan.md) · [Sheet code](sheet.py) · [Enclosures](sheet.log) · [Proofs](Cone.lean)

## Early gravity from spatial counts

Use x=mt_E, z=mI t_J, q and the [action](card.md) as specified. Initialize the test oscillator at the plateau equilibrium U′(q₀)+4dαA⁴=0 with velocity zero, d=G⁴/(Mm)², and the chosen field Cauchy data on the same slice. These are constructed probes. They are not propagated pivot data. Keep both coordinates throughout. Linearize about q₀ and the plateau, e=m/(A mI), ν²=U″+(B+4α²)4A⁴d. Freezing this coefficient during a large fractional change of source neglects a term proportional to that change times δq. Solve

    (∂z²−Δ)W = 4−Θ,     V = ∂z W,    W(0)=V(0)=0,
    δq = e² α A⁴ d W,     dq/dx = e α A⁴ d V.

This is the short-time massless kernel in z. For the homogeneous component the massive correction inserts cos(νe(z−s)) in V and sinc in the W integrand. The phase through 25 stays below 2.47×10⁻⁹. Comparing trapezoid Fourier integration against the direct evolved V tests sampling as well. Expansion, feedback and source evolution of ν are omitted. Only the order-six forecast enters [gravity.py](gravity.py). A repeated dimensionless preparation probes each action, without refitting to abundance. Shown are velocities at 25. The initial equilibrium matters even when the impulse is small.

| G (GeV), B | q₀ | X | Y |
|---|---:|---:|---:|
|1500, 0|−.05454|5.183e−14|4.452e−14|
|1500, 165407|−2.468e−6|2.452e−18|2.106e−18|
|1500, 330814|−1.234e−6|1.226e−18|1.053e−18|
|11, 0|−1.613e−10|1.818e−20|1.562e−20|

The mean V is a pressure integral plus the constant (4−E)z. One mean over [5,25] alone would lose the first five units and the radial phase. The identity for the entire interval is in Lean. At 25, the nonzero-mode derivative energy divided by the zero-mode derivative energy is 1.10 and 1.97 from [direct runs](windows.log). Equating this gradient energy to cold matter fails. The directly computed difference of vacuum radii in gravity.log uses a cancellation-resistant expression. It is a formal diagnostic smaller than the physical accuracy of the short-patch approximation.

## What can be bounded without inventing the rest of reheating?

For an expanding homogeneous continuation write R²=v²+2U, v=dq/dx, h=d ln a_E/dx, F=−αA⁴Θ_total G⁴/(Mm)². With canonical kinetic term and U≥0,

    R R′ = −3h v² + v F,       −3hR−|F| ≤ R′ ≤ |F|,
    max(0, R_i exp(−3ΔN) − ∫ exp(−3(N_f−N)) |F| dx) ≤ R_f ≤ R_i + ∫ |F| dx.

Lean verifies the differential inequalities for R>0. Integration uses continuity at zeros (or regularize R² by a positive constant). Use R_i from the table calculation, retaining the displaced initial value. For a late free, small-amplitude harmonic mode the energy per entropy is C R_f²/(2s_E), C=(Mm)². A moving trace minimum must be subtracted if still present. No data here bound the late force integral tightly. A conditional ceiling for an admissible class requiring cold energy ≤.1 of radiation at 5 MeV and subsequent entropy and cold-action conservation, A≈1 and gρ=gₛ, is 0 to 857213 targets on **each** branch. That broad outer bound does not show every intermediate value is attainable. It is a chosen screen, not a BBN inference.

The tighter [previous homogeneous rate scan](../LAW-0255/life/README.md) at 25 GeV gave 1.977–4.879×10¹⁰ targets for high fixed, .0733–12.78 for half and .00565–1.541 for full. [Low instantaneous](../LAW-0253/low/README.md) gave 1.0907, or 1.0853–1.0962 under pressure normalization stresses. Those histories use different initial pulses or impose immediate heating. They cannot be attached to this new pressure interval as predictions. No observed abundance calibrated these runs.

## New analytical limit from a localized wall

Test the identical trace coupling in a different kinematic regime. Can removing the field of a scaling wall supply the missing cold population? At leading order in weak gravity use the canonical field χ=Mq in flat space. Take a static planar wall of tension σ and negligible thickness on the Compton scale, with a survival weight u(t) decreasing from one to zero. Work per unit transverse area. No release law is selected. For each element of lost energy split equal null streams towards ±z. For the sheet T⁰⁰=−Tˣˣ=−Tʸʸ=σu δ(z), Tᶻᶻ=0. Outgoing null densities are −σu′(t−|z|)/2 on their respective half lines with signed normal flux. Their distributional divergences sum to −σu′δ(z) in energy and zero in momentum. Thus total four-momentum is conserved at source order and only the sheet carries trace. This is a continuum surface model. The vacuum bias energy, recoil, interaction with matter, gravitational backreaction on stress and a dynamical trigger are excluded.

The isolated static solution of (−∂z²+m²)χ=−Jδ(z) is −J exp(−m|z|)/(2m), J=3βσ/M. Start in this particular solution with no incident waves. This computes the additional response. It does not reset the cosmological zero mode. The surface term from linearizing αA⁴ would load the propagator by 3(B+4β²)σ/(2mM²) ≤1.007×10⁻⁷ in the static problem. The dynamical bound below uses just the leading weak-field coupling, with |q_sheet|≈1.24×10⁻¹³ and vacuum mass. It is not an error enclosure of the full nonlinear theory.

Each infinitesimal loss dμ=−du displaces the mode equilibrium by J dμ/ω², ω²=k²+m². Superpose the surviving free oscillations. The late energy and redshifted rest budget per area obey

    E/A = (J²/2) ∫ |∫exp(iωt)dμ|² dk/(2π ω²) ≤ J²/(4m),
    m N/A ≤ (J²/2) ∫ m dk/(2π ω³) = J²/(2πm).

The first integral follows from arctan(k/m), the second from k/√(k²+m²). Positivity and unit total mass bound the Fourier modulus by one. A sudden transition saturates both. A static extended nonnegative trace profile of identical total charge only reduces the bound by its normalized form factor squared. Exponential removal on time τ multiplies the energy by 1−mτ/√(1+m²τ²), by partial fractions. Lean checks the jump, rotation, convexity, flux and fraction algebra. Fourier analysis, particle interpretation and source assumptions are analytical. With β²=1/6 the energy fraction is at most 3σ/(8mM²)=7.603×10⁻¹⁴ rounded up and the rest fraction at most 4.840×10⁻¹⁴. No statistical assumption about the release time enters this inequality.

Apply it conditionally to well-separated incoherent patches annihilating rapidly relative to H⁻¹, total area from the [bias convention](bias/README.md), g=10.75, and conserved subsequent entropy. H/m≤8.1×10⁻¹¹. Convert wall energy per entropy using 3rT/4. The last column instead allows the whole wall plus half false-volume deposit, x=1.5r, to feed a generic stable cold channel.

| T (MeV) | maximum sheet rest / s (eV, rounded up) | maximum / observed target | cold fraction of whole deposit needed |
|---:|---:|---:|---:|
|3|1.467e−8|3.354e−8|9.62e−7|
|10|4.401e−9|1.006e−8|3.21e−6|
|30|1.467e−9|3.354e−9|9.62e−6|

For equally strong sheets the triangle inequality allows at most an N-fold enhancement over incoherent energy from N coherent contributors, still tiny for two. Reverse changes replace unit mass by total variation, so repeated reformation can evade the bound. Moving sources introduce k-dependent phases even before the release, and massive debris carries its own trace. A pre-existing coherent mode also adds interference. A full network or false-vacuum conversion is outside the exclusion. The static, monotone massless channel fails by a wide margin regardless of the release spectrum.
