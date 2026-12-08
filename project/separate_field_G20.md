# G20 · Can a second signal field distinguish mechanically identical rods?

A reciprocal signal coupled to bond energy and stiffness recovered the spans of all 12 mixed-spacing rods that defeated G19’s nonlinear force readout. The same signal gave exactly equal readings for 12 other pairs with a 35% difference in relaxed span. When its operating rate was coupled to a weak mass source, a supported clock measured a shorter round trip in all 27 source configurations. Weak-field general relativity predicts a longer one for the specified endpoints.

## Two independent measurements

G19 used forces and changes in endpoint displacement. Here a separate scalar signal reflects from the far terminal, and the near instrument measures the displacement in time of the pulse’s energy centroid. The instrument receives the incident and reflected histories. The simulator constructs each cell’s gate from the binding energy ε relative to dissociation and the tangent stiffness k at the local minimum. The generator and evaluator know the bond potential in a supplied one-dimensional separation coordinate. The field has independent internal states and a prescribed one-way coupling from material to gate. It has no backreaction and supplies no Maxwell dynamics.

For each direction the internal state follows dx/dt=γ(u−x) and returns y=2x−u. At angular frequency ω the transfer is (γ−iω)/(γ+iω). Its modulus is one and its zero-frequency group delay is 2/γ. The primary coupling is γ/γ₀=√[(k/k₀)/(ε/ε₀)]. The competing reader uses stiffness alone. An eight-cell specimen fixes the common reference and γ₀=2 sets the rate in the numerical time unit. Thus the field can access the intrinsic material scale √(ε/k) through an assumed coupling. The timing standard, bandwidth, topology and matched directional transport are supplied. A direct feedthrough in this filter allows a prompt component. Its measured delay is a narrowband pulse statistic.

| Rod family, 12 held-out cases each | Energy and stiffness | Stiffness alone | Imposed span delay |
|---|---:|---:|---:|
| Homogeneous 12–6 material | 12 | 0 | 12 |
| Change spacing and depth at constant stiffness | 12 | 1 | 12 |
| Mix spacings within each rod | 12 | 1 | 12 |
| Change the force-law shape | 0 | 0 | 12 |
| Translate the potential minimum by 35% of its original spacing | 0 | 0 | 12 |
| Reference material at held-out cell counts | 12 | 12 | 12 |

Entries count calibrated span ratios within 1%. For the power-law family U=ε[(a/r)^(2p)−2(a/r)^p], the tangent stiffness is 2p²ε/a². The candidate delay per bond therefore tracks a/p. For the reference shape p=6, the delays add across unequal spacings, explaining the mixed-rod success. The largest relative error across the four passing families was 0.0127%. Varying the shape gave errors from about −50% to +50%.

The stronger counterexample translates each potential by b=0.35a within its shifted physical domain. The measured depth and tangent remain the same, and all force responses to displacements from equilibrium coincide. The calibrated field empirically returned exactly the same delay within every pair despite the span change. A direct length-dependent benchmark passed all 72 cases. The successful primary cases recover a ratio conditional on a material family and a specified coupling. A meter or a universal spatial interval has yet to be obtained from event order.

## Changing the source and reading a round trip on one clock

With G=c=1, the existing G01 spherical shell prescription transmits enclosed mass with a supplied inverse-square area law and selects A(r)=exp(−M/r) after normalization at infinity. We reuse this exterior solution, with no new shell field solve. The apparatus is a radial chain of supported unit cells with endpoints R and R+L in a prescribed chart. Scaling every binding energy by A scales ε and k by the same factor. Their ratio is unchanged. We stipulated that the gate’s exchange rate in coordinate time acquires one factor A. The supported clock also runs at A. A separate free massive probe has Hamiltonian p²/(2m)+mA and starts at rest. Its acceleration is sampled by a numerical gradient. These are explicit clock, mass and signal couplings. The apparatus does not derive them from a single microscopic interaction.

The tested echo observable is the difference between source-on and source-off round-trip centroid readings at the *same launch clock*, keeping the specified endpoints fixed. To first order in M and in the long-wave continuum limit, the candidate gives

$$\Delta\tau_{\rm signal}=2M[\log(1+L/R)-L/R].$$

In the weak isotropic Schwarzschild benchmark the lapse is 1−M/r and the spatial line element along the path has factor 1+M/r. Consequently the coordinate light travel integrand has factor 1+2M/r, and the supported launch clock gives

$$\Delta\tau_{\rm GR}=2M[2\log(1+L/R)-L/R].$$

The extra spatial term is measurable in this comparison even when the source-induced changes of tick ratio and relative free fall are correct at leading order. This is a proper-clock echo between stipulated supported endpoints. Its sign depends on the endpoint prescription and the tested range of L/R. The field is dispersive, so the comparison concerns this pulse band. The GR control has a prescribed metric. [Weak-field metric in isotropic Cartesian coordinates, Carroll, §6](https://astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=155)

| Source-induced observable | Within 1% of leading GR | Measured signal divided by GR signal |
|---|---:|---:|
| Outer-to-inner supported-clock ratio, minus one | 27/27 | 1.000003–1.000445 |
| Relative outward acceleration of two released probes | 27/27 | 0.997408–0.999947 |
| Candidate return delay on the supported inner clock | 0/27 | −0.56538 to −0.08478 |
| Imposed GR optical benchmark, midpoint quadrature | 27/27 | 0.999617–0.999940 |

For R=32, L=12, M=0.012, the coordinate return increased. Multiplication by the slower launch-clock rate yielded a change of −0.00135838 in its reading. GR gives +0.00628578 in the same units. The first two comparisons serve as controls for the source and matter couplings already studied in G01. The new observable is the local-clock delay for a pulse through material-dependent gates. This failure concerns the candidate gate law under that source coupling. Nonlinear, Lorentzian Einstein dynamics in 3+1 dimensions remain open.

## Reproduction and numerical checks

The archive includes the frozen protocol, all G19 material input blocks with seed 191227, deterministic source grid, code, 216 material rows and 36 source rows including nine zero-source controls. The Fourier calculation propagates the specified Gaussian pulse and computes its energy centroid in the time domain. An independent spectrum-weighted derivative of the phase agreed to 1.07×10⁻¹³ time units. Maximum fractional energy error was 7.00×10⁻¹⁵. Doubling the time window for the first full block changed the delay by at most 1.14×10⁻¹³. Subdividing each gravity cell into four retained the sign failure throughout and agreed within 0.029% with the continuum first-order candidate. This refinement changes both midpoint sampling and per-cell bandwidth. No convergence claim for either effect separately follows. All zero-source controls vanished to numerical precision. Reproduction commands and software versions are in README.md.
