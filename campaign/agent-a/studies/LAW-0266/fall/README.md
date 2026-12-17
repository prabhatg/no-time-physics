# A single matched lighter example through first arrival

[Equations and modes](bridge.py) · [Angular model](cone.py) · [First arrival](bridge.log) · [Uniform density](stage.log) · [Energy transfer](../heat/README.md) · [Production test](../production.md)

**Numerical, exploratory.** Repeat the [parent launch](../../LAW-0265/dynamics.md) with one D and two U at 100 TeV, two Q at 30 TeV and L at 1.10 TeV, all linear. Four light and three heavy chiral masses give 4p+3 asin(.3 sin p)=θ on the local branch. Use their mass-weighted mean cosine g, slope ratio d=.000413516105 and taper the energy by (1−z)². Use the fitted cosmological scales from [matching](../matching.md), cold angular term χ z²(1−cos θ) and

    W=−D ζ(1−z)[2+ζ(1−z)]−C z² ln z,
    U=(G⁴+T/2)[1−qz−(1−q)z²]²+T(z²−1)/2,
    T=C−2Dζ,    D=125² 246²/8,    ζ=√(1+E/D)−1.

Thus W(1)=0 and U′(1)+W′(1)=0. The T term is an independent radial adjustment. The total inflationary energy at zero differs from G⁴ by −E. The small q is set by the fitted curvature, including the portal and prefactor 1+T/(2G⁴). This profile shifts the radial squared mass by about −4C/f² relative to the same q, negligible compared to (9059 GeV)². The pole comparison separately holds the heavy mass fixed. No symmetry enforces the fitted subtraction. Setting scale=0 removes only C. As in the parent, use the early Cartesian small-field approximation and restore the full potential for the fall in log radius. Extrapolation of the chiral envelope outside its light-quark regime is a model choice. The cutoff switch is a sensitivity test. This is an adiabatic vacuum model even where nonlocal effects could matter.

The scale=1 uncut history gives N=32.932956, angle 1.5641040, rms angle 2.158×10⁻⁶, power 2.10255×10⁻⁹ and tilt .965265 on first arrival. The decoupled vacuum modes start at k/aH=130 or 350. Centered differences transport the final energy density, expansion and angle from the same initial fluctuations. Start and step variations are in the logs. These are inherited calibration checks.

Apply the same end surface, expansion target, rate proxies and six fluid models as in [heat](../heat/README.md), replacing its arrival data. At rate Γ₀ and ξ=.01, the new central prompt fraction is .978095. The six central values span .954746–.984612, conditional on the inherited expansion conversion. A phase-blind burst preserves the quoted power within the density approximation. At Γ₀ and ξ=0 the extra modulation coefficient 20 gives 2.276×10⁻⁹ while 2 gives 2.105×10⁻⁹. These histories conserve local energy in the fluid prescription. The efficiency and modulation are supplied. The free fermion test rules out one simple source of this efficiency. No claim of late angle survival, fitted relic abundance, unsplit doublet viability or a complete primordial spectrum follows.
