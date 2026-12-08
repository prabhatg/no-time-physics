# G30 · Can exterior clocks distinguish two companions with the same leading tide?

**Research checkpoint, 7 December 2026.** In this simulation they can. Two companions can produce the same tidal gradient at the primary's center while producing different forces across the rest of the body. The resulting redistribution of mass shifts the readings of clocks that remain in vacuum. A matched rigid reference removes the direct gravitational signal of the companion. In one case, doubling its distance and multiplying its mass by eight left the central gradient unchanged and reduced the clock signal due to deformation by 55.8%.

G29 derived a material's response to a prescribed tide. G30 specifies the companion's mass, location and Newtonian force law, then predicts the applied load, source deformation and readouts without fitting them to one another. The result connects two stages of the project within established weak gravity. It uses an assigned gravitational law, spatial scale and clock response. [G29 report](exterior_tides_G29.md).

## Source, signs and scale

The primary is one of G29's two centrosymmetric bodies, each built from 12 massive nodes on two octahedral shells and 54 central springs. The inertial masses, unloaded bond lengths and stiffnesses are inputs. All apparatus locations and all light paths are outside both bodies. The companion is held at $\mathbf s=D\mathbf n$ and has a spherical monopole exterior field. Its matter radius in the primary suite is 0.20 primary radii. The specified separation and crystal orientation define a quasistatic experiment. An oblique companion generally exerts an orienting torque even on the unloaded crystal, through its existing fourth-degree mass moment.

Coordinates and $D$ are measured in unloaded outer radii $a$. Speeds are measured in a mechanical reference speed $v_0$. Let $\mu=G M_c/(a v_0^2)$ be the companion mass parameter and $\eta=\mu/D^3$ the tidal forcing parameter. For the primary clock scale, $g_p=G M_p/(a v_0^2)=0.001$ and $c/v_0=1000$, giving compactness $\kappa_p=10^{-9}$. These are model units, not fitted astronomical values. The primary is predominantly spring-bound. Its leading mechanical solution ignores its own gravity; a separate test recomputes the unloaded and loaded equilibria with self-gravity.

The relative acceleration of a node at $\mathbf x_i$ is
$$
\mathbf a_i=\mu\frac{\mathbf s-\mathbf x_i}{|\mathbf s-\mathbf x_i|^3}
-\left\langle\mu\frac{\mathbf s-\mathbf x}{|\mathbf s-\mathbf x|^3}\right\rangle_{\rm mass}.
$$
The uniform-gradient approximation instead uses $\eta(3\mathbf n\mathbf n^{\mathsf T}-I)\mathbf x_i$. Subtracting a spatially uniform acceleration cannot alter the registered elastic shape. It does matter for the actual acceleration of the center and for comparing physical clock frames. In the nonlinear mechanics suite, replacing the center-of-mass acceleration by the field at the central point introduced errors up to 4.64% at $D=2.6$.

## What was frozen and how it was tested

We solved the unloaded spring Hessian against each full relative force per unit $\eta$. From the displacements we froze the derivative of the symmetric trace-free mass quadrupole $Q_{ij}=\sum m(x_i x_j-\delta_{ij}r^2/3)$ and the derivative of the primary's full mass potential $U$. The comparison models used the uniform gradient alone and then included the cubic term of the companion potential. Reversing the companion changes the sign of that cubic term. An independent evaluator minimized the finite spring and companion energies. From those positions it computed the full mass potential at each clock and integrated the optical delay along each exterior path. The primary derivative tests used zero and positive masses only.

