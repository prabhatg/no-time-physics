# A light clock that releases its own plateau

[Plan](plan.md) · [Numerical modes](model.py) · [Fits](model.log) · [Extension](followup.md) · [Averaging](average.py) · [Delay](average.log) · [Lean](Pivot.lean) · [Checks](check.py) · [Intervals](check.log)

A single rolling scalar can fit the pivot amplitude, tilt and nominal release count in a tuned tree model. **An energy bound prevents this same field from exciting the parent soft gauge band even over many returns**, subject to the stated current assumptions. This is a rival to the [light spectator](../../LAW-0250/light/README.md), which needed a separate trigger.

## Pivot and first fall

Keep [the Jordan gravity sector](../../LAW-0251/dynamics.md). Write A=G⁴, G=1500 GeV, H₀²=A/(3M²), u=H₀/m, m=5 meV. Put z=φ/a, with a a field scale. Use

    V=A F²,   F=1−a²(z+bz²/2+Cz⁴/4)/(2M²),    g=1+bz+Cz³.

Then −V_φ=3H₀²a Fg. The negative root of g is an unstable maximum. Start .2 in z above this root at the linear growing velocity. Use N=0 at z=0. During the extremely flat part, approximate H=H₀, F=1. The equations in e-folds are

    z′=p,    p′=3(g−p),
    D″+3D′+[(k/a_FLRW H₀)²−3g_z]D=0.

D is δφ divided by H₀/√(2k³), launched at physical momentum qH₀ with the massless de Sitter values 1−iq and −q² up to a common phase. Use q=120 and check 400 and 700. Read power (H₀/(2πa))² |D/p|² ten e-folds after horizon exit. At zero momentum p itself solves the fluctuation equation by differentiation, giving the common time shift. This assumes a single surviving adiabatic mode, suppressed mixing with gravity and no independent later clock or gauge noise. No full two-field perturbation transfer is claimed.

For the fall switch independent variable to ln(1+z) at the pivot and integrate the full homogeneous equations. In H₀ time, p=ż, ṗ=3(Fg−hp), h=H/H₀, K=(ap/M)²/6. With Y=R/(3m²) the other equations are

    Ÿ+3hẎ+Y/u²=4F²−2K,
    (1+Y)h²+hẎ=F²+K+Y²/(4u²).

Use the expanding solution with the plateau values Y=4u², Ẏ=0 throughout the early approximation. Continue without resetting either field at the minimum. The pivot reference k=.05 Mpc⁻¹ gives N_rad=ln[(H₀/k)(T₀/T_rad)(3.91/106.75)^(1/3)]≈26.076 assuming instantaneous radiation, T_rad⁴=30A/(106.75π²), T₀=.234865 meV. This is an assumed target for the first fall. The failed heat model cannot realize this matching.

