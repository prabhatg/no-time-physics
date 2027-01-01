# A neutral memory can delay one charged species

[Decision before scoring](memo-gate.md) · [Enumeration, dimer and experimental readings](memo.py) · [Output](memo.log)

An adversarial check received the goal of delaying motion to eighth order with one light charge and an appreciable magnetic moment, plus the five-orbital proposal. It uses separate mathematics, code and apparatus. The link memory and harmonic test were specified first. The vertex memory below is a constructive follow-up prompted by the link model's failure to preserve the magnetic loop. Neither model claims Lorentz symmetry.

## A local return rule and its failure

Attach an eight-level neutral coordinate to each unoriented link. Assign energy Δ to every nonzero value. A nearest-coordinate step has matrix element $-r\Delta$. A charged hop of the same magnitude carries its U(1) transporter and applies the reflection $j\mapsto 7-j$. Reverse hopping uses the same reflection. The ground coordinate is 0 at zero coupling. Low-energy motion returns each coordinate to the same local state, leaving no permanent path record.

Every odd-use link must take at least seven neutral steps. This follows by reflecting the coordinate chart each time it is used. In this chart a neutral step still changes the coordinate by one and the endpoints are 0 and 7. A single hop can occur in eight positions among the seven steps, all intermediate states costing Δ above the starting energy. The leading hopping magnitude is $8\Delta r^8$. The parity-reduced dimer matrices are the tridiagonal neutral Hamiltonian plus or minus $r\Delta$ times the reflection. Their exact half-gap divided by $\Delta r^8$ gives 8.0030, 8.0187 and 8.0738 at .01, .025 and .05. The price is severe. A loop around a square with winding one has four odd-use links, hence requires at least **32** operations to return the memory. Even this presumes a charge carrier or a virtual-pair channel. An empty nonrelativistic number-conserving vacuum has no such loop.

For a single spin-half carrier with spin-independent hopping, a separately supplied uniform Zeeman term $-\mu B\sigma_z$ commutes with the complete Hamiltonian at fixed orbital field. Thus every split pair differs by exactly $2\mu B$, regardless of the neutral memory. Charge motion can be slow with an unsuppressed **absolute** moment. In kinetic magnetons the inferred g then grows with the kinetic mass. This refutes a universal implication of small magnetic moment from slow hopping. It does not predict the electron g, since the extra coupling is free.

## A return mechanism that distinguishes an endpoint from a loop

Place m mandatory neutral two-level systems and one additional neutral two-level system at each vertex. Each has dimensionless Hamiltonian $n-rX$ with $n=|1\rangle\langle1|$ and X the bit flip. Use the integer charge transfer and compact link constraint of [LAW-0509](../LAW-0509/loops.md). Charge energies are $\Delta\sum_x Q_x^2$ and the weak electric term is $u\sum_e N_e^2/2$ with $u=O(\Delta r^4)$. Use a background link field for perturbative matrix elements. A transfer $S_{xy}$ takes one unit from x to y with the appropriate link update. In units of Δ its interaction, plus its adjoint, is

$$
-r S_{xy}\left(\prod_{a=1}^m X_{xa}X_{ya}\right)(X_{x0}+X_{y0}).
$$

The last factor is a coherent sum of two histories. The graph is cubic with no enlarged unit cell or copied charged orbitals. Charge is spinless. This is an engineered many-body interaction with a local neutral mixing term tied to its amplitude. The equality of those couplings, the bit count and the energy costs are inputs. The diagonal energies are positive and the interactions bounded per site. Perturbation theory is about a gapped charge and bit sector on a finite graph, keeping link flux bounded. A distant spectator or compensating background is needed for the single charge. We quote local kinetic coefficients before projecting the gauge field onto a moving photon vacuum.

**Parity argument.** For any history moving a unit charge from x to a different y, the number of incident transfers is odd at precisely those two endpoints. Every mandatory bit there needs an odd number of neutral corrections. With h transfers, the total number of flips of the additional bits has parity h. Consequently at least $h+2m+(h\bmod2)$ operations are necessary. Both h=1 and h=2 can reach the lower bound $2m+2$. With m=3, an eight-step motion is the earliest. Any closed charge history automatically restores the mandatory bits. For a square the two coherent choices that flip opposite corners twice restore the remaining bits as well. There is no final neutral record of that square. On-site mixing breaks the conservation of the individual bit signs. In the one-charge sector the direct nearest-neighbor term below connects every site. There is no sublattice restriction.

**Coefficients.** Rotate each neutral Hamiltonian exactly. Its ground state has $s=\langle X\rangle=2r/\sqrt{1+4r^2}$ and excitation gap $\sqrt{1+4r^2}$ in units of Δ. The two choices in a direct hop give $2rs^{2m+1}$. For a two-link route between different endpoints, the only leading additional-bit assignment flips the central bit twice. The m+1 intermediate bits must all be excited for the lowest power. The two possible transfer orders have extra charge costs 0 and 2. Thus for m=3 the leading magnitudes, in units of $\Delta r^8$, are

$$
t_1=2^8=256,\qquad
t_2=2^6(1/4+1/6)=80/3
$$

per nearest neighbor and per two-link route respectively. The independent unrotated calculation sums all eight-letter orderings by subset recursion using exact rational energy denominators. No nontrivial intermediate state of these minimal histories returns to the starting low sector. An earlier off-diagonal term would be needed for folded normalization corrections at this order.

