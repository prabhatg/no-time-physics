# The calibrated exit faces two different failures

[Pivot fit](primordial/README.md) · [Thermal stress](impulse.md) · [Solver](impulse.py) · [Results](impulse.log) · [Checks](check.log)

## Slow source, tiny field excursion

The old hilltop fails the spectral tilt. Its large field excursion enabled the earlier soft-mode instability. The [single-clock alternative](primordial/README.md) fits three inputs with three shape parameters. Its displacement stays below 1.5×10⁶ GeV even through returns. With f/M≥.0025, the shift E→E−(φ/f)XB removes the rapid derivative of φ from the Maxwell equations at a cost of at most 2.465×10⁻¹⁰ in the coefficient. The resulting bound covers arbitrary returns for physical support ≤150m through 5200/m. With the specified passive current hypotheses and seed ≤10⁻⁵⁰ A₀, the received energy remains below 10⁻⁴⁸ A₀. It cannot heat the plasma through either QCD or the electroweak crossover.

The massive-current estimate there excludes birth polarization. For the local scalar rate in [dynamics](dynamics.md) one can also control that term if **both** electric and magnetic peak/RMS ratios are ≤10¹². Until the bootstrap surface, |E|≤(1+|φ/f|)10¹²√(2×10⁻⁴⁸ A₀)<3.19×10⁻⁶ GeV². At g=.3, M_c≥100 GeV the exponent πM_c²/(g|E|)>3×10¹⁰. Even taking the unsuppressed scalar magnetic factor bound one, each polarization magnitude obeys

    |J_pol| ≤ g² M_c |E| exp[−πM_c²/(g|E|)]/(4π³).

The mass times exponential is decreasing here. The added logarithmic growth rate from the two terms |φ/f|〈XB·J_pol〉 is bounded by |φ/f|(1+|φ/f|) g² 100 exp(−3×10¹⁰)/(4π³) in GeV by Cauchy. Its integral is below 10⁻¹⁰ even using exp(−x)≤2/x². This closes the same bootstrap for this extra birth law. It is not a bound on all vacuum polarization.

At the fitted 10.78 GeV minimum pole, the vacuum two-vector perturbative width for the given dimension-five couplings is 2 m_φ³/(64πf²), at most 3.37×10⁻³¹ GeV. This converts less than 3.50×10⁻¹⁶ in 5200/m under isolated exponential decay. Hard resonant production, fragmentation or a new matter interaction would need separate tests.

## What if another channel is arbitrarily fast?

A rapid loss of trace leaves a displaced curvature oscillator. The following analytical control assumes constant relativistic degrees of freedom after the transfer and no later entropy source. Write x=mt, h=H/m, Y=R/(3m²), v=Y′, u²=A₀/(3M²m²), Y₀=4u²≈.04554. Start at Y₀,v=0, the plateau limit. Allow **any** expanding release with |Y″+3hY′+Y|≤Y₀ lasting at most .1 in x, followed by traceless radiation of density b≤u² in 3M²m² units. No other curvature kick or incoming free mode.

1. For r=√(Y²+v²), r′≤Y₀ so r≤1.1Y₀. An integrating factor gives v≥−2.1Y₀ x and Y≥.9895Y₀ at release. Set N=0 there.
2. Later r is nonincreasing and b=b₀ exp(−4N). The Jordan constraint (1+Y)h²+hv=b+Y²/4 implies h<.19 and h≤2√b+2r. The kinematic equation h′=Y/2−2h² gives the exact identity

       Z=Y²+v²+3hYv−Y³/2,
       Z′+3hZ=−6h²Yv−3hY³/2.

3. Thus .67r²≤Z≤1.33r² and |d ln(Z exp(3N))/dN|≤(3h+1.5r)/.67<1. It follows r≤1.42×.051 exp(−N). Substitution back into the logarithmic bound gives a total drift integral ≤[3√.012+7.5×1.42×.051]/.67<1.302 over the entire future. This also guarantees an asymptotic comoving action. No assumption of radiation domination is needed.
4. As h,r→0 the cold energy proxy tends in relative terms to 3M²m² Z/4. At g*=106.75 the release entropy density is at most 4A₀/(3T_max), T_max=(30A₀/(106.75π²))^(1/4). Combining the lower bound on Z exp(3N) with this upper entropy gives **more than 8.59×10⁹ times the .4374643 eV cold target** in this idealization. The algebra and numerical constants have Lean, Z3 and Arb checks. The differential inequalities are analytical.

## Realistic trace stress

Separately, grant instantaneous conversion at the first fall into an equilibrium bath with b=u² and no hidden energy. Use the limiting plateau values continuously for Y,v. The rapid release is a test input, not a solution of the carrier model. Propagate the pressure trace with the [previous matched EOS](../LAW-0251/tilt/README.md), central and two correlated variations. DOP853 continues through x≈540456 at 1 GeV. The signed action estimator uses Y−Fₜ in the displacement and the full v. At high temperatures this is only a diagnostic.

The temperature jumps to 619.17 GeV centrally. No resolved upward thermal passage exists in this limit. The central cold/plasma proxy is .167 near 170 GeV and 27.98 at 1 GeV. The cold yield at 1 GeV is **4.88015×10¹⁰** times target, with 4.866–4.895×10¹⁰ over the pressure stress. Halving step .20 to .10 changes the central result by less than 2×10⁻⁸ relatively. Below 1 GeV carry constant cold action per entropy through the QCD equation of state. At 155 MeV and 5 MeV cold/plasma is about 172 and 5693. No BBN network was run. Unlike the earlier weak-relief calculation, cold domination invalidates the previous small-fraction drift estimate. The low-temperature continuation is indicative. The failure is already severe by 1 GeV.

This argument rules against instant radiation at fixed pole and preparation. Delayed trace evolution, a different initial state, decays of the curvature mode, later entropy or changing the gravity action remain possible. No viable abundance or baryogenesis prediction follows.