Fit a,b,C to power 2.10×10⁻⁹, tilt .965 and N_rad using [Planck](https://arxiv.org/abs/1807.06211) as benchmark. The result is 1.88772 eV, .0174898 and .0000870408, with running .00109 and conditional tensor ratio 4.43×10⁻⁵⁴. Preparation and step stresses change tilt by under .000005. At ln(k/k*)=−6 power is 5.25% above the fitted power law. No sky likelihood was evaluated. Halving or doubling C moves the fall to 31.63 or 21.43 e-folds. Curvature mass at the positive minimum is 10.78 GeV.

The quartic magnitude near the pivot in λφ⁴/4 units is 3H₀²(C/a²−b²/(4M²))≈2.09×10⁻¹¹. The hard-cutoff sensitivity 3|λ|Λ²/(16π²) equals the pivot curvature magnitude at just Λ≈194 eV, and exceeds it by about 6×10¹⁹ at Λ=G. This is a Wilsonian stress without protection, not a measured threshold correction.

## Geometric delay

At F=0 nearly all energy is kinetic, but acceleration in H₀² units Y/(2u²)−h² is still +1. The scalaron lags. In the averaged continuation approximate V/A by (1−y⁴)² with y=φ/φ_min. For energy fraction e<1 write y⁴=1−√e cos θ. Time weight on 0≤θ≤π is proportional to (1−√e cos θ)^(-3/4), so K is the weighted mean of e sin²θ. Propagate de/dN=−6K with the corresponding averaged trace 4e−6K. The period diverges at the separatrix. We stress the matching uncertainty with 1−e between 10⁻⁶ and 10⁻¹⁰, using plateau Y,Ẏ up to tiny errors. First loss of acceleration follows about .200 e-folds later at e≈.682. This is approximate averaging, without fragmentation or gauge transfer.

## Why rapid repeated motion need not help

For a homogeneous roll use physical fields and spatial RMS, summed over both gauge species. Let X exchange the species, χ=φ/f. Write P=E−χ XB. Maxwell evolution cancels χ̇ from Ṗ. In one signed eigenmode with physical curl eigenvalue k and the exchange sign absorbed into χ,

    Ḃ=k(P+χB),   Ṗ=−kB−J−χk(P+χB).

Here B has the signed mode convention of the parent. Expansion adds −2H to field rates. The shifted field energy derivative plus actual material work EJ has terms kχ(B²−P²)−kχ²PB+χBJ. Orthogonal rotation back gives the current remainder χ〈XB·J〉 with appropriate orientation. For physical support |k|≤p_max the curl terms are bounded by p_max(2d+d²) times shifted energy with |χ|≤d. This step allows arbitrary reversals. Positive matter energy ≤1.000001 A and the polynomial potential imply |φ|≤1.5×10⁶ GeV. Arb checks both walls and outward monotonicity over the central parameter box.

Let Z contain shifted fields, all massive carrier energy, Drude drift and half the terminal Drude heat. Require no other input, nonnegative dilution and passive work balances. Consider either or both channels, without double counting.

* Arbitrary massive transport obeying |J|≤.3 n and 100 GeV n≤local carrier energy gives a remainder ≤d K_B .3 √(2Z) Z/(100 GeV) if peak magnetic magnitude is ≤K_B times RMS. This permits severe concentration up to K_B=10¹². On a torus a finite Fourier basis of at most 10²⁴ wavevectors suffices by Cauchy. Virtual polarization currents need separate control.
* For J=Ωc, ċ+(2H+ν)c=ΩE with terminal heat rate νc², complete the square against the remaining νc²/2. The bound is d² sup(Ω²/ν) Z even for evolving coefficients if the drift energy balance holds. Require Ω=0 wherever ν=0. No return of terminal heat.

Until a first hit Z=10⁻⁴⁸ A use this value in the square root. For p_max=150m, f/M≥.0025, Ω²/ν≤10⁴ GeV and duration 5200/m the three growth exponents sum to less than .635. The shift and its inverse change field energies by at most (1+d)²<2. A seed ≤10⁻⁵⁰ A therefore has Z initially below 2×10⁻⁵⁰ A, grows by less than two and never reaches the test surface. Actual received density stays below 10⁻⁴⁸ A. Using the 170 GeV benchmark directly in the square root gives a useless exponent. This small-seed argument is essential.

Hard modes near the new pole, incoming radiation, thermal noise, other interactions and unpriced carrier production evade these hypotheses. With f/M=10⁻¹⁰ the soft bound alone loses force, even though d≈.00616 remains below unity, correcting an initial failed d>1 control. These tests exclude one transfer route without demonstrating reheating by another.

Metric time, pivot wavenumber and field calibration are supplied. A crossing labels an event. Absolute duration and length do not follow from order records. An equivalent fundamental metric remains possible.

Run bash replay.sh or bash replay.sh --skip-lean. Ten Lean identities cover the roll, action drift, shifted power and scalar inequalities. Z3 checks four exclusions and three witnesses. Arb uses 128 and 192 bits for parameter boxes and exponent bounds. The continuum reduction is analytical and trajectories are numerical.
