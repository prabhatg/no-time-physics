# Independent duration, length and measurement tests

## A boost clock

Given two records of an isolated freely propagating system in the same inertial frame, nonzero constant momentum P, an energy-weighted spatial dipole D and a known speed convention, define

$$\widehat{\tau}=\frac{(D_2-D_1)\cdot P}{c^2|P|^2}.$$

The sourced law gives the coordinate duration between the two cuts. [Lean](Boost.lean) checks the projected identity. Two free subsystems obeying this law agree for the same initial and final cuts even with different masses and momenta. They need not have equal proper times. No elapsed simulator time enters this readout. A stored initial dipole is enough to set its origin.

**Controls.** P=0 gives no clock. Endpoint selection, a spatial frame, synchronized records of the extended system, boundary flux control and an energy and momentum calibration are resources. In a finite periodic box an unwrapped dipole also needs winding records. Two copies of the same interchanged detector can share the same normalization error. Swap sensors between bodies of different momenta. The free sine model read with crystal momentum instead gives the ratio sin k/k on an axial mode. At L=8 the first two modes yield 0.9003163 and 0.6366198 times the supplied duration. At L=64 they give 0.9983944 and 0.9935869. Using the sine charge restores free agreement but fails the interacting test. With a recoiling reference the projectile alone is not isolated.

**Separate length test.** At fixed duration, dimensionless positions can be assigned three times the length with momenta in inverse-length units rescaled by one third. Phases and graph records agree. At fixed ruler, a time scale halved with frequencies doubled gives the same count histories. A calibrated c or an independent energy–momentum standard constrains the ratio of units. Free propagation in steps per tick can be measured. Defining a rod by c times the boost reading reuses the position moment in D. It is no independent determination of an absolute length. A clock at rest cannot be recovered by this construction. The candidate uses an evolving metric, and a fundamental metric matching all available records remains allowed.

## Eleven sectors

P denotes conditional prediction, I supplied input and F fitted. R means readings from counts or records, B supplied background, clock rate, frame or unit. The underlying theory has no derived causal order.

| Sector | Change or carried number | Duration | Length | Fundamental metric allowed |
|---|---|---|---|---|
| Gravity | P two-ball mutual binding −0.000538733 at D=4 in benchmark units. Classical sourced constraints close locally | B foliation + R free dipole | B metric + R positions | Yes |
| Vacuum and cosmology | P canonical rod background w=−1/3. No new fit or acceleration mechanism | B FLRW proper time | B scale factor | Yes |
| Dark matter | I 3 GeV sterile candidate unchanged. Frozen dust fails a generic infall test | B production | B metric | Yes |
| Clocks | P two isolated boost readings agree under the same law, P=0 fails | R endpoint dipoles + B calibration | R positions + B frame | Yes |
| Distance | P absolute scale remains free under a factor 3 change of units | R intervals + B c | R markers + B unit | Yes |
| QFT | P contact residual starts at u³ for the standard lattice. Analytic periodic obstruction | B evolution | R momenta + B regulator | Yes |
| Gauge and charge | P free 8-component square root passes the sine law. Quartet 2L rule unchanged in the old sector | B seam protocol | R windings + B links | Yes |
| Particles and masses | F four threshold coefficients unchanged. P fastest benchmark characteristic √(3/2) | B energies | B dispersion scale | Yes |
| Quantum measurement | P static ratio 2 versus 4/3 remains distinguishable despite cubic covariance | R coincidences + B cuts | R tags + B separation | Yes |
| Statistical mechanics | P inherited half-filled D/j=0.574289 at L=12 unchanged. No new thermal fit | B temperature | R cells + B spacing | Yes |
| Strong and nuclear | P electric strip tension 2J. No identification with QCD | B energy calibration | R separations + B lattice | Yes |

## Measurements and statistics

* **Static and wave.** For one log static reading and one calibrated log wave prediction, let their means be μ+θ and μ respectively. The unknown common gain μ drops out. The Fisher information for θ=log R is $1/(\sigma_s^2+\sigma_w^2-2r\sigma_s\sigma_w)$. If a wave prediction requires several lines this assumes they have already been reduced to a single sufficient calibrated statistic. The two parent hypotheses differ by log(3/2). At independent 10% log errors the separation is 2.867 standard deviations. A free differential gain destroys identifiability. No new sample was acquired. [Lee et al.](https://arxiv.org/abs/2002.11761) used a torsion balance from 52 μm to 3.0 mm. The parent t=12 was a lattice-corner mode, with no assigned physical spacing, wave coupler or source form factor. A Yukawa limit cannot be translated into sensitivity to that ratio here.
* **Gravity, light and clocks.** [GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) give a conditional fractional speed interval [−3×10⁻¹⁵,7×10⁻¹⁶]. In the unstrained minimal classical continuum vacuum, spin-two waves and Maxwell propagate on the same metric cone. That input does not test the extra heavy branch. [MICROSCOPE](https://arxiv.org/abs/2209.15487) measured a Ti/Pt differential acceleration parameter (−1.5 ± 2.3 statistical ± 1.5 systematic)×10⁻¹⁵. Such comparisons and lunar ranging motivate testing matter dependence and gravitational self-energy. No composition-specific charge has been calculated for these test bodies.
* **Time of flight.** In lattice units the nearest-neighbor massless branch has radial fractional speed shift $-\sum_i n_i^4 (k\ell)^2/8$ for physical wave number k, direction n and spacing ℓ. The massless common-matrix Wilson alternative has coefficient $[3-4\sum_i n_i^4]/8$, from squaring the sine and Wilson terms. [Fermi GRB analyses](https://arxiv.org/abs/1305.3463) constrain photon dispersion subject to emission assumptions. These lattice numbers predict no absolute delay unless a physical cutoff, identification with photons and cosmological propagation are supplied.
* **Mechanical and condensed matter analogs.** Drive the momentum-conserving swap, resolve the mechanical reference momentum in both axes, subtract a no-contact control and distinguish an impulse from a spectral splitting. The predicted nearest, improved and rod values are tabulated in [the proposal](rods.md). For the electric analog compare the two-dipole energy with and without a screening reservoir. No crystal, fluid, plasma, atomic, weak, nuclear or astrophysical rate was fitted.
* **Coincidence control.** Retain the inherited [four-line synthetic test](../LAW-0284/gates.log), 0.369502 ± 0.004827 versus independent 0.018641 ± 0.001353 over 10,000 trials. A shared binary readout gate reproduces the larger coincidence at the same marginal. Randomize channel losses separately and count failed starts, silence, unresolved windows and missed lines before interpreting a measurement. No detector forecasts are validated by this synthetic control.