For supports $\mathbf a,\mathbf b$, write a prime for differentiation with respect to $\eta$ at zero. The predicted clock slope is $C=U'(\mathbf a)-U'(\mathbf b)$. The proper round-trip light slope timed at $\mathbf a$ is $E=2\langle U'\rangle_{\rm path}-U'(\mathbf a)$. The first-order fractional changes are $\kappa_p\eta C$ and $\kappa_p\eta E$. In the antipodal case the signal follows two exterior chords through a fixed ideal relay. Both the rigid and deformable controls see the same direct companion field and the same support locations. The main comparison uses a common registered frame. The separate apparatus experiment tests the consequences of giving the two laboratories their own accelerations. The weak-field comparison follows first-order stationary light transfer and the proper clock lapse. [Teyssandier and Le Poncin-Lafitte, *General post-Minkowskian expansion of time transfer functions*](https://arxiv.org/abs/0803.0277) · [Ni and Zimmermann, *Inertial and gravitational effects in the proper reference frame of an accelerated, rotating observer*](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.17.1473).

## What the exterior readings showed

The primary grid had two material laws, four distances, two directions and their reversals, two observer radii and three path geometries. These are 192 configurations and 384 clock and echo comparisons with shared sources. All full-model predictions passed the frozen bound $R^3|\mathrm{error}|<3\times10^{-7}$, with maximum scaled errors of $7.14\times10^{-11}$ for clocks and $1.23\times10^{-10}$ for echoes. The maximum component error over 32 quadrupole predictions was $8.94\times10^{-13}$. At fixed distance, doubling the positive companion mass doubled all 375 resolved signals to within 0.120% of the linear prediction. The other configurations fell below the predeclared resolution cut for this ratio test. No cases were excluded from the primary slope comparison.

| Companion distance (primary radii) | Clock error, uniform gradient | Echo error, uniform gradient |
|---:|---:|---:|
| 2.4 | 23.67% | 33.32% |
| 4.8 | 11.81% | 16.19% |
| 9.6 | 5.97% | 8.18% |
| 19.2 | 2.99% | 4.11% |

Each entry is the RMS approximation error divided by the RMS full signal across the group after multiplying each slope by the cube of its observer radius. These percentages quantify the gradient truncation for the specified configurations. They are independent of the smaller numerical solver errors above.

**Equal-tide example.** With material A and an axial companion, two clocks sit on opposite sides at 2.1 primary radii. At $\eta=0.0005$, the pair $(D,\mu)=(2.4,0.006912)$ gives a normalized finite clock change of $+6.76517\times10^{-7}$ per unit $\kappa_p$. The pair $(4.8,0.055296)$ gives $+2.99056\times10^{-7}$. In the stated units their leading physical fractional changes are approximately $6.77\times10^{-16}$ and $2.99\times10^{-16}$. The rigid reference is essential at that scale. Moving the companion to the opposite side flips the sign of the induced clock reading. The uniform-gradient model predicts zero for this clock pair at either distance because it preserves inversion symmetry. [Mirrored clock signals and approximation error](figure_g30.png).

In the companion potential expansion, degree two produces the central tide, degree three distinguishes the near and far sides, and degree four contributes the next even correction. At fixed $\eta$, these successive corrections scale as $1/D$ and $1/D^2$. In the full forward test, doubling $D$ from 9.6 to 19.2 reduced the RMS opposite-side clock signal by a factor of **0.5013** and the RMS quadrupole correction by **0.2465**. The independent tensor suite verified even quadrupole and odd octupole behavior for 48 source settings. At $D=2.2$ the leading tide missed 19.65% of the quadrupole response; at $D=32$ the discrepancy was 0.0702%. These comparisons concern supported, elastically bound bodies. Hierarchies of quadrupolar and higher tidal moments also enter relativistic treatments of external tidal fields. [Poisson and Vlasov, *Geometry and dynamics of a tidally deformed black hole*](https://arxiv.org/abs/0910.4311).

## Can the two parameters be recovered from the clocks?

Four calibrated external clocks measured the even and odd parts of the matched signal. The inverse experiment assumed known material, material orientation, companion direction, gravity strength, and length and frequency standards. It used three unseen positive-mass configurations. The nonlinear equilibrium solver generated the readings; the fitting model used only the unloaded elastic response. A uniform tide has one measurable parameter, $\mu/D^3$. In the finite-source model the odd-to-even ratio provided a second independent constraint, and each case had one solution over the frozen interval $2.5\le D\le12$.

| True distance | Inferred distance | True $\mu$ | Inferred $\mu$ |
|---:|---:|---:|---:|
| 2.83 | 2.82764 | 0.045 | 0.044889 |
| 5.37 | 5.36858 | 0.120 | 0.119908 |
| 9.61 | 9.60894 | 0.300 | 0.299903 |

For noiseless simulated data the largest relative discrepancies were 0.084% in distance and 0.247% in mass parameter. An unused clock combination was predicted to within 0.0090%. The inverse was sensitive to calibration offsets: perturbing each channel by up to 0.5% of the even signal produced tested errors as large as **15.85% in distance and 56.62% in mass**. Those are bounded-offset outcomes, not statistical confidence intervals. The inverse estimates distance in supplied material-radius units and uses prior knowledge of direction. An absolute length standard has not emerged.

## Independent controls and limitations

- **Mechanical equilibrium and positive masses.** All 56 nonlinear source checks passed. The maximum projected residual was $1.50\times10^{-15}$ and all registered states retained positive restricted stiffness. For an oblique approach, the applied orienting reaction can be of order $\mu$, even though a uniform central tide predicts no such torque on the unloaded cubic body. The predeclared large-distance torque check found a $D^{-5}$ dependence from its pre-existing degree-four mass moment.
- **Physical apparatus.** Independent weak-metric integrations verified 768 absolute coefficients and 384 matched differences. Reciprocal echoes read by the two endpoint clocks recovered the clock difference to $7.59\times10^{-14}$ in mechanical potential units. Letting each laboratory follow its own actual center acceleration introduced an additional term that scaled approximately fourfold on doubling $\mu$. Holding the spatial proper arm length rather than its coordinate endpoints fixed also changed a finite-load matched echo. A rigid comparison that omitted the companion produced a much larger false clock signal. The apparatus files preserve the distinct normalizations, arm constructions and their controls.
- **Instant of release.** Across 48 prepared two-body releases, opposite forces agreed to $9.34\times10^{-16}$ relative. An independently differentiated relaxed energy reproduced the smaller deformation-induced force within $1.30\times10^{-7}$ relative. The largest discrepancy from a center-point approximation for relative acceleration was 4.44%; that includes multipoles already present in the unloaded body. The release suite used $g_p=10^{-4}$ and included a finite companion radius of 0.10. These are separate mechanical test parameters, not a change to the primary clock calibration.
- **Self-gravity.** Adding all 66 internal gravitational pairs and re-equilibrating the unloaded reference tested the small-self-gravity approximation. For the oblique $D=2.1$ comparison at the nominal $g_p=0.001$, the maximum change across the two materials was 0.00344% in the quadrupole and 0.00644% in the odd clock slope. At $g_p=0.05$ the corresponding changes rose to 0.1724% and 0.3198%. Using an unloaded shape from the wrong gravitational strength can bias ordinary clock differences more strongly. This control covers a stable branch and a specified configuration.

## Interpretation and next question

The experiment establishes that the finite spatial variation of a supplied Newtonian interaction carries additional information through the material response to disjoint clocks. Its leading gradient loses information about which side of the primary faces the companion. A correctly referenced odd clock observable can recover that information, with accuracy that depends strongly on the readout conditions.

The calculation uses static or instantaneously comoving frames, common-clock conventions, externally controlled separation and orientation, and slow-matter weak Einstein readout. The background coordinate system, elapsed time in the mechanical units, and absolute distance and mass scales are supplied. The time-dependent reaction of the source, signal propagation during appreciable motion, stress beyond leading mass density and nonlinear 3+1 Einstein dynamics remain open.

**G31 should release the orientation and separation constraints and follow a finite encounter.** Freeze a flyby geometry, a material mode frequency from the unloaded bonds, and the predicted post-encounter quadrupole and clock phase. Compare a fully dynamical two-body calculation with an instantaneous-equilibrium model. Include an adiabatic encounter, a faster encounter, a rigid primary, energy and angular-momentum conservation, and a reunion or differential pulse readout that distinguishes residual internal motion from the direct field of the receding companion. State whether background evolution time or an independently counted material phase sets each interval.
