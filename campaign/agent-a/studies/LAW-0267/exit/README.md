# Zero burst can pass the expansion test. The daughters need somewhere to go.

**A prompt transfer near 98% is conditional on a slow subsequent width.** With zero prompt transfer, cold dust decaying at Γ=2H₀ into radiation passes the expansion gate. But for collisionless massless pairs emitted at m/2 the same gate requires **N times the largest occupation above 4.24×10¹⁰** for any release history. This rules out a dilute few-species realization. Bose amplification can lift the occupation bound, but the simplest swept-band calculation breaks down at the required high gains.

[Design](design.md) · [Expansion](challenge.py) · [Results](challenge.log) · [Capacity](capacity.py) · [Enclosures](capacity.log) · [Extension](extension.md) · [Gain](gain.py) · [Sweep](gain.log). Run `bash replay.sh`. Analytical arguments and Arb bounds apply to reduced models. Fitted rates and trajectories below are numerical.

## A bound independent of the width

Take the [lighter calibration](../../LAW-0266/fall/README.md), G=1555848.307 GeV, m=9059.32 GeV, M=2.435×10¹⁸ GeV, f²=.938272 M in GeV units. Use a=1 at first arrival, ρ=G⁴, H₀=G²/(√3 M). Ignore its tiny initial density offset and angular work. Start with dust U and no radiation R. Stop at ρ_f=10⁻⁸ G⁴. The expansion delay s=ln(a_f/100) should equal 33.0203971−32.9329557=.0874414 within .1 in the [inherited mapping](../../LAW-0266/heat/README.md). This takes later entropy conversion as fixed.

Let dL=−d(a³U/G⁴)≥0. For radiation redshifting as a⁻⁴, energy conservation implies

    S = exp(4s) = a_f(1−L_f) + ∫ a dL.

Every earlier release costs less expansion. Take a cold two-body decay, p*=m/2, and N independent massless degrees of freedom, each with occupation at most F in every momentum cell. No rescattering, reabsorption or subsequent source injecting harder daughters. The shell k=a p* carries comoving energy a dL in G⁴ units. Its capacity N F k³ dk/(2π² G⁴) gives

    dL ≤ K a² da,   K=N F/C,   C=32π²(G/m)⁴≈2.74749×10¹¹.
    B−S ≤ ∫₁ᴮ(B−a) dL ≤ K (B⁴/12−B/3+1/4),    1<B<a_f.

This uses the positive part of the early-release advantage. Saturating earliest shells first achieves the envelope when B is the last release scale and all dust is spent. Since a_f≥100, test B=2.75 at s≤.1874414 or B=1.75 at the center. [Arb](capacity.log) yields NF≥4.24592×10¹⁰ or NF≥2.03048×10¹¹ respectively. These bounds allow arbitrarily rapid changes of rate. Even a delta-function burst needs momentum space.

For arbitrary emission momenta p≤p*, assign each outgoing packet comoving energy dS and x=k/p*. Its release a≥max(1,x) implies B dL−dS≤[B/max(1,x)−1]dS. Integrate the positive part with dS≤K x³ dx. Add (B−1)/4 to the denominator above. The gate still requires NF≥3.83647×10¹⁰. Pauli saturation means F≤1 per fermion state. A hot cascade with momenta above p*, non-dust pressure, pre-existing radiation or radial coherence invalidating the decay kinematics can escape.

## A rival with zero prompt conversion

For reservoir redshift d=3(1+w_U) and final-fluid redshift α=4−ξ≥d, assume loss ΓU, with constant Γ=qH₀. H²=(U+R)/(3M²). Put b=α−d, x=Γt, n=ln a and T=a^α(U+R)/G⁴. The independent variables here use elapsed proper time. Then

    U/G⁴ = exp(−dn−x),    dn/dx = √T exp(−αn/2)/q,
    dT/dx = b exp(bn−x) dn/dx,    s = ln T_f/α + ln(10⁸)(1/α−1/4).

Equivalently T_f is the expectation of a(min(X,x_f))ᵇ with X unit exponential. Since d≤−d lnρ/dn≤α,

    (1+αx/(2q))^(2/α) ≤ a(x) ≤ (1+dx/(2q))^(2/d).

In the certified dust cases x_f≥9999q/2>24. Use 1024 bins with exact exponential weights through x=24. For the tail, bound the scale between the lower envelope at 24 and 10^(8/d). Numerical integration uses DOP853 with the endpoint event or x=56, after which the missing expectation is bounded by exp(−56)10^(8b/d). At q=2, ξ=0 the proven delay bracket is .07952–.08994. At q=.25 it is .25127–.30910. At q=4 both ξ=0 and .03 pass. Repeating the central roots with tighter tolerance moves the delay by less than 10⁻⁹.

