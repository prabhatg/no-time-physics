# A pulse test of the massive excitation

**A single frequency transfers between momenta much better than a single damped oscillator predicts the later signal.** The distinction matters for using a particle count as a gravity source.

[Design](../plan.md) · [Source](tangent.cpp) · [Runs](probe.py) · [Fits](stats.log) · [Transfer](../compare.log) · [Width controls](../width/README.md)

## Preparation and instrument

Rebuild the half-density fields of [LAW-0270](../../LAW-0270/waves/README.md) with the same integration, coordinates, seeds and cutoff. Start independent 64/m local probes at mt=640, 1600 or 4800. The physical spacing at each start is kept fixed. The fractional expansion HᵢΔt is under 3×10⁻⁹ during a probe. This is a calibrated flat-patch experiment. Long-time gravitational feedback is outside it.

Let u=(x,y), r=|u|, b=r², F(b)=b(1−b²)/4. The Cartesian force is Δu+Fu. Apply the derivative to an independent tangent z at every kick

    z″=Δz+Fz+(1−3b²)u(u·z)/2.

Start z=0 and z′=(u/r)h with h=1 or √2 cos(2πℓj/N) along one axis. This impulse conserves the global phase charge. The infinitesimal source can exchange energy and momentum. Measure G=mean[h(u·z)/r]. The impulse gives G(0)=0 and G′(0)=1. The Hessian is symmetric, so the linearized split has the canonical symplectic normalization. This is classical response, not a measurement of a quantum commutator. The tangent norm transverse to u is a mixing diagnostic and need not equal a fraction of energy. Vacuum response is sin(ωt)/ω. The two controls have relative errors .000119 and .000242. Centered finite differences at 10⁻⁵ and half amplitude give relative tangent errors 6.12×10⁻⁹ and 1.53×10⁻⁹. Halving the integration step changes the base moving response by .000223.

Each .par has N, mL and ℓ. Each .trace gives elapsed mt, G, G′, background radius-minus-one and velocity projections, mean squared transverse and radial tangent components, phase charge and mean h². Hold all points after 32 out of the fit to Z exp(−γt) sin(ωt)/ω. Z is the amplitude coefficient of this fit. A finite record cannot determine the isolated spectral residue or continuum weight uniquely.

## Which information transfers?

At the fine 640 start the rest fit gives ω=.95844 and predicts moving ω=1.12301 by unit-speed dispersion. The fit to the moving channel gives 1.12413, yet its held-out waveform error is 73.3%. In the late run at k=.58527 that error drops to 11.73%. Only two of the original twelve medium cases pass all three frozen tests. An additional first moving shell requested by B passes narrowly at 9.70%. The vacuum mode passes in both channels. See the full [table](stats.log), including changes of seed and volume. All frequencies and rates are in radial mass units.

For a second test, hold fixed the parent's radial energy weights and replace the squared bare mass by the rest-fit ω². For a freely moving massive gas with radiation elsewhere the trace ratio is ΣRᵢ ω²/(kᵢ²+ω²). The [held-out calculation](../compare.py) uses pressure on 32–64. At fine starts 640, 1600, 4800 the measured traces are .20411, .17631 and .12713, the bare predictions .20162, .16096 and .12072 and the changed predictions .19443, .15680 and .11819. The middle case fails the .01 test for both. In all three the rest-peak substitution increases the discrepancy. The weights themselves depend on the free assignment. The inferred mass at fixed weights would have to increase, although the peak moved down from the vacuum value.

## A direct measurement of number change

For the quadratic radial convention let R=r−1, v=r′, Ω=√(1−Δ). The exact polar projection of the **spatially discrete** equation gives v′=−Ω²R+A+B, with

    A = r θ′² − Σ_neighbors rⱼ(1−cos(θⱼ−θ))/h_space²,
    B = R + r³(1−r⁴)/4.

For fixed initial total density E in G⁴ units, J=16⟨v Ω⁻¹v+R ΩR⟩/E has derivative 32⟨(Ω⁻¹v)(A+B)⟩/E. [work.py](work.py) resolves the two terms separately. J includes the zero mode and uses the quadratic potential, unlike the primary count in LAW-0270. The .flow tables give J, each derivative, total energy, p/ρ, quadratic radial energy fraction and a statistical memory. The latter is the normalized complex inner product of the initial and current shell R+i v/Ω at the moving probe frequency. The last two columns are homogeneous amplitude magnitudes.

Integrated angular and radial self work at fine 640 are −.00833 and −.00185. At 1600 they are −.00183 and −.00996. The later change would be misattributed by treating the whole loss as angular decay. At 4800 they are −.00135 and +.00048. Across the tested runs, Simpson integration with spacing .25 closes the balance within 6.5×10⁻⁶. Using .5 misses by up to .00112. Total energy drift is under 2.3×10⁻⁶ and charge drift below 4×10⁻¹⁶. At 640 the net change even differs in sign across grids. Reversing the base velocities preserves the equal-time spectra, zero charge up to roundoff and energy while reversing J′ from +.00202449 to −.00202449. The action is sensitive to phase and nonlinear self work. Its slope cannot directly be used as a chemical width.
