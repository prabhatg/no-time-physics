# G28 · Would the clock still tick differently?

**Research checkpoint, 7 December 2026.** G27 allowed two materials with identical flat mechanics to respond differently to spatial curvature. G28 asked whether their predicted interior clock difference can have observable content once the source and clock are treated in a single spacetime description. In the covariant interaction tested here, a change in the source coupling at fixed detector physics changes readings where clock and material overlap. Moving the same interaction between the metric and the clock's binding law by a change of field variables preserves the readings. Every static clock comparison reproduced this distinction. [G27 report](gravitational_stress_G27.md).

## What the clock compares

A supported clock counts transitions of a specified energy gap. A pair compares the outer and inner counts accumulated over the same asymptotic reference interval. The source-off ratio is one. The reported slope is the derivative of that ratio with respect to source mass $M$ at zero mass. A positive slope means that the outer clock ticks faster. An ensemble averages the individual ticks of clocks at a fixed set of material labels. These ensembles test how spatial extent affects a reading. They are distinct from the two bound-state clocks, which test how an individual gap responds in a locally uniform field. A supplementary traveling-clock comparison uses a common departure and reunion.

The source is a sphere with unit integrated mass before multiplication by $M$. Its prescribed scalar material profile is $F(r)=0.0125[1-(r/b)^2]^p$ for $r<b$ and zero outside. The two sources use $(b,p)=(1.15,4)$ and $(1.45,5)$. Ordinary attraction is fixed once from the exterior $1/r$ field. We assume a flat 3+1-dimensional background, signature $(-+++)$, a time unit at infinity, a radial length unit, and $G=c=1$. The profiles are prescribed, and the calculation keeps terms through first order in source mass. Higher-order self-gravity and the microscopic production of the scalar remain open.

## One interaction, two descriptions

In the Jordan variables, the assumed gravitational action contains

$$
\frac{1}{16\pi}\int d^4x\,\sqrt{-g_J}\,(1+2\lambda MF)R[g_J].
$$