| d | ξ | Minimum q at upper delay tolerance, numerical | Central q | Central Nλ² |
|---:|---:|---:|---:|---:|
| 3 | 0 | .60317 | 1.94376 | 344.63 |
| 3 | .01 | .66414 | 2.32490 | 412.21 |
| 3 | .03 | .81918 | 3.62919 | 643.47 |
| 3.5 | 0 | .09457 | .56002 | 99.29 |

The monotonicity follows in y=ln(G⁴/ρ), with u=U/ρ, D=α−bu. Then du/dy=u[1−(d+q exp(y/2))/D]. Increasing q lowers u by ODE comparison, hence lowers dn/dy=1/D. At d=3.9 the inherited q=.00564 already passes all three ξ tests. At d=α the release rate is invisible to the background. These are stresses on the pressure assumption. A coherent large-amplitude field need not behave like dust.

At the central dust, ξ=0 root, ∂s/∂ln q≈−.06418. Take a local angular slope ∂ln q/∂θ=0,10,30 or 100 with the same mean q. Using the [inherited three wavenumbers](../../LAW-0266/fall/stage.log), add δs to δN with the recorded covariance. The powers in 10⁻⁹ units are 2.10255, 2.10373, 2.11759 and 2.28691. The last fails the 1% gate. The radial kinetic model itself is phase blind. The slope is a rival interaction. The central q is a fitted rate.

## Why a cold width can fail

For N real daughters with kinetic term I²(∂χ)²/2, I=exp[λ(z−1)/2], the cold trilinear is λσ(∂χ)²/f. The identical-particle width is Γ=Nλ²m³/(32π f²). Each new comoving shell receives 2ΓU dt/(Nm) daughters per unit physical volume and species over d ln k=Hdt. Dividing by its phase space gives

    h=32π² ΓU/(Nm⁴H)=π λ² U/(m H f²).

At the central dust root h_initial=5.34×10¹¹/N. A vacuum-width treatment needs h small or fast extraction. Even N=10¹² gives .534. At N=10¹⁴ the initial occupation is .00534, but there is no visible plasma in this model. If equilibrated among those N alone at G⁴ the temperature would be about 650 GeV. At the final density it would be about 6.5 GeV. A change in entropy degrees of freedom alters the mapping used to calibrate q. Conversely a 100-state bath at the initial energy has temperature near 650 TeV, above m/2. Thermal masses, inverse reactions and statistics need computation. The log lists M/√N as a dimensional gravity stress only.

## Swept Bose gain with depletion

In an ideal small-amplitude harmonic regime write σ=Σ cos mt, U=m²Σ²/2. The canonical daughter frequency squared locally is p²−Ï/I≈p²+λm²Σ cos(mt)/f, neglecting slow expansion except for momentum drift. Rotating-wave reduction near p=m/2 has coupling γ=λmΣ/(2f), sweep D=mH/2 and detuning coordinate y=√D(t−t*). With c=γ/√D, choose phases so

    A′=iyA+cB,    B′=cA−iyB,    |A|²−|B|²=1.

For vacuum incidence the outgoing occupation is exp(πc²)−1=exp(h)−1. Indeed A″=(i+c²−y²)A. Use the incoming Weber solution U(−1/2+ic²/2,−√2 exp(−iπ/4)y). The minus branch of [DLMF 12.2.19](https://dlmf.nist.gov/12.2.E19) gives the outgoing A amplitude factor of modulus exp(πc²/2). Incoming and outgoing leading power factors have equal modulus. Norm conservation gives the stated occupation. See also [quantum curve crossing](https://arxiv.org/abs/cond-mat/0108372). Numerical sweeps from −48 to +48 with adiabatic boundary projection agree within 6×10⁻⁶ fractionally for h=.1,1,4.

Replace Γ by Γ[exp(h)−1]/h in both fluid equations with h=h_initial u exp(−y_density/2). This includes mean depletion and stimulated growth from one sweep. The [scan](gain.log) adjusts q at fixed initial exponent, treating N continuously. For h_initial=4 it needs q=.78928 and N≈5.42×10¹⁰. A drift diagnostic is (3+Γ_eff/H)√(2H/m) max(1,√(h/π)) max(1,h) at launch, estimating the sensitivity of the exponent during one band crossing. It is .00069 at 4, .85 at 12, and 37.7 at 16. Large-gain fitted rows are invalid extrapolations. A trial solver step overflowed there before an initial step limited by the amplified width was imposed.

Even small drift does not guarantee a harmonic background. At G⁴ the harmonic amplitude would be about .25f, and the exact radial turning point can sample the plateau. Coherent returns, fragmentation, bath production, extra operators and backreaction within a crossing need independent control. No self-consistent visible reheating solution follows. A measured expansion ratio alone does not identify a decay time. Momentum cells require a volume and momentum calibration. A fundamental metric reproducing the same records remains allowed.
