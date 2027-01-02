# Independent laboratory falsifier

Use c=299792458 m/s, h=6.62607015×10⁻³⁴ J s, G=6.67430×10⁻¹¹ SI and the acoustic calibration. The [calculation](lab.py) and [independent evaluator](poisson_clock.py) agree.

$$
ρ_* = 3v H_{100}^2 c^2/(8πG)=5.9621\times10^{-10}\ {\rm J/m^3},\quad
E_*=[ρ_*(ℏc)^3]^{1/4}=2.31239\ {\rm meV}.
$$

Therefore τ*=ℏ/E*=2.84645×10⁻¹³ s and ℓ*=85.33 μm. These units use the supplied time and length standards. Changing ωm across the frozen interval moves the leading rate by less than .5%.

For a probe gap ℏω and Poisson mean T/τ*, the off-diagonal element acquires the factor

$$
\mathbb E e^{-iNθ}=\exp[(T/τ_*)(e^{-iθ}-1)],\qquad
θ=ωτ_*,\quad γ=(1-\cos θ)/τ_*.
$$

This is [Milburn-type intrinsic decoherence](https://doi.org/10.1103/PhysRevA.44.5401). The proposal ties the step to cosmology. The channel is a mixture of energy-preserving unitaries and keeps populations fixed. The measured angular frequency would be sin θ/τ*. For a measured carrier Ω every possible phase alias obeys γ≥Ω²τ*/2 by 2(1−cos θ)≥sin²θ. Reinterpreting the nominal frequency as measured instead of bare cannot rescue the model. At 12.642821 GHz the bare and effective carriers differ by about 1.08 MHz. We use the visibility test to avoid presuming separate knowledge of the bare gap.

**Two-ion test.** [Olmschenk et al., Fig. 8](https://iontrap.duke.edu/files/2025/03/PRA_76_052314_Olmschenk_YbQubit.pdf) prepared two trapped ytterbium-171 ions, applied microwave π/2 pulses, an echo and a final pulse with randomized phase, then measured parity as the extra delay was scanned. The normalized parity amplitude loses a factor exp[−T(γ₁+γ₂)] for independent clocks. Echo changes the phase sign in one half. The real decay exponents still add for independent increments.

At equal nominal frequencies the pair e-fold time is **.55676 ns**. The predicted ln visibility ratio after .8 s is −1.43689×10⁹. Including the roughly 2.43 kHz difference changes the lifetime by less than a part per million. The paper shows fringes at .8 s and reports a Gaussian fit time 2.5±.3 s. Its central fitted ratio exp[−(.8/2.5)²]≈.903 is a descriptive comparison. There is no likelihood fit to raw counts here. Detector inefficiency or extra conventional noise can only further attenuate genuine fringes in the independent channel. This relies on calibrated readout without a spurious delay-dependent parity signal.

**Long memory control.** [Wang et al., Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7801401/) followed the same ground hyperfine clock transition with dynamical decoupling up to 960 s. The exponential fit to the four superpositions gives 5500±670 s, hence fitted relative contrast .840 at 960 s. The independent model predicts log contrast about −8.62×10¹¹ for a single probe against a quiet reference. Do not count tomography of this device or the fit time as further independent observations.

**What survives.** With a common Poisson stream of rate (1−p)/τ* plus independent streams p/τ* per probe, each marginal and the background energy remain fixed. Pair decay becomes

$$
Γ=p(γ_1+γ_2)+(1-p)[1-\cos(θ_1-θ_2)]/τ_*.
$$

The common contribution to the exponent at .8 s for p=0 is only .00002654. To preserve even 10% at .8 s needs p≤1.61×10⁻⁹ at nominal bare frequencies, a sensitivity scale rather than a measured bound. With completely private ticks and measured frequency, the same target would need τ≤4.56×10⁻²² s. Conventional timed evolution with technical magnetic dephasing also permits the observed echo. A common tick mechanism would need a causal account of correlations between sites. Neither shared ticks nor a different clock energy fixes the fluid or the distance failure.

**Prospective design.** Use 1,000 independent parity shots in each of two orthogonal quadratures with randomized analysis sign, calibrated zero offsets, no postselection, an interleaved T=0 control, blank and detuned trials, and a deliberately varied frequency difference. Under a fully dephased null every plus count K is binomial with p=.5. Reject for |K−500|≥45 in either axis. Exact family size .009700. For a measured parity amplitude of .20, one absolute axis mean is at least .20/√2. Even on just that axis power is ≥.9527. The single-ion populations and oscillator leakage must be checked. The amplitude is after detection and includes the separable-state ceiling of .5. No experimental power is inferred from the published Gaussian fit. This design separates independent loss from surviving coherence. It would not distinguish a common process from an ordinary stable reference at zero splitting.

**Sector controls.** A free tick commutes with every conserved charge of the assigned Hamiltonian. A singlet record cannot absorb a changed color triality. For any two nuclear levels with splitting δE the proposed intrinsic rate is [1−cos(δE/E*)]/τ*, vanishing at degeneracy and tending to δE²/(2ℏE*) for small gaps. Common magnetic noise, spontaneous transitions, drive fields and population loss must be separately controlled. No nuclear Hamiltonian, coupling or gauge group has been derived. Microwave preparation, external work, trap supports that take recoil, cooling and fluorescence photons belong to the apparatus. The ticks themselves add no population, radiated charge or source of drive power. The fail test is during free evolution.

For the regular cubic control of [0510](../LAW-0510/README.md), a common inertia M with positive stiffnesses K₁,K₂ gives (χ₁/χ₂)(ω₁²/ω₂²)=(K₂/K₁)(K₁/K₂)=1. The altered-stiffness comparator gave 1.18478. This uses the bare eigenfrequencies. Applying the clock map to measured carriers would add a ratio of squared sinc factors. It does not change the static inverse-stiffness identity.