At linear order this adds $\lambda M(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)F/(4\pi)$ to the active stress-energy tensor. The static density changes by $+\lambda M\nabla^2F/(4\pi)$ and the spatial stress trace changes by $-2\lambda M\nabla^2F/(4\pi)$. Both integrate to zero. The direct field solver integrated the full density and pressures on spherical shells and checked the resulting Einstein tensor. With positive Newtonian potential $U$, the lapse and spatial potentials per unit mass are $\Phi_J=U+\lambda F$ and $\Psi_J=U-\lambda F$ in isotropic coordinates. At fixed profile the lapse correction is half the G27 rest-slice prediction. Varying four-dimensional scalar curvature also varies the local energy density. [Carroll, *Lecture Notes on General Relativity*, chapter 6](https://arxiv.org/abs/gr-qc/9712019).

Let a transition's frequency per unit Jordan proper time be $\omega_s^J=\omega_{s0}\exp(\beta_s MF)$. The two assigned microscopic laws give $\beta_A=0$ and $\beta_B=1/3$. Changing to Einstein variables gives $g_E=Cg_J$ with $C=1+2\lambda MF$. Since $d\tau_E=\sqrt C\,d\tau_J$, the same physical clock has $\omega_s^E=\omega_s^J/\sqrt C$. Its phase increment $\omega_s\,d\tau$ is invariant. The weak static Einstein metric has $\Phi_E=\Psi_E=U$. The interaction which previously appeared in the metric now appears as a local change in the detector action. This is a known field-theory equivalence. G28 tests its consequences for the particular source, detector actions and operational readings used in this project. [Hill and Ross, *Gravitational contact interactions and the physical equivalence of Weyl transformations*](https://doi.org/10.1103/PhysRevD.102.125014) · [Catena, Pietroni and Scarabello, *Einstein and Jordan frames reconciled*](https://arxiv.org/abs/astro-ph/0604492).

For $\Delta X=\langle X\rangle_{\rm inner}-\langle X\rangle_{\rm outer}$, both descriptions predict the outer-to-inner clock slope

$$
P_s=\Delta U+(\lambda-\beta_s)\Delta F.
$$

The metric normalization, source-off clock units, worldlines and normalized detector weights must describe the same apparatus in both calculations. Clock A isolates the source term in the specified Jordan detector convention. Clock B also shifts intrinsically in the material. A colocated B/A comparison cancels the universal lapse and measures $(\beta_B-\beta_A)\langle F\rangle$.

## Held-out clock and detector results

Before scoring, we froze signed predictions from closed fields and a radial integral over each detector. An independent calculation used direct shell integrals of stress-energy, detector-centered angular and radial quadrature, and frequency ratios at finite bias. The matrix has two source profiles, seven support pairs, two source couplings and two clock species. The 56 cases reuse physical configurations and share the same linear theory.

| Comparison | Result |
|---|---|
| Metric description retaining the source curvature term | 56/56 within the $10^{-8}$ slope tolerance |
| Transformed metric and transformed detector | 56/56, maximum difference between descriptions $3.88\times10^{-13}$ |
| Transform the metric and omit the induced detector interaction | 0/20 on discriminating cases, 36/56 overall |
| Count the same source correction in both metric and detector | 0/20 on discriminating cases, 36/56 overall |
| Independent local beat comparisons | 28 comparisons, maximum absolute error $5.51\times10^{-16}$ |

For the compact quartic-profile source, the table shows the contribution to the outer-to-inner ratio slope beyond ordinary gravity at $\lambda=1$. The second row has an inner detector centered outside the material but with some of its clocks inside. The equal-radius control also gave a null despite the shared supports sampling the source.

| Detector pair | Ordinary slope $\Delta U$ | Additional slope, clock A | Additional slope, clock B |
|---|---:|---:|---:|
| Deep interior point to exterior point | 0.80716908 | +0.01095705 | +0.00730470 |
| Exterior-centered ensemble with partial overlap to exterior ensemble | 0.35773017 | +0.00010426 | +0.00006951 |
| Two ensembles entirely exterior | 0.21604105 | 0 | 0 |

Removing the compact contribution leaves a nonzero ordinary redshift in the exterior pair. The first mass step, $M=10^{-5}$, reproduced the frozen derivatives to a maximum absolute secant error of $1.80\times10^{-5}$. The continuations at finite mass check differentiation and frame bookkeeping. The nonlinear Einstein equations have not been solved. [Clock readings and detector overlap figure](figure_g28.png).

## Independent tests of the mechanism

- **Clock binding.** A Coulomb pair with fixed dimensionless charge and a harmonic pair with scalar-dependent stiffness gave the two chosen gap sensitivities. Under a local length rescaling by $\sqrt C$, the oscillator mass and stiffness both transform. Two independent radial spectral solves reproduced the same reference-time rate across 20 cases, with maximum relative gap mismatch $6.54\times10^{-10}$. Leaving the whole detector unchanged failed all eight active cases. Changing the mass alone failed all four active oscillator cases. The harmonic stiffness law, and hence its intrinsic sensitivity, is an input.
- **Spacetime exchange.** We inverted the archived linear field operator, enforcing its ten field equations and four harmonic gauge conditions. Across eight non-null spacetime momenta, all 66 conserved-probe contractions reduced to a local trace coupling. All 36 trace-sensitive cases rejected omission of that term. All 30 trace-free comparisons gave zero. At exactly null momentum a conformal particular solution satisfies the field equations. A bounded single-plane harmonic ansatz for that sourced mode fails. The archive retains the rank calculation and distinguishes the homogeneous gravitational wave solutions.
- **Transient source.** We integrated the retarded wave response to $(\partial_t^2-\nabla^2)F$ for an independently prescribed smooth compact pulse with zero incoming data. The response reproduced the local $F$ at 12 spacetime samples to $1.44\times10^{-14}$. The maximum exterior magnitude was $7.77\times10^{-15}$. Omitting the time derivative left a spurious exterior signal of 0.14048. An ordinary positive radiating source produced an outgoing pulse of 0.04760. The complete cancellation applies to this improvement in conserved exchange. Ordinary gravitational radiation remains possible.
- **Field and optical checks.** Forty local potential and gradient checks agreed within $4.97\times10^{-16}$. Sixteen component checks of the linear Einstein equations had normalized residual below $5.95\times10^{-13}$. Both sources had positive interior density and maximum principal pressure below 15% of local density. The compact term cancels in $\Phi+\Psi$, the optical coordinate-delay potential for metric-coupled light. A delay timed with a material clock can still depend on its gap.

## What a traveling clock can bring back

In a follow-up frozen after the static results, identical clocks departed and reunited at $x=1.65$, outside the $b=1.15$ source. One clock stayed home. Its twin followed a prescribed smooth round trip, either crossing the material or turning outward, with peak speed $0.419c$. We compared their accumulated phases locally at reunion. The detector phase evolves continuously and is read in units with unloaded frequency one. The track controller and evolution still use a background time. Source-off kinematic time dilation was retained and subtracted separately.

Switching the source coupling from zero to one, while holding the detector law fixed, changed the **traveler-minus-home phase slope by $-0.0480500$ per unit source mass** for either clock species on the crossing route. The outward-only route gave zero change. Keeping the source coupling on and comparing each species with a clock insensitive to the entire compact interaction gave a crossing excess of $-0.0480500$ for A and $-0.0320334$ for B. Independent integrals of the Jordan metric along the moving worldline and of the transformed detector action agreed to $2.78\times10^{-11}$ across eight comparisons. Both clocks could be read outside the source because the traveler had retained a phase accumulated during overlap. The result predicts a local record of past contact; the correction to an exterior clock's instantaneous rate remains zero.

## What is identifiable?

These clock readings constrain the two differences $\lambda-\beta_A$ and $\lambda-\beta_B$. The combined design matrix for the static pair slopes and the colocated beat has rank two and null direction $(1,1,1)$. Shifting all three coefficients by 0.37 changed the computed linear readings by at most $1.74\times10^{-18}$. A measured difference between the two species adds no third independent combination. If a microscopic detector law fixes $\beta_A=0$ in the stated convention, one reading from each species on one path suffices to calibrate the other coefficients. The remaining 52 synthetic readings agreed within $7.59\times10^{-12}$. This inference assumes the given profile and one common source coefficient across both materials. G27 showed how an unknown profile shape adds another ambiguity.

The distinction for the project is operational. An overlapping clock can register a local source–detector interaction. Its reading cannot assign that interaction uniquely to geometry. A fully disjoint clock has no sensitivity to this specific compact improvement at first order. Neither agreement between field variables nor agreement between two calibrated clocks establishes that spacetime or a universal coupling arose from events. The Hamiltonians, weak Einstein propagator, causal boundary conditions, pulse histories, scale and clock readout all enter explicitly. These results test an assumed interaction in simulation and do not constitute experimental evidence for a new force.

## Next research question

**G29 should test a material response whose gravitational signature can reach a clock in vacuum.** Apply a weak, trace-free external tidal field to a self-bound material. Compute its induced quadrupole from its binding dynamics before using any clock data. Freeze the signed change at exterior supports and compare it with an independent potential calculation and an optical or second-material readout. Include source rotation, an undeformable control, a reversal of the applied tide and the compact G28 interaction as an exterior null. Varying the induced quadrupole at fixed mass distinguishes a genuine multipolar exterior field from a possible shift in a clock that touches the source. Predicting the matter response is the new step; the gravitational propagator would still be supplied.