For the vacuum, the script enumerates all $2^4\times24$ choices and orders per orientation. The 48 that return all bits fall into three equal sets with intermediate costs (9,8,9), (9,10,9), (9,18,9). The phase-independent excursions drop out of the curl coefficient. Including both orientations, the induced energy is $-K\cos\Phi$ with

$$
K/(\Delta r^4)=\frac{32}{81}(1/8+1/10+1/18)=404/3645.
$$

At flat links let $D(k)=2\sum_i\cos k_i$. To leading order the dispersive part of the energy divided by $\Delta r^8$ is $-t_1D-t_2(D^2-6)$. The global minimum is unique modulo reciprocal lattice vectors, because the quadratic is concave on $[-6,6]$ and favors +6. It has curvature $2t_1+24t_2=1152$. With rest gap Δ and $u=(4\pi\alpha)^2K$ the weak harmonic, undressed estimate of $m_{\rm kin}c_\gamma^2/E_0$ is **$8.97\times10^{-8}$**. The maximal harmonic photon energy at .05 is only $2.20\times10^{-7}\Delta$. The same powers as LAW-0510 can arise without its copies, but matching powers is insufficient. Local charged-state distortions of the positive curl stiffness and the compact photon projection are uncomputed. Spin, fermion statistics and observed photon bandwidth remain unresolved.

**Discriminator.** Match the curvature of a conventional nearest-neighbor model and this vertex model. Along one axis the ratio of energy increments at momentum π versus π/2 is $[4t_1+32t_2]/[2t_1+20t_2]=1.796$ (approximately), against 2 for the rival. Resolve a difference of .204 with combined SE below .046 for roughly 90% Gaussian power at a two-sided critical value of 3.078. Use imposed links and independently prepared momenta. An arbitrary extra hopping fits this ratio at a cost. Measuring the change in the hopping coefficients when the neutral bit energies are independently detuned would further test the return rule. Reversible virtual visits are not observable readings of elapsed time. Recording them changes the interference. A time-dependent Hamiltonian reproduces all records here, using supplied pitch, phase convention and preparation order.

## Laboratory evidence for an oscillator variant

A neutral oscillator displaced by a tunneling charge gives a different ground-return amplitude. Factorizing the displacement operator between vacuum and number states gives $P_n=e^{-S}S^n/n!$, so the elastic amplitude is $e^{-S/2}$. The missing probability reappears in excitation sidebands. This is ordinary Franck–Condon physics. At fixed S it suppresses the coefficient, not the hopping exponent. Read the experimental blue curves in [Leturcq et al., Fig. 3f,g](https://arxiv.org/pdf/0812.3826#page=7), [published article](https://doi.org/10.1038/nphys1234), without treating their overlaid fit markers as data. The figure is differential conductance, not an isolated probability. Equal peak-height conversion requires comparable lever arms, line shapes and tunneling rates and sufficient equilibration. See also [asymmetric factors](https://doi.org/10.1103/PhysRevB.81.201303) and [magnetic control](https://doi.org/10.1103/PhysRevB.102.115408).

The script records approximate (x,y) peak positions from a 1190 × 1684 rendering of PDF page 7, origin upper left. Horizontal ticks give 8.4 pixels/mV. Vertical zero is y=317 in f and 458 in g. One pixel is about .000252 and .000421 in units of $e^2/h$ respectively. Use ±2 pixels on each maximum and ±1 on the shared zero for a reading sensitivity range. The line indices assume the first vibration is one period from the near-zero tip. The zero line is unresolved on f. The peak near zero on g is also difficult to assign. Numbers are graphical estimates, with no raw error covariance. For a pair of heights a,b at n and n+1 the fitted S is $(n+1)b/a$. The two matched models both agree on a and b. The geometric rival keeps multiplying by b/a on the finite observed ladder.

| Trace and line | Observed pixels | Oscillator prediction | Geometric rival |
|---|---:|---:|---:|
| f negative, 1 and 2 | 22, 47 | calibration | calibration |
| f negative, 3 | 27–33 | 56–81 | 84–122 |
| g positive, 2 and 3 | 27, 39 | calibration | calibration |
| g positive, 4 | 43–49 | 35–51 | 46–68 |
| g positive, 5 | 37–43 | 27–50 | 60–111 |
| g positive, 6 | 61–67 | 17–42 | 77–185 |

**Primary prediction failed.** The negative-bias line 3 is too small for either model. The relatively tall second peak strongly affects the extrapolation. This does not invalidate the paper's global envelope analysis. The positive-bias comparison is exploratory. Line 5 favors the oscillator under the graphical assumptions, line 4 is ambiguous and line 6 defeats both. The authors report electronic excited states at higher biases. First three spacings in f are 1.55, 1.67 and 1.79 mV, with a 0.24 mV worst-case difference uncertainty for one pixel per position. These are consistent with a common scale over that part of the trace. The final spacing is only 1.07 mV. No universal bias-to-energy conversion is assumed.

A thermal cross-check in [Fig. 2g](https://arxiv.org/pdf/0812.3826#page=6) gives an activation quantum .96 ± .08 meV against spectral spacing .88 ± .15 meV at that gate. Their difference is .47 combined standard deviations assuming independent errors. The same energy controls two observables within this precision. A prepared bath and calibrated temperatures supply external scales. No likelihood or power is claimed from pixels, and the nanotube experiment tests neither the discrete bits nor the vacuum of a fundamental theory.
