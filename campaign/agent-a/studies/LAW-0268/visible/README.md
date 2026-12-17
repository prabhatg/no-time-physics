# Visible particles without a pre-existing bath

**Pressure alone misses an ignition test.** At the same scalar pressure ρ/3 a null wave has zero pair invariant mass. An incoherent isotropic gas has a nonzero empty-bath source. For a local color anomaly the initial event density is proportional to the Lorentz scalar TμνT^μν of the angular gas. Subsequent hard scattering off a visible seed could be fast. Pauli filling and enormous angular occupation prevent a dilute-rate extrapolation to a reheating temperature.

[Design](design.md) · [Extension](extension.md) · [Algebra and rates](visible.py) · [Results](visible.log). Run `bash replay.sh`. The scattering and stress arguments are analytical. SymPy checks polarizations and the fermion projection. Arb evaluates the formulas. Z3 checks the pressure bounds, a null rival and the polarization cancellation test. The kinetic closure below is an independent stress on a proposed end state. No lattice-to-particle identification is assumed.

## A tree source and its absence

Use GeV units, mσ=9059.32, p=mσ/2, G=1555848.307, f²=.938272 M, M=2.435×10¹⁸. Take energy density ρ=e G⁴ and angular energy fraction h near a settled r=f. Model a as a relativistic, random-phase gas with independent incident directions. For the numerical examples all have momentum p, nₐ=hρ/p and H²=ρ/(3M²). Use the [color normalization](../../LAW-0267/photon/README.md) −d a G G̃/4 with d=.06/(2πf). This αₛ stress does not resolve running. The [cold photon coupling](../../LAW-0267/gauge/README.md) gives time-dilated a→γγ width g²mₐ⁴/(64πp), only 1.72×10⁻⁷⁰ H at e=.5. Massless 1→2 kinematics cannot generate a hard noncollinear pair in vacuum.

For aa→gg in the local anomaly theory, take outgoing axes ±z, scattering plane xz, incoming energy E in the pair frame, s=4E² and angle cosine c. In units d²E²δᵃᵇ, the t- and u-channel polarization amplitudes for xx are (c−1)/2, −(c+1)/2. For yy they are −(c+3)/2, (c−3)/2. Mixed components vanish. The script contracts two Levi-Civita vertices explicitly. The summed square is 5d⁴s² and σ=5d⁴s/(32π), including the identical final pair. A scalar resonance coupling to G² shifts both parallel polarizations by the same complex amplitude. At least 2 out of 10 units of summed square survive minimization over that amplitude. Heavy fermion box operators need not be scalar in these polarizations. The bound is only within the named basis. In particular 2p is below the 30 TeV lightest new colored mass but it is not infinitesimal. A higher derivative term from one loop may compete with two anomaly insertions.

For any massless independent gas with angular-sector energy density u, flux j and stress P in the chosen frame, the product of relative speed and invariant mass is 2p₁p₂(1−n̂₁·n̂₂)². Integrating over the incident pair and dividing by two for identical initial particles yields

    events / (volume × time) = 5d⁴/(32π) [u² − 2|j|² + tr(P²)].

This is the initial spontaneous term with no gluons. In the rest frame positive P with trace u puts the bracket between 4u²/3 and 2u². Balanced antipodal beams reach the upper value. A single beam has |j|=u and tr(P²)=u². Testing individual cell stresses prior to averaging matters. For monochromatic isotropic incidence ⟨σv⟩=5d⁴p²/(12π). For e=.5, h=1 the initial fractional energy rate nₐ⟨σv⟩/H is 6.91×10⁻¹². The tensor controls *events*, not the energy per event for a broad spectrum. A coherent standing wave needs phase information beyond the kinetic stress.

## The winding doublet provides a second source

With m=1100 and y=m/f, the [linear L mass](../../LAW-0264/flavors.md) has phase exp(ia/f). For aa→L Lbar consider only the two tree exchange graphs and arbitrary scalar contact and radial amplitudes. Write β²=1−4m²/s and c the scattering cosine. The nonscalar part has coefficient y² times

    1/(t−m²)−1/(u−m²) = −4βc/[s(1−β²c²)]

multiplying J=ū slash(p₁) v. This follows by moving both pseudoscalar vertices through the numerator and using the external Dirac equations. The scalar spin vector B=ū v has norm squared 2sβ². Its spin inner product with J is 2msβc up to sign. Projecting J normal to B leaves norm squared s²(1−c²)/2. Hence the spin sum after any scalar interference is at least 8y⁴β²c²(1−c²) per component. Integrating the two components gives σ≥2y⁴β³/(15πs). Retain only the half of isotropic incoming pairs with s≥2p². Their relative speed is s/(2p²), hence

    ⟨σv⟩ ≥ y⁴(1−2m²/p²)^(3/2)/(30πp²).

