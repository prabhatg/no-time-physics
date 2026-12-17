# The first return threatens the coherent reservoir

[Protocol](plan.md) · [Background and modes](motion.cpp) · [Scan](motion.log) · [Exploratory follow-up](follow.md) · [Current](current.py) · [Independent integrator](current.log) · [Lean](Mode.lean) · [Bounds](bound.py) · [Checks](bound.log)

**Independent physical challenge.** On the cold trajectory, the radial fluctuation exceeds the linearity screen before the first inner turn. The angular energy remains small up to the first return in the linear continuation. A calculation of perturbative absorption from a homogeneous pressureless reservoir therefore needs an independent explanation of how that reservoir forms. This does not exclude subsequent heating from fragments. Tachyonic growth in this family is established physics, see [Antusch, Nolde and Orani](https://arxiv.org/abs/1503.06075). Here the current at the turn diagnoses it at the specific PeV point without treating the motion as sinusoidal.

## A changing amplitude from the field equation

Use canonical Cartesian fields X,Y and the [fast-fall approximation](../../LAW-0260/burst/README.md) with G=1,555,850 GeV, M=2.435×10¹⁸ GeV, f²=M m_p. Put W=G²/f=1601.48 GeV, x=X/f on Y=0, τ=Wt and h=H/W in flat expanding FLRW. Neglect the small tilt and anomaly forces over this leg. With primes in τ, potential U=(1−x⁴)² in G⁴ units and g=3h+D, integrate

    x″=8x³(1−x⁴)−g x′,     E=x′²/2+U,     R′=D x′²−4hR,
    h²=f²(E+R)/(3M²),       (E+R)′=−h(3x′²+4R).

D is zero in the primary test. A stress adds constant drag D and tracks deposited radiation R, neglecting its fluctuations and noise. Initialize at x₀=.0001 with ln E≈−2g₀x₀³/3 from the incoming separatrix and R=0. Use 1+√E cos φ=x⁴, x′=−√(2E) sin φ. Then φ′=4√2 x³−g sin φ cos φ. The expanding solution retains its small energy loss through the turns. The outer-to-inner interval is 120.565/W. The formal pressure average there is near −.973, computed as ∫x′²dτ/Δτ−1 with E approximated by 1 to within 2×10⁻⁹. This brief interval spans only 4.32×10⁻⁸ in ln a.

## Which mode grows?

For κ=k/W and a₀=1, integrate each Cartesian mode B normalized to unit initial amplitude,

    B″+g B′+(κ²/a²−S)B=0,
    S_radial=8x²(3−7x⁴),     S_angular=8x²(1−x⁴).

Use incoming flat vacuum on the rescaled mode a^(3/2) exp(Dτ/2) B with derivative −iκ at launch. Treat perturbations as test fields. These modes start far inside the Hubble radius and the local wave operator has unit characteristic speed. No signal propagates by a tachyonic group-velocity prescription. The finite-band variance in units f² uses weight (Wκ/(2πf))² d ln κ times |B|². The positive angular kinetic plus gradient proxy in G⁴ uses the same weight times (|B′−x′B/x|²+(κ/a)²|B|²)/2. It includes vacuum fluctuations and gives no irreversible particle count. Both field coordinates are continuous and no new vacuum is inserted at a turn.

| Readout | rms δX/X | rms δY/X | Angular proxy |
|---|---:|---:|---:|
| First x=1 | .000337 | 1.00×10⁻⁶ | 2.20×10⁻¹² |
| Outer turn x=1.18921 | 1.95×10⁻⁷ | 9.26×10⁻⁷ | 2.25×10⁻¹² |
| Return through 1 | .000337 | 8.76×10⁻⁷ | 2.67×10⁻¹² |
| Inner turn x=.005426, linear extrapolation | **3.453** | .000346 | 3.73×10⁻¹² |

At the inner turn the radial peak per log interval is near κ=.0211 or 34 GeV. Removing κ below .01 still gives rms/X above 3. The [.003,.15] band alone reaches .1 at x=.014235, 34.9473/W after the outer turn. At m=√32 W the nominal width Γ₀=m³/(32πf²) gives Γ₀Δt≈7.06×10⁻¹¹ by this flag. This ratio compares scales only. The local dynamics during the fall differ from near-vacuum decay.

## Why the time-shift cancellation fails

For D=0, v=x′, w=x″ and radial B define the projected current

    I=a³(wB−vB′),     I′=a³(κ²/a²−3h′)vB.

A pure infinitesimal translation B=cv, B′=cw has vanishing I. At the turn v=0 even the local shift ambiguity disappears. There |B|/x=|I|/(8a³x⁴(1−x⁴)). The small turn radius amplifies a finite current.

In the incoming tail x≈−1/(2τ) with a shifted origin. Then S≈6/τ², giving the radial incoming solution proportional to (1−3i/(κτ)−3/(κτ)²) exp(−iκτ). For κ≪x≪1 it approaches −6v/κ² up to a phase. Taking that relation across the fast part of the passage estimates |I|≈6∫v² dτ=6·2^(3/4) Beta(3/4,3/2)=9.6721 on the full separatrix. This uses gradient suppression only during the impulse. The measured currents in the numerical model are 9.554 and 9.406 at .003 and .005. The approximation deteriorates to 6.312 at .02 and 1.141 at .04.

Conditionally, if |I|≥5 over [.005,.02], x≤.0055 and a³≤1.001 at the inner turn, integration of the variance gives

    rms/X ≥ W/(2πf) √((.02²−.005²)/2) · 5/(8·1.001·.0055⁴) > 1.575.

Arb certifies the constants at 160 and 256 bits. The continuous current hypothesis remains unproved. Lean checks the differential identity assuming product and difference laws, turn and shift algebra, energy and related implications. Z3 checks five algebraic exclusions and three witnesses, including a silent classical zero state. No interval trajectory or vacuum selection is claimed.

## Countermodels and scope

* Constant drag 10⁴ Γ₀ still gives .371 at the inner turn. At 10⁵ and 10⁶ Γ₀ the first inner ratios are .0684 and .0122 but the next x=1 samples reach 4.00 and .401. A much earlier seed, a varying rate, entropy feedback or a corrected potential could alter these results.
* In an equilibrium free Dirac gas with 12 states the thermal free-energy derivative with respect to mass squared is positive and decreases from T²/4. Thus the positive curvature for mass Q x³+ℓ f x is at most T²(30 Q²x⁴+24Qℓfx²+2ℓ²f²)/4 in x. For Q=60 and 1512 TeV, 0≤ℓ≤10⁻¹² and **each** bath below 639119 GeV (use the exact 106.75-degree ceiling), the summed bound divided by G⁴ S_radial stays below 1.13×10⁻⁵ on [.005,.015]. This cannot stabilize the negative local curvature by itself. Earlier thermal forces, extra bosons, gradients, scattering and loop matching are unrestricted by the bound.
* The coarse and fine log meshes with 300 and 1200 intervals on [.003,4] give inner ratios 3.459 and 3.453. A fourth-order commutator-free two-exponential update uses Gauss nodes and step caps x Δτ≈.01 to .0025. The fine angular zero mode tracks B=x/x₀ to .017% at the inner turn, the coarse error is 4.25%. With the pump removed the rms/f remains about 4.77×10⁻⁷. Halving x₀ reproduces the radial flag. An independently coded DOP853 solve with unscaled radial modes checks the integrated current and gives 3.45299 on [.003,.15].
* A large relative fluctuation invalidates the small-variation expansion of the **force** well before it establishes that most energy has left the homogeneous mode. The analysis stops short of predicting subsequent symmetry restoration, domains, fragmentation products, thermalization or dark matter. A nonlinear energy-conserving lattice test with the fermionic source is decisive. Dimensionless turn ratios use records, while τ, κ and mode preparation require background time and length calibration. A metric twin remains viable.