At e=.5 and h=1 this implies ≥1.915×10⁻⁷ H at onset **in this tree kinetic model**. This bound survives unknown scalar-channel interference even near the radial pole. Direct production of two Q, D or U is closed. At any one time the eight L states below 2p can store at most 8(2p)³/(6π²), or 1.55×10⁻¹⁰ of the incident number. The vacuum floor would overfill this entire sphere in .000811 H⁻¹ without extraction, dilution or blocking. An L pair is electroweak matter, not necessarily visible heat. Its subsequent annihilation, decays and abundance cannot be inferred from this source. The neutral unsplit doublet problem remains.

## Why a small gluon seed matters

Use massless hard parton kinematics to test a candidate feedback loop. From [Graf and Steffen, Table I](https://arxiv.org/pdf/1008.4528#page=2), reversing and averaging the two incident gluon helicities for a g→q qbar gives σ=αₛd²/24 per Dirac quark flavor. For a q→g q restrict x=−t/s to [1/4,3/4]. The crossed coefficient integrates to σ=αₛd² C_F(2 ln 3−3/4)/8 with C_F=4/3. The same holds for antiquarks. No soft divergence is used here. Take six massless flavors, fixed color coupling and neglect threshold and medium effects. In an isotropic angular sea the mean relative speed is one. For gluon and total quark counts g,q, define A=nₐσ_ag and B=nₐσ_aq. At infinitesimal visible density the two-process kinetic model gives

    ġ=S−Ag+Bq,    q̇=2Ag,    growth=(√(A²+8AB)−A)/2.

S is twice the spontaneous pair rate. This system creates no energy for free. Each reaction consumes one more angular quantum, and the changing energy spectrum is absent from this linearization. At e=.5 and h=1 the two rates are 954 and 921 in H units. The growth eigenvalue is 932 H. At h=.01 it is 9.32 H. These are sensitivities of the specified parton model, not a forecast of the net energy flux. In cold vacuum asymptotic isolated colored particles are absent. Jets can hadronize before a second collision. A soft or low-energy target also invalidates six massless partons. Screening and inverse transfer can change the rates once color matter exists.

Already at h=1 the mean occupation lower bound in a ball of radius 2p is 5.15×10¹⁰ for angular quanta, and the free-wave rms a/f is .25. Molecular chaos, a fixed dispersion, a narrow two-body treatment and the dominance of the leading vertex are all substantive assumptions. A fixed final-state enhancement cannot be inserted into the forward direction alone. Reactions in a populated bath have reverse terms. The frequency-dependent radial spectral function, nonperturbative gauge dynamics and quantum occupancies are needed. Neither the small seed nor the large linear eigenvalue establishes reheating.

## A soft remnant becomes massive before the late radiation test

Assume instantaneous conversion of all except a fraction r of the original e=.5 density into an ideal visible bath of g states. Assume each surviving angular particle at that epoch has momentum p, decouples with conserved number and acquires the [cold pole](../../LAW-0266/cold/README.md) mₐ=3.72875 meV before becoming nonrelativistic. The no-remnant temperature scale is 537 TeV for g=106.75 or 467 TeV for g=187.25. Both are conditional and exceed the new color thresholds. A real equilibrium gas would alter strong running and the trace and need its own decoupling test. With visible temperature T=[30(1−r)ρ/(π²g)]^(1/4),

    Y=rρ/[p (2π²/45)gT³],    p_late/Tν=(p/T)(10.75/g)^(1/3).

At g=106.75, r=.01, the [relativistic entropy comparison](../../LAW-0267/angle/README.md) gives ΔNν=.02887 during nucleosynthesis. Yet p_late=mₐ already at Tν≈.949 eV. The remnant equation of state at a reference Tν=.18 eV is .0116. The common massless BBN plus CMB bound cannot simply be carried over. At late times mₐY/(.44 eV)=.00760 of the [reference dark matter density](../../LAW-0266/cmb/README.md). A residual fraction of .0019994 already reaches the previous .151% density target. This is a different momentum population with free streaming. Structure and entropy perturbations require a separate evolution. No old angle-only likelihood applies.

All rates use calibrated masses and expansion, and the momentum scale uses the spatial metric. Pair counts alone provide neither absolute time nor length. A metric reproducing the same record laws remains allowed.
